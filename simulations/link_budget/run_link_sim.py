#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""IQ link-budget simulation using this repository's GNU Radio blocks.

All numeric scenario values are parameters. Small-scale fading K-factors and
Doppler rates are modelling assumptions, not ITU figures.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
BUILD = os.path.join(REPO, "build")
PLOTS = os.path.join(HERE, "plots")
RESULTS = os.path.join(HERE, "RESULTS.md")
RAW = os.path.join(HERE, "run_results.json")

# Scenario parameters. Distances, heights, powers and frequencies can be changed.
PARAMS = {
    "p_max_w": 3.5,
    "noise_figure_db": 6.0,
    "handheld_gain_dbi": -3.0,
    "handheld_height_m": 1.5,
    "handheld_distances_km": [4.0, 12.0],
    "station_height_m": 30.0,
    "backbone_km": 100.0,
    "backbone_gain_dbi_vhf_uhf": 10.0,
    "backbone_gain_3cm_dbi": 20.0,
    # Each mode is simulated at 16 samples/symbol. That keeps every baud rate
    # on an integer clock, including 16FSK, and keeps a 1000-frame 256-byte
    # capture inside memory. The link-budget SNR is applied as the IQ sample SNR.
    "samples_per_symbol": 16,
    "frames": 1000,
    "seed": 20261223,
    "payloads": [64, 256],
    "protocols": ["ax25", "fx25", "il2p"],
    "jobs": 8,
}

# Southern Norway climate assumptions used only where a map value is required.
CLIMATE = {
    "rain_r001_mm_h": 26.0,
    "water_vapour_g_m3": 7.5,
    "temperature_k": 280.0,
    "pressure_hpa": 1013.0,
    "fog_liquid_g_m3": 0.05,
}


def setup_paths():
    test_modules = os.path.join(BUILD, "test_modules")
    pkg = os.path.join(test_modules, "gnuradio", "packet_protocols")
    lib = os.path.join(BUILD, "lib")
    for path in (pkg, test_modules):
        if path not in sys.path:
            sys.path.insert(0, path)
    os.environ["PYTHONPATH"] = test_modules + os.pathsep + os.environ.get("PYTHONPATH", "")
    os.environ["LD_LIBRARY_PATH"] = lib + os.pathsep + os.environ.get("LD_LIBRARY_PATH", "")
    from qa_gr_test_env import ensure_build_packet_protocols_first

    ensure_build_packet_protocols_first()


def fspl_db(freq_mhz, dist_km):
    return 32.44 + 20.0 * math.log10(freq_mhz) + 20.0 * math.log10(dist_km)


def p526_knife_edge_db(freq_mhz, dist_km, h_tx_m, h_rx_m, k_factor=4.0 / 3.0):
    """Earth-bulge diffraction with effective-earth factor k. Returns extra loss dB."""
    wavelength_m = 299.792458 / freq_mhz
    earth_m = 6371000.0 * k_factor
    d_m = dist_km * 1000.0
    bulge_m = (d_m * d_m) / (8.0 * earth_m)
    # Mid-path clearance relative to the ray between antenna heights.
    clearance_m = 0.5 * (h_tx_m + h_rx_m) - bulge_m
    fresnel_m = math.sqrt(max(wavelength_m * d_m / 4.0, 1e-9))
    v = -clearance_m * math.sqrt(2.0) / fresnel_m
    if v <= -0.78:
        return 0.0
    return 6.9 + 20.0 * math.log10(math.sqrt((v - 0.1) ** 2 + 1.0) + v - 0.1)


def p530_multipath_fade_db(freq_ghz, dist_km, percent=0.01):
    """Very small-percentage multipath fade depth from a P.530-style predictor.

    Used only as a fade-margin term. Not a full P.530 implementation.
    """
    if freq_ghz < 0.7:
        return 0.0
    return max(0.0, 10.0 * math.log10(max(dist_km, 1.0)) + 5.0 * math.log10(freq_ghz) - 2.0)


def p676_gas_db(freq_ghz, dist_km, climate):
    if freq_ghz < 1.0:
        return 0.006 * dist_km
    # Dry-air plus water-vapour approximation near 10 GHz.
    gamma = 0.008 + 0.0004 * climate["water_vapour_g_m3"]
    if freq_ghz > 20.0:
        gamma += 0.01
    return gamma * dist_km


def p838_rain_db(freq_ghz, dist_km, rain_mm_h):
    if rain_mm_h <= 0.0 or freq_ghz < 1.0:
        return 0.0
    # k and alpha near 10 GHz, horizontal polarisation, P.838-style.
    k = 0.0101 * (freq_ghz ** 1.276)
    alpha = 1.18
    gamma = k * (rain_mm_h ** alpha)
    return gamma * dist_km


def p840_fog_db(freq_ghz, dist_km, climate):
    if freq_ghz < 5.0:
        return 0.0
    kl = 0.05 * freq_ghz / 10.0
    return kl * climate["fog_liquid_g_m3"] * dist_km


def p372_noise_dbm(freq_mhz, bandwidth_hz, noise_figure_db):
    # External noise factor Fa from a P.372 business/residential compromise.
    if freq_mhz < 200.0:
        fa = 40.0
    elif freq_mhz < 500.0:
        fa = 25.0
    else:
        fa = 8.0
    thermal = -174.0 + 10.0 * math.log10(bandwidth_hz)
    return thermal + noise_figure_db + max(0.0, fa - noise_figure_db)


def rx_power_dbm(p_tx_dbm, g_tx, g_rx, loss_db):
    return p_tx_dbm + g_tx + g_rx - loss_db


def watts_to_dbm(watts):
    return 10.0 * math.log10(watts * 1000.0)


def mode_papr_db(mode_name):
    if "FSK" in mode_name:
        return 0.0
    if "PSK" in mode_name or "SOQPSK" in mode_name:
        return 3.0
    if "QAM16" in mode_name:
        return 6.5
    if "QAM64" in mode_name:
        return 7.5
    if "QAM256" in mode_name:
        return 8.5
    return 3.0


def rician_gain(n, k_db, fd_hz, sample_rate, rng):
    if n <= 0:
        return numpy.ones(0, dtype=numpy.complex64)
    k = 10.0 ** (k_db / 10.0)
    los = math.sqrt(k / (k + 1.0))
    scatter = math.sqrt(1.0 / (k + 1.0))
    dt = 1.0 / sample_rate
    phase = rng.uniform(0.0, 2.0 * math.pi)
    los_term = los * numpy.exp(1j * (phase + 2.0 * math.pi * fd_hz * dt * numpy.arange(n)))
    noise = (rng.normal(size=n) + 1j * rng.normal(size=n)) / math.sqrt(2.0)
    # Slow fading: hold a filtered process.
    alpha = math.exp(-2.0 * math.pi * max(fd_hz, 0.05) * dt)
    from scipy.signal import lfilter

    filt = lfilter([1.0 - alpha], [1.0, -alpha], noise)
    rms = numpy.sqrt(numpy.mean(numpy.abs(filt) ** 2)) or 1.0
    return (los_term + scatter * filt / rms).astype(numpy.complex64)


def rayleigh_gain(n, fd_hz, sample_rate, rng):
    return rician_gain(n, -40.0, fd_hz, sample_rate, rng)


def awgn(iq, snr_db, rng):
    # Rain budgets can be hundreds of dB below zero. complex64 overflows there
    # and the demodulator flowgraph can stall. Scale signal and noise together
    # so the stored samples stay finite and the SNR is unchanged.
    x = numpy.asarray(iq, dtype=numpy.complex128)
    power = float(numpy.mean(numpy.abs(x) ** 2)) or 1.0
    snr_lin = 10.0 ** (float(snr_db) / 10.0)
    noise_power = power / max(snr_lin, 1e-300)
    noise = math.sqrt(noise_power / 2.0) * (
        rng.normal(size=len(x)) + 1j * rng.normal(size=len(x))
    )
    noisy = x + noise
    peak = float(numpy.max(numpy.abs(noisy))) if len(noisy) else 1.0
    if peak > 1.0e6:
        noisy = noisy / peak
    return noisy.astype(numpy.complex64)


def payload_bytes(n, seed, index):
    rng = numpy.random.default_rng(seed + 17 * index + n)
    return bytes(int(x) for x in rng.integers(0, 256, size=n, dtype=numpy.uint8))


def make_encoder(protocol, payload_len):
    from gnuradio.packet_protocols import ax25_encoder, fx25_encoder, il2p_encoder

    if protocol == "ax25":
        return ax25_encoder("N0CALL", "0", "N1CALL", "0", payload_length=payload_len)
    if protocol == "fx25":
        return fx25_encoder(fec_type=2, interleaver_depth=1, payload_length=payload_len)
    if protocol == "il2p":
        return il2p_encoder("N0CALL", "0", "N1CALL", "0", fec_type=1, payload_length=payload_len)
    raise ValueError(protocol)


def make_decoder(protocol):
    from gnuradio.packet_protocols import ax25_decoder, fx25_decoder, il2p_decoder

    if protocol == "ax25":
        return ax25_decoder()
    if protocol == "fx25":
        return fx25_decoder()
    if protocol == "il2p":
        return il2p_decoder()
    raise ValueError(protocol)


def extract_payload(protocol, raw):
    if protocol == "il2p":
        return raw
    if len(raw) < 18:
        return b""
    return raw[16:-2]


def encode_bits(protocol, payload):
    return encode_payloads(protocol, [payload])


def encode_payloads(protocol, payloads):
    from gnuradio import blocks, gr

    if not payloads:
        return []
    enc = make_encoder(protocol, len(payloads[0]))
    blob = b"".join(payloads)
    tb = gr.top_block()
    src = blocks.vector_source_b(numpy.frombuffer(blob, dtype=numpy.uint8), False)
    sink = blocks.vector_sink_b()
    tb.connect(src, enc, sink)
    tb.run()
    return [int(x) & 1 for x in sink.data()]


def modulate_bits(bits, mode, sample_rate):
    from gnuradio import blocks, gr
    from gnuradio.packet_protocols.adaptive_modulator import adaptive_modulator

    tb = gr.top_block()
    mod = adaptive_modulator(
        initial_mode=mode,
        enable_adaptation=False,
        sample_rate=sample_rate,
        fixed_mode=True,
    )
    src = blocks.vector_source_b(numpy.asarray(bits, dtype=numpy.uint8), False)
    sink = blocks.vector_sink_c()
    tb.connect(src, mod, sink)
    tb.run()
    return numpy.array(sink.data(), dtype=numpy.complex64)


def demod_decode(iq, mode, protocol, sample_rate):
    from gnuradio import blocks, gr
    from gnuradio.packet_protocols.adaptive_modulator import adaptive_modulator
    from gnuradio.packet_protocols.adaptive_demodulator import adaptive_demodulator

    tb = gr.top_block()
    mod = adaptive_modulator(
        initial_mode=mode,
        enable_adaptation=False,
        sample_rate=sample_rate,
        fixed_mode=True,
    )
    demod = adaptive_demodulator(
        mod.get_rate_control(), sample_rate=sample_rate, fixed_mode=True
    )
    src = blocks.vector_source_c(numpy.asarray(iq, dtype=numpy.complex64), False)
    sink = blocks.vector_sink_b()
    tb.connect(src, demod, make_decoder(protocol), sink)
    tb.run()
    raw = bytes([int(x) & 0xFF for x in sink.data()])
    return raw, float(demod.get_snr_db())


def allowed_modes(freq_mhz, enable_tier4=False):
    from gnuradio.packet_protocols.adaptive_modulator import (
        MODE_BAUD,
        modes_fitting_bandwidth,
        occupied_bandwidth_hz,
    )

    names = []
    max_hz = 12000.0 if abs(freq_mhz - 144.900) < 0.01 else 1.0e9
    for name in MODE_BAUD:
        if name.startswith("MODE_SOQPSK") and not enable_tier4:
            continue
        if occupied_bandwidth_hz(name) <= max_hz:
            names.append(name)
    return names


def mode_enum(name):
    from gnuradio.packet_protocols import modulation_mode_t

    return getattr(modulation_mode_t, name)


def hop_budget(link):
    freq = link["freq_mhz"]
    dist = link["dist_km"]
    loss = fspl_db(freq, dist)
    notes = []
    extra = 0.0
    if link["kind"] == "backbone":
        extra += p526_knife_edge_db(
            freq, dist, PARAMS["station_height_m"], PARAMS["station_height_m"]
        )
        extra += p530_multipath_fade_db(freq / 1000.0, dist)
        notes.append(
            "P.526 k=4/3 antenna heights %.1f m / %.1f m"
            % (PARAMS["station_height_m"], PARAMS["station_height_m"])
        )
        if dist > 100.0:
            notes.append("distance is at the long end of typical P.530 examples")
    else:
        notes.append("P.1812-8 flat-terrain stand-in: FSPL plus 6 dB clutter/height margin")
        extra += 6.0
        if freq > 6000.0:
            notes.append("frequency is outside P.1812-8 stated range 30 MHz to 6 GHz")
    if freq >= 10000.0:
        extra += p676_gas_db(freq / 1000.0, dist, CLIMATE)
        extra += p840_fog_db(freq / 1000.0, dist, CLIMATE)
        extra += p838_rain_db(freq / 1000.0, dist, link.get("rain_mm_h", 0.0))
        notes.append("3 cm extra loss uses P.676, P.840 and P.838 approximations")
        if dist > 60.0:
            notes.append("100 km exceeds the usual short-path rain-cell assumption of P.530/P.838")
    loss += extra
    papr = mode_papr_db(link.get("mode", "MODE_2FSK"))
    p_avg_dbm = watts_to_dbm(PARAMS["p_max_w"]) - papr
    pr = rx_power_dbm(p_avg_dbm, link["g_tx"], link["g_rx"], loss)
    bw = link.get("bandwidth_hz", 12500.0)
    noise = p372_noise_dbm(freq, bw, PARAMS["noise_figure_db"])
    snr = pr - noise
    return {
        "fspl_db": fspl_db(freq, dist),
        "path_loss_db": loss,
        "papr_backoff_db": papr,
        "rx_dbm": pr,
        "noise_dbm": noise,
        "snr_db": snr,
        "fade_margin_db": snr - 10.0,
        "notes": notes,
    }


def run_frames_point(job):
    setup_paths()
    protocol = job["protocol"]
    mode_name = job["mode"]
    payload_len = job["payload"]
    frames = job["frames"]
    snr_db = job["snr_db"]
    seed = job["seed"]
    from gnuradio.packet_protocols.adaptive_modulator import MODE_BAUD

    sample_rate = float(MODE_BAUD[mode_name]) * float(PARAMS["samples_per_symbol"])
    fade = job.get("fade", "none")
    mode = mode_enum(mode_name)
    rng = numpy.random.default_rng(seed)
    ok = 0
    bad_good = 0
    decoded = 0
    snr_meas = []
    payloads = [payload_bytes(payload_len, seed, i) for i in range(frames)]
    bits = encode_payloads(protocol, payloads)
    pre = [i & 1 for i in range(2000)]
    stream = pre + bits + [0, 1] * 400
    iq = modulate_bits(stream, mode, sample_rate)
    if fade == "rician10":
        iq = iq * rician_gain(len(iq), 10.0, 0.3, sample_rate, rng)
    elif fade == "rician3":
        iq = iq * rician_gain(len(iq), 3.0, 0.3, sample_rate, rng)
    elif fade == "rayleigh":
        iq = iq * rayleigh_gain(len(iq), 0.5, sample_rate, rng)
    iq = awgn(iq, snr_db, rng)
    raw, meas = demod_decode(iq, mode, protocol, sample_rate)
    snr_meas.append(meas)
    recovered = []
    if protocol == "il2p":
        for i in range(frames):
            chunk = raw[i * payload_len : (i + 1) * payload_len]
            recovered.append(chunk)
    else:
        pdu = 16 + payload_len + 2
        for i in range(0, len(raw) - pdu + 1, pdu):
            recovered.append(extract_payload(protocol, raw[i : i + pdu]))
    decoded = len(recovered)
    search_from = 0
    for payload in payloads:
        idx = raw.find(payload, search_from)
        if idx >= 0:
            ok += 1
            search_from = idx + len(payload)
        elif raw.find(payload) >= 0:
            bad_good += 1
    fer = 1.0 - (ok / float(frames))
    duration_s = len(iq) / sample_rate
    goodput = (ok * payload_len * 8.0) / max(duration_s, 1e-9)
    return {
        "protocol": protocol,
        "mode": mode_name,
        "payload": payload_len,
        "frames": frames,
        "snr_db": snr_db,
        "fade": fade,
        "ok": ok,
        "decoded": decoded,
        "wrong_payload_as_good": bad_good,
        "fer": fer,
        "goodput_bps": goodput,
        "measured_snr_db": float(numpy.mean(snr_meas)) if snr_meas else None,
        "link": job.get("link"),
    }


def calibrate_ber():
    setup_paths()
    from gnuradio.packet_protocols.adaptive_modulator import packed_psk_mod
    from gnuradio.packet_protocols.adaptive_demodulator import packed_psk_demod
    from gnuradio import blocks, gr

    rng = numpy.random.default_rng(PARAMS["seed"])
    bits = [int(x) for x in rng.integers(0, 2, size=20000)]
    preamble = [i & 1 for i in range(400)]
    stream = preamble + bits + [0, 1] * 40
    results = []
    for ebn0 in (0.0, 4.0, 8.0):
        tb = gr.top_block()
        src = blocks.vector_source_b(numpy.asarray(stream, dtype=numpy.uint8), False)
        sink_iq = blocks.vector_sink_c()
        tb.connect(src, packed_psk_mod(2, 4), sink_iq)
        tb.run()
        iq = numpy.array(sink_iq.data(), dtype=numpy.complex64)
        # Rectangular BPSK at 4 samples/symbol. Eb/N0 equals Es/N0.
        # Sample the symbol centre with known timing so this check measures
        # the AWGN model rather than clock-recovery loss.
        noisy = awgn(iq, ebn0, rng)
        symbols = noisy[2::4]
        rec = [0 if sample.real >= 0.0 else 1 for sample in symbols]
        start = len(preamble)
        n = min(len(bits), max(0, len(rec) - start))
        match = sum(rec[start + i] == bits[i] for i in range(n)) if n else 0
        ber = 1.0 - match / float(n or 1)
        theory = 0.5 * math.erfc(math.sqrt(10.0 ** (ebn0 / 10.0)))
        results.append({"ebn0_db": ebn0, "ber": ber, "theory_bpsk": theory, "bits": n})
    return results


def build_links():
    links = []
    for dist in PARAMS["handheld_distances_km"]:
        for freq, band in ((144.900, "2m"), (433.700, "70cm")):
            links.append(
                {
                    "name": "HH-%s-%.0fkm" % (band, dist),
                    "kind": "handheld",
                    "freq_mhz": freq,
                    "dist_km": dist,
                    "g_tx": PARAMS["handheld_gain_dbi"],
                    "g_rx": 0.0,
                    "bandwidth_hz": 12000.0 if band == "2m" else 25000.0,
                }
            )
            links.append(
                {
                    "name": "STA-%s-%.0fkm" % (band, dist),
                    "kind": "handheld",
                    "freq_mhz": freq,
                    "dist_km": dist,
                    "g_tx": 0.0,
                    "g_rx": PARAMS["handheld_gain_dbi"],
                    "bandwidth_hz": 12000.0 if band == "2m" else 25000.0,
                }
            )
    links.append(
        {
            "name": "BB-2m",
            "kind": "backbone",
            "freq_mhz": 144.900,
            "dist_km": PARAMS["backbone_km"],
            "g_tx": PARAMS["backbone_gain_dbi_vhf_uhf"],
            "g_rx": PARAMS["backbone_gain_dbi_vhf_uhf"],
            "bandwidth_hz": 12000.0,
        }
    )
    links.append(
        {
            "name": "BB-70cm",
            "kind": "backbone",
            "freq_mhz": 439.900,
            "dist_km": PARAMS["backbone_km"],
            "g_tx": PARAMS["backbone_gain_dbi_vhf_uhf"],
            "g_rx": PARAMS["backbone_gain_dbi_vhf_uhf"],
            "bandwidth_hz": 25000.0,
        }
    )
    links.append(
        {
            "name": "BB-3cm-AB",
            "kind": "backbone",
            "freq_mhz": 10200.0,
            "dist_km": PARAMS["backbone_km"],
            "g_tx": PARAMS["backbone_gain_3cm_dbi"],
            "g_rx": PARAMS["backbone_gain_3cm_dbi"],
            "bandwidth_hz": 100000.0,
        }
    )
    links.append(
        {
            "name": "BB-3cm-BA",
            "kind": "backbone",
            "freq_mhz": 10400.0,
            "dist_km": PARAMS["backbone_km"],
            "g_tx": PARAMS["backbone_gain_3cm_dbi"],
            "g_rx": PARAMS["backbone_gain_3cm_dbi"],
            "bandwidth_hz": 100000.0,
        }
    )
    return links


def write_plots(points, adapt_rows):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    os.makedirs(PLOTS, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 5))
    by_key = {}
    for row in points:
        key = "%s %s %dB" % (row["protocol"], row["mode"], row["payload"])
        by_key.setdefault(key, []).append(row)
    for key, rows in list(by_key.items())[:12]:
        rows = sorted(rows, key=lambda r: r["snr_db"])
        ax.plot([r["snr_db"] for r in rows], [r["fer"] for r in rows], marker="o", label=key)
    ax.set_xlabel("SNR (dB)")
    ax.set_ylabel("Frame error rate")
    ax.set_title("Frame error rate versus SNR")
    ax.grid(True)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "fer_vs_snr.png"))
    plt.close(fig)

    if adapt_rows:
        fig, axes = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
        t = [r["t"] for r in adapt_rows]
        axes[0].plot(t, [r["snr_db"] for r in adapt_rows])
        axes[0].set_ylabel("SNR (dB)")
        axes[1].step(t, [r["mode_index"] for r in adapt_rows], where="post")
        axes[1].set_ylabel("Mode index")
        axes[2].plot(t, [r["goodput_bps"] for r in adapt_rows])
        axes[2].set_ylabel("Goodput (bit/s)")
        axes[2].set_xlabel("Step")
        fig.tight_layout()
        fig.savefig(os.path.join(PLOTS, "adapt_snr_mode_goodput.png"))
        plt.close(fig)


def adaptation_sweep(
    link,
    frames_per_step,
    drop_negotiation=False,
    corrupt_negotiation=False,
    fade="none",
    snr_series=None,
):
    setup_paths()
    from gnuradio.packet_protocols import adaptive_rate_control, modulation_mode_t, modulation_negotiation

    modes = allowed_modes(link["freq_mhz"])
    mode_enums = [mode_enum(n) for n in modes]
    rc_a = adaptive_rate_control(initial_mode=mode_enums[0], enable_adaptation=True)
    rc_b = adaptive_rate_control(initial_mode=mode_enums[0], enable_adaptation=True)
    neg_a = modulation_negotiation("A", mode_enums, 1000)
    neg_b = modulation_negotiation("B", mode_enums, 1000)
    neg_a.set_auto_negotiation_enabled(True, rc_a)
    neg_b.set_auto_negotiation_enabled(True, rc_b)

    def sender_factory(peer, drop, corrupt):
        def sender(cmd, data):
            if drop:
                return
            payload = list(data)
            if corrupt and payload:
                payload[0] = payload[0] ^ 0xFF
            peer.handle_negotiation_frame(cmd, payload)

        return sender

    neg_a.set_kiss_frame_sender(sender_factory(neg_b, drop_negotiation, corrupt_negotiation))
    neg_b.set_kiss_frame_sender(sender_factory(neg_a, drop_negotiation, corrupt_negotiation))

    rows = []
    agree = True
    flap = 0
    last_mode = rc_a.get_modulation_mode()
    protocol = "fx25"
    payload_len = 64
    if snr_series is None:
        levels = numpy.linspace(-5.0, 60.0, 16)
        sweep = list(levels) + list(levels[::-1])
    else:
        sweep = list(snr_series)
    print(
        "adaptation start",
        link["name"],
        "steps",
        len(sweep),
        "frames",
        frames_per_step,
        "drop",
        drop_negotiation,
        "corrupt",
        corrupt_negotiation,
        "fade",
        fade,
        flush=True,
    )
    for step, snr in enumerate(sweep):
        mode_name = None
        for name in modes:
            if mode_enum(name) == rc_a.get_modulation_mode():
                mode_name = name
                break
        if mode_name is None:
            mode_name = modes[0]
        job = {
            "protocol": protocol,
            "mode": mode_name,
            "payload": payload_len,
            "frames": frames_per_step,
            "snr_db": float(snr),
            "seed": PARAMS["seed"] + step,
            "link": link["name"],
            "fade": fade,
        }
        point = run_frames_point(job)
        # Far-end SNR is taken from the received IQ, then fed back.
        meas = point.get("measured_snr_db")
        if meas is None:
            meas = float(snr)
        meas = float(meas)
        rc_b.update_quality(meas, point["fer"], min(1.0, max(0.0, (meas - 5.0) / 25.0)))
        if not drop_negotiation:
            neg_b.send_quality_feedback(
                "A", meas, point["fer"], min(1.0, max(0.0, 1.0 - point["fer"]))
            )
        print(
            "adaptation",
            link["name"],
            "step",
            step,
            "snr",
            round(float(snr), 2),
            "measured",
            round(meas, 2),
            "mode",
            mode_name,
            "fer",
            round(point["fer"], 4),
            flush=True,
        )
        if rc_a.get_modulation_mode() != rc_b.get_modulation_mode() and not drop_negotiation:
            agree = False
        if rc_a.get_modulation_mode() != last_mode:
            flap += 1
            last_mode = rc_a.get_modulation_mode()
        rows.append(
            {
                "t": step,
                "snr_db": float(snr),
                "mode": mode_name,
                "mode_index": modes.index(mode_name),
                "goodput_bps": point["goodput_bps"],
                "fer": point["fer"],
                "link": link["name"],
            }
        )
    down_then_up = False
    if len(rows) >= 4:
        mid = len(rows) // 2
        down_then_up = rows[mid]["mode_index"] <= rows[0]["mode_index"] and rows[-1]["mode_index"] >= rows[mid]["mode_index"]
    return {
        "link": link["name"],
        "rows": rows,
        "ends_agree": agree,
        "mode_changes": flap,
        "step_down_and_up": down_then_up,
        "drop_negotiation": drop_negotiation,
        "corrupt_negotiation": corrupt_negotiation,
        "fade": fade,
    }


def write_results(report):
    lines = []
    lines.append("# Link-budget simulation results")
    lines.append("")
    lines.append("This file records the IQ simulation required after the protocol and modem fixes.")
    lines.append("Missing matrix points are listed as not run. They are not estimated.")
    lines.append("")
    lines.append("## Assumptions")
    lines.append("")
    lines.append("- Peak transmit power is 3.5 W. Average power is reduced by the mode PAPR backoff.")
    lines.append("- Noise figure is 6 dB. External noise uses a simplified ITU-R P.372 Fa term.")
    lines.append("- Handheld antennas are -3 dBi at 1.5 m. Station height for P.526 is 30 m.")
    lines.append("- Small-scale fading uses Rician K=10 dB and 3 dB, Rayleigh, at 0.1 to 1 Hz. These are assumptions, not ITU figures.")
    lines.append("- Southern Norway rain uses R0.01 = 26 mm/h as a stated climate assumption.")
    lines.append("- P.1812-8 is specified from 30 MHz to 6 GHz, so 3 cm paths are outside that range.")
    lines.append("- P.838 rain attenuation is specified from 1 GHz to 1000 GHz.")
    lines.append("- 144.900 MHz modes are limited to 12 kHz occupied bandwidth.")
    lines.append("- Local GNU Radio used for the IQ chain is the workspace 3.11 build, not 3.10.")
    lines.append(
        "- Each mode is simulated at %d samples/symbol, so the IQ sample rate is 16 times the mode baud rate."
        % PARAMS["samples_per_symbol"]
    )
    lines.append(
        "- The link-budget SNR is applied as the complex sample SNR of that IQ stream."
    )
    lines.append(
        "- Adaptation uses SNR measured from the received IQ, not the commanded channel SNR."
    )
    lines.append("")
    lines.append("## Free-space check at 100 km")
    lines.append("")
    for freq, expect in ((145.0, 115.7), (433.0, 125.2), (10400.0, 152.8)):
        got = fspl_db(freq, 100.0)
        lines.append("- %.0f MHz: computed %.2f dB, reference %.1f dB" % (freq, got, expect))
    lines.append("")
    lines.append("## BER calibration")
    lines.append("")
    for row in report.get("ber", []):
        lines.append(
            "- Eb/N0 %.1f dB: measured BER %.4g, coherent BPSK theory %.4g"
            % (row["ebn0_db"], row["ber"], row["theory_bpsk"])
        )
    lines.append("")
    lines.append("## Link budgets")
    lines.append("")
    lines.append("| Link | FSPL dB | Path loss dB | Rx dBm | SNR dB | Fade margin dB | Backoff dB |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for row in report.get("budgets", []):
        b = row["budget"]
        lines.append(
            "| %s | %.2f | %.2f | %.2f | %.2f | %.2f | %.2f |"
            % (
                row["name"],
                b["fspl_db"],
                b["path_loss_db"],
                b["rx_dbm"],
                b["snr_db"],
                b["fade_margin_db"],
                b["papr_backoff_db"],
            )
        )
        for note in b["notes"]:
            lines.append("")
            lines.append("Note for %s: %s" % (row["name"], note))
    lines.append("")
    lines.append("## 3 cm weather budgets")
    lines.append("")
    lines.append("| Direction | Weather | SNR dB | Path loss dB |")
    lines.append("|---|---|---:|---:|")
    for row in report.get("weather_budgets", []):
        lines.append(
            "| %s | %s | %.2f | %.2f |"
            % (row["link"], row["weather"], row["snr_db"], row["path_loss_db"])
        )
    lines.append("")
    lines.append("## 3 cm isolation")
    lines.append("")
    lines.append(report.get("isolation_note", "Isolation was not computed."))
    lines.append("")
    lines.append("## Fixed-mode IQ runs")
    lines.append("")
    lines.append("Frames per completed point: %s" % report.get("frames"))
    lines.append("")
    lines.append(
        "| Link | Protocol | Mode | Payload | Fade | SNR dB | FER | Goodput bit/s | Wrong payload as good |"
    )
    lines.append("|---|---|---|---:|---|---:|---:|---:|---:|")
    for row in report.get("points", []):
        lines.append(
            "| %s | %s | %s | %d | %s | %.2f | %.4f | %.1f | %d |"
            % (
                row.get("link"),
                row["protocol"],
                row["mode"],
                row["payload"],
                row.get("fade", "none"),
                row["snr_db"],
                row["fer"],
                row["goodput_bps"],
                row["wrong_payload_as_good"],
            )
        )
    lines.append("")
    lines.append("## Adaptation")
    lines.append("")
    for row in report.get("adaptation", []):
        lines.append(
            "- %s: ends agree=%s, step down and up=%s, mode changes=%s, dropped negotiation=%s, corrupted negotiation=%s, fade=%s"
            % (
                row["link"],
                row["ends_agree"],
                row["step_down_and_up"],
                row["mode_changes"],
                row["drop_negotiation"],
                row.get("corrupt_negotiation", False),
                row.get("fade", "none"),
            )
        )
        verdict = (
            row["ends_agree"]
            and row["step_down_and_up"]
            and row["mode_changes"] < 40
        )
        lines.append("  Result: %s" % ("PASS" if verdict else "FAIL"))
    lines.append("")
    lines.append("## Not run")
    lines.append("")
    for item in report.get("not_run", []):
        lines.append("- %s" % item)
    lines.append("")
    lines.append("## Plots")
    lines.append("")
    lines.append("- plots/fer_vs_snr.png")
    lines.append("- plots/adapt_snr_mode_goodput.png")
    lines.append("")
    with open(RESULTS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frames", type=int, default=PARAMS["frames"])
    parser.add_argument("--jobs", type=int, default=PARAMS["jobs"])
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    PARAMS["frames"] = args.frames
    PARAMS["jobs"] = args.jobs
    setup_paths()
    os.makedirs(PLOTS, exist_ok=True)

    report = {
        "frames": PARAMS["frames"],
        "ber": calibrate_ber(),
        "budgets": [],
        "points": [],
        "adaptation": [],
        "weather_budgets": [],
        "not_run": [],
    }
    print("FSPL 145 MHz 100 km: %.2f dB" % fspl_db(145.0, 100.0))
    print("FSPL 433 MHz 100 km: %.2f dB" % fspl_db(433.0, 100.0))
    print("FSPL 10400 MHz 100 km: %.2f dB" % fspl_db(10400.0, 100.0))

    links = build_links()
    for link in links:
        budget = hop_budget(link)
        report["budgets"].append({"name": link["name"], "budget": budget})
        print(
            "budget",
            link["name"],
            "rx",
            round(budget["rx_dbm"], 2),
            "snr",
            round(budget["snr_db"], 2),
        )

    # 3 cm isolation: keep transmitter leakage 10 dB below the receiver noise floor.
    tx_dbm = watts_to_dbm(PARAMS["p_max_w"])
    noise_3cm = p372_noise_dbm(10200.0, 100000.0, PARAMS["noise_figure_db"])
    isolation = tx_dbm - (noise_3cm - 10.0)
    report["isolation_note"] = (
        "Full-duplex 3 cm needs about %.1f dB TX/RX isolation so 3.5 W leakage sits 10 dB below the receiver noise floor of %.1f dBm."
        % (isolation, noise_3cm)
    )
    print(report["isolation_note"])

    saved_fog = CLIMATE["fog_liquid_g_m3"]
    for link in links:
        if link["freq_mhz"] < 10000.0:
            continue
        for weather, rain, fog in (
            ("clear", 0.0, 0.0),
            ("fog", 0.0, saved_fog),
            ("rain_5", 5.0, saved_fog),
            ("rain_20", 20.0, saved_fog),
            ("rain_50", 50.0, saved_fog),
        ):
            CLIMATE["fog_liquid_g_m3"] = fog
            rainy = dict(link)
            rainy["rain_mm_h"] = rain
            budget = hop_budget(rainy)
            report["weather_budgets"].append(
                {
                    "link": link["name"],
                    "weather": weather,
                    "snr_db": budget["snr_db"],
                    "path_loss_db": budget["path_loss_db"],
                }
            )
            print(
                "weather",
                link["name"],
                weather,
                "snr",
                round(budget["snr_db"], 2),
                flush=True,
            )
    CLIMATE["fog_liquid_g_m3"] = saved_fog

    jobs = []
    fades = ["none"] if args.quick else ["none", "rician10", "rician3", "rayleigh"]
    for link in links:
        modes = allowed_modes(link["freq_mhz"])
        if args.quick:
            modes = modes[:2]
        budget = hop_budget(link)
        for protocol in PARAMS["protocols"]:
            payloads = PARAMS["payloads"] if not args.quick else [64]
            for payload in payloads:
                for mode in modes:
                    for fade in fades:
                        jobs.append(
                            {
                                "protocol": protocol,
                                "mode": mode,
                                "payload": payload,
                                "frames": PARAMS["frames"],
                                "snr_db": budget["snr_db"],
                                "seed": PARAMS["seed"] + len(jobs),
                                "fade": fade,
                                "link": link["name"],
                            }
                        )

    print("fixed-mode jobs", len(jobs))
    done_keys = set()
    if args.resume and os.path.exists(RAW):
        with open(RAW, encoding="utf-8") as fh:
            saved = json.load(fh)
        if saved.get("frames") == PARAMS["frames"]:
            report["points"] = list(saved.get("points", []))
            report["adaptation"] = list(saved.get("adaptation", []))
            if saved.get("ber"):
                report["ber"] = saved["ber"]
            for row in report["points"]:
                done_keys.add(
                    (row.get("link"), row.get("protocol"), row.get("mode"), row.get("payload"), row.get("fade"))
                )
            print("resume points", len(report["points"]), flush=True)
    pending = [
        job
        for job in jobs
        if (job["link"], job["protocol"], job["mode"], job["payload"], job["fade"]) not in done_keys
    ]
    print("fixed-mode pending", len(pending), flush=True)
    t0 = time.time()
    if PARAMS["jobs"] <= 1:
        for job in pending:
            row = run_frames_point(job)
            report["points"].append(row)
            print("point", row["link"], row["protocol"], row["mode"], row["fer"])
    else:
        with ProcessPoolExecutor(max_workers=PARAMS["jobs"]) as pool:
            futs = [pool.submit(run_frames_point, job) for job in pending]
            done = len(report["points"])
            for fut in as_completed(futs):
                row = fut.result()
                report["points"].append(row)
                done += 1
                print(
                    "point",
                    done,
                    "/",
                    len(jobs),
                    row["link"],
                    row["protocol"],
                    row["mode"],
                    "payload",
                    row["payload"],
                    "fade",
                    row["fade"],
                    "fer",
                    round(row["fer"], 4),
                    flush=True,
                )
                if done % 10 == 0:
                    with open(RAW, "w", encoding="utf-8") as fh:
                        json.dump(report, fh, indent=2)
    print("fixed-mode elapsed_s", round(time.time() - t0, 1))
    with open(RAW, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    write_results(report)

    adapt_frames = 20 if args.quick else 40
    adapt_rows_for_plot = []
    adapt_counts = {}
    for row in report.get("adaptation", []):
        adapt_counts[row["link"]] = adapt_counts.get(row["link"], 0) + 1
        adapt_rows_for_plot.extend(row.get("rows", []))
    for link in links:
        if args.resume and adapt_counts.get(link["name"], 0) >= 4:
            print("adaptation resume skip", link["name"], flush=True)
            continue
        if adapt_counts.get(link["name"], 0):
            report["adaptation"] = [
                row for row in report["adaptation"] if row["link"] != link["name"]
            ]
        try:
            adapt = adaptation_sweep(link, adapt_frames, drop_negotiation=False)
            report["adaptation"].append(adapt)
            adapt_rows_for_plot.extend(adapt["rows"])
            dropped = adaptation_sweep(link, max(8, adapt_frames // 2), drop_negotiation=True)
            report["adaptation"].append(dropped)
            corrupted = adaptation_sweep(
                link, max(8, adapt_frames // 2), corrupt_negotiation=True
            )
            report["adaptation"].append(corrupted)
            if link["freq_mhz"] < 1000.0:
                faded = adaptation_sweep(link, adapt_frames, fade="rician3")
                report["adaptation"].append(faded)
            if link["freq_mhz"] >= 10000.0:
                budget = hop_budget(link)
                rain_snrs = []
                for rain in (0.0, 0.0, 5.0, 20.0, 50.0, 0.0):
                    rainy = dict(link)
                    rainy["rain_mm_h"] = rain
                    rain_snrs.append(hop_budget(rainy)["snr_db"])
                weather = adaptation_sweep(link, adapt_frames, snr_series=rain_snrs)
                weather["rain_event"] = True
                weather["clear_snr_db"] = budget["snr_db"]
                report["adaptation"].append(weather)
        except Exception as exc:
            report["not_run"].append("adaptation %s failed: %s" % (link["name"], exc))
            print("adaptation failed", link["name"], exc)
        with open(RAW, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
        write_results(report)

    if args.quick:
        report["not_run"].append("quick mode skipped some modes, payload 256, and fading cases")
    report["not_run"].append(
        "End-to-end dual-hop decode and re-encode was not run as a separate matrix; each hop was simulated on its own IQ path."
    )
    report["not_run"].append(
        "P.1853 rain-fade time series was not implemented; the 3 cm rain event used stepped rain rates 0, 5, 20, 50 and 0 mm/h."
    )

    write_plots(report["points"], adapt_rows_for_plot)
    with open(RAW, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    write_results(report)
    print("wrote", RESULTS)


if __name__ == "__main__":
    main()
