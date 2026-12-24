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
    "station_height_m": 300.0,
    "backbone_km": 100.0,
    "backbone_gain_dbi_vhf_uhf": 10.0,
    "backbone_gain_3cm_dbi": 20.0,
    # Each mode is simulated at 16 samples/symbol. That keeps every baud rate
    # on an integer clock, including 16FSK, and keeps a 1000-frame 256-byte
    # capture inside memory. Hop C/N0 is converted to sample SNR from the
    # sample rate of the mode in use.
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

    Reported as required margin only. It is not subtracted from median SNR.
    """
    if freq_ghz < 0.7:
        return 0.0
    return max(0.0, 10.0 * math.log10(max(dist_km, 1.0)) + 5.0 * math.log10(freq_ghz) - 2.0)


def p530_rain_effective_path_km(dist_km, rain_r001_mm_h):
    """ITU-R P.530 effective rain path length."""
    d0 = 35.0 * math.exp(-0.015 * max(rain_r001_mm_h, 0.0))
    return dist_km / (1.0 + dist_km / max(d0, 1e-6))


def p676_gas_db(freq_ghz, dist_km, climate):
    if freq_ghz < 1.0:
        return 0.006 * dist_km
    # Dry-air plus water-vapour approximation near 10 GHz.
    gamma = 0.008 + 0.0004 * climate["water_vapour_g_m3"]
    if freq_ghz > 20.0:
        gamma += 0.01
    return gamma * dist_km


# ITU-R P.838-3 Table 5 coefficients for horizontal polarisation.
# Frequency GHz, kH, alphaH.
_P838_KH = (
    (1.0, 0.0000259, 0.9691),
    (2.0, 0.0000847, 1.0664),
    (4.0, 0.0001071, 1.6009),
    (6.0, 0.0007056, 1.5900),
    (8.0, 0.004115, 1.3905),
    (10.0, 0.01217, 1.2571),
    (11.0, 0.01772, 1.2140),
    (12.0, 0.02386, 1.1825),
    (15.0, 0.04481, 1.1233),
    (20.0, 0.09164, 1.0568),
)


def p838_specific_attenuation_db_per_km(freq_ghz, rain_mm_h):
    if rain_mm_h <= 0.0 or freq_ghz < 1.0:
        return 0.0
    table = _P838_KH
    if freq_ghz <= table[0][0]:
        k, alpha = table[0][1], table[0][2]
    elif freq_ghz >= table[-1][0]:
        k, alpha = table[-1][1], table[-1][2]
    else:
        k, alpha = table[-1][1], table[-1][2]
        for i in range(len(table) - 1):
            f0, k0, a0 = table[i]
            f1, k1, a1 = table[i + 1]
            if f0 <= freq_ghz <= f1:
                # Recommendation ITU-R P.838-3 interpolates log(k) and alpha in log(f).
                t = (math.log(freq_ghz) - math.log(f0)) / (math.log(f1) - math.log(f0))
                k = math.exp(math.log(k0) + t * (math.log(k1) - math.log(k0)))
                alpha = a0 + t * (a1 - a0)
                break
    return k * (rain_mm_h ** alpha)


def p838_rain_db(freq_ghz, dist_km, rain_mm_h, rain_r001_mm_h=None):
    if rain_mm_h <= 0.0 or freq_ghz < 1.0:
        return 0.0
    if rain_r001_mm_h is None:
        rain_r001_mm_h = CLIMATE["rain_r001_mm_h"]
    gamma = p838_specific_attenuation_db_per_km(freq_ghz, rain_mm_h)
    return gamma * p530_rain_effective_path_km(dist_km, rain_r001_mm_h)


def p840_fog_db(freq_ghz, dist_km, climate):
    if freq_ghz < 5.0:
        return 0.0
    kl = 0.05 * freq_ghz / 10.0
    return kl * climate["fog_liquid_g_m3"] * dist_km


def p372_rural_fam_db(freq_mhz):
    """ITU-R P.372 median man-made noise factor for a rural site."""
    freq_mhz = max(float(freq_mhz), 0.3)
    return 67.2 - 27.7 * math.log10(freq_mhz)


def p372_noise_density_dbm_hz(freq_mhz, noise_figure_db):
    fam = p372_rural_fam_db(freq_mhz)
    fa_lin = 10.0 ** (fam / 10.0)
    nf_lin = 10.0 ** (noise_figure_db / 10.0)
    total = fa_lin + nf_lin - 1.0
    return -174.0 + 10.0 * math.log10(max(total, 1e-12))


def p372_noise_dbm(freq_mhz, bandwidth_hz, noise_figure_db):
    return p372_noise_density_dbm_hz(freq_mhz, noise_figure_db) + 10.0 * math.log10(
        bandwidth_hz
    )


def sample_snr_db(cn0_dbhz, sample_rate_hz):
    return float(cn0_dbhz) - 10.0 * math.log10(float(sample_rate_hz))


_P1812 = None
_P1812_ERROR = None


def load_p1812():
    global _P1812, _P1812_ERROR
    if _P1812 is not None or _P1812_ERROR is not None:
        return _P1812
    candidates = [
        os.environ.get("PY1812_SRC", ""),
        "/tmp/pp-fix-refs/Py1812/src",
        os.path.join(HERE, "Py1812", "src"),
    ]
    for path in candidates:
        if path and os.path.isdir(path) and path not in sys.path:
            sys.path.insert(0, path)
    try:
        from Py1812 import P1812

        _P1812 = P1812
    except Exception as exc:
        _P1812_ERROR = str(exc)
        _P1812 = None
    return _P1812


def p1812_loss_db(freq_mhz, dist_km, h_tx_m, h_rx_m):
    """Basic transmission loss from Recommendation ITU-R P.1812-8 via Py1812."""
    model = load_p1812()
    if model is None:
        raise RuntimeError("Py1812 is not available: %s" % (_P1812_ERROR or "import failed"))
    n = max(3, int(round(dist_km / 0.25)) + 1)
    d = numpy.linspace(0.0, float(dist_km), n)
    # Smooth-earth inland path. Terrain is 0 m AMSL; antenna heights are AGL.
    h = numpy.zeros(n)
    clutter = numpy.full(n, 10.0)
    zone = numpy.full(n, 4)
    lat_tx = 60.0
    lon_tx = 10.0
    dlon = float(dist_km) / (111.320 * math.cos(math.radians(lat_tx)))
    lb, _ep = model.bt_loss(
        freq_mhz / 1000.0,
        50.0,
        d,
        h,
        clutter,
        zone,
        float(h_tx_m),
        float(h_rx_m),
        2,
        lat_tx,
        lat_tx,
        lon_tx,
        lon_tx + dlon,
        pL=50.0,
    )
    return float(lb)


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


def demod_bits(iq, mode, sample_rate):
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
    tb.connect(src, demod, sink)
    tb.run()
    bits = [int(x) & 1 for x in sink.data()]
    return bits, float(demod.get_snr_db())


def decode_bits(protocol, bits):
    from gnuradio import blocks, gr

    tb = gr.top_block()
    src = blocks.vector_source_b(numpy.asarray(bits, dtype=numpy.uint8), False)
    sink = blocks.vector_sink_b()
    tb.connect(src, make_decoder(protocol), sink)
    tb.run()
    return bytes([int(x) & 0xFF for x in sink.data()])


def demod_decode(iq, mode, protocol, sample_rate):
    bits, snr = demod_bits(iq, mode, sample_rate)
    return decode_bits(protocol, bits), snr, bits


def estimate_ber(tx_bits, rx_bits):
    """Estimate demodulated bit error rate after aligning the received stream.

    A 1000-frame capture is long enough for the demodulator delay to exceed a
    few hundred bits. Search a unique transmitted window, then count bit
    errors on the overlapping aligned region.
    """
    if not tx_bits or not rx_bits:
        return 1.0
    tx = numpy.asarray(tx_bits, dtype=numpy.int8)
    rx = numpy.asarray(rx_bits, dtype=numpy.int8)
    win = 256
    start_tx = 2000 if len(tx) > 2000 + win else 0
    if len(tx) < start_tx + win or len(rx) < win:
        start_tx = 0
        win = min(64, len(tx), len(rx))
    if win <= 0:
        return 1.0
    needle = (1 - 2 * tx[start_tx : start_tx + win]).astype(numpy.int16)
    search_len = min(len(rx), start_tx + 30000)
    search = (1 - 2 * rx[:search_len]).astype(numpy.int16)
    if len(search) < win:
        return 1.0
    corr = numpy.correlate(search, needle, mode="valid")
    pos = int(numpy.argmax(corr))
    delay = pos - start_tx
    if delay >= 0:
        tx_al = tx
        rx_al = rx[delay:]
    else:
        tx_al = tx[-delay:]
        rx_al = rx
    n = min(len(tx_al), len(rx_al))
    if n <= 0:
        return 1.0
    return float(numpy.mean(tx_al[:n] != rx_al[:n]))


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
    notes = []
    extra = 0.0
    required_margin = 0.0
    if link["kind"] == "backbone":
        loss = fspl_db(freq, dist)
        extra += p526_knife_edge_db(
            freq, dist, PARAMS["station_height_m"], PARAMS["station_height_m"]
        )
        required_margin = p530_multipath_fade_db(freq / 1000.0, dist)
        notes.append(
            "P.526 k=4/3 antenna heights %.1f m / %.1f m above smooth earth"
            % (PARAMS["station_height_m"], PARAMS["station_height_m"])
        )
        notes.append(
            "P.530 multipath fade depth %.2f dB is required margin only and is not subtracted from median SNR"
            % required_margin
        )
        if dist > 100.0:
            notes.append("distance is at the long end of typical P.530 examples")
    else:
        h_tx = link.get("h_tx_m", PARAMS["handheld_height_m"])
        h_rx = link.get("h_rx_m", PARAMS["station_height_m"])
        if freq > 6000.0:
            loss = fspl_db(freq, dist)
            notes.append("frequency is outside P.1812-8 stated range 30 MHz to 6 GHz")
        else:
            loss = p1812_loss_db(freq, dist, h_tx, h_rx)
            notes.append(
                "P.1812-8 via Py1812, smooth inland path, heights %.1f m / %.1f m"
                % (h_tx, h_rx)
            )
    if freq >= 10000.0:
        extra += p676_gas_db(freq / 1000.0, dist, CLIMATE)
        extra += p840_fog_db(freq / 1000.0, dist, CLIMATE)
        extra += p838_rain_db(freq / 1000.0, dist, link.get("rain_mm_h", 0.0))
        notes.append(
            "3 cm extra loss uses P.676, P.840 and P.838-3 with the P.530 effective rain path"
        )
    loss += extra
    papr = mode_papr_db(link.get("mode", "MODE_2FSK"))
    p_avg_dbm = watts_to_dbm(PARAMS["p_max_w"]) - papr
    pr = rx_power_dbm(p_avg_dbm, link["g_tx"], link["g_rx"], loss)
    n0 = p372_noise_density_dbm_hz(freq, PARAMS["noise_figure_db"])
    cn0 = pr - n0
    bw = link.get("bandwidth_hz", 12500.0)
    noise = n0 + 10.0 * math.log10(bw)
    snr = cn0 - 10.0 * math.log10(bw)
    notes.append(
        "Rural P.372 Fam %.2f dB at %.3f MHz; C/N0 %.2f dB-Hz"
        % (p372_rural_fam_db(freq), freq, cn0)
    )
    return {
        "fspl_db": fspl_db(freq, dist),
        "path_loss_db": loss,
        "papr_backoff_db": papr,
        "rx_dbm": pr,
        "noise_dbm": noise,
        "n0_dbm_hz": n0,
        "cn0_dbhz": cn0,
        "snr_db": snr,
        "required_margin_db": required_margin,
        "fade_margin_db": snr - 10.0 - required_margin,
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
    if "cn0_dbhz" in job:
        snr_db = sample_snr_db(job["cn0_dbhz"], sample_rate)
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
    raw, meas, rx_bits = demod_decode(iq, mode, protocol, sample_rate)
    snr_meas.append(meas)
    ber = estimate_ber(stream, rx_bits)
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
    sent = set(payloads)
    for delivered in recovered:
        if delivered not in sent:
            bad_good += 1
    search_from = 0
    for payload in payloads:
        idx = raw.find(payload, search_from)
        if idx >= 0:
            ok += 1
            search_from = idx + len(payload)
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
        "ber": ber,
        "goodput_bps": goodput,
        "measured_snr_db": float(numpy.mean(snr_meas)) if snr_meas else None,
        "link": job.get("link"),
        "sample_rate_hz": sample_rate,
        "cn0_dbhz": job.get("cn0_dbhz"),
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
            # Handheld-to-station and station-to-handheld now have identical
            # budgets: the gain sum and the P.1812 path are reciprocal.
            links.append(
                {
                    "name": "HHSTA-%s-%.0fkm" % (band, dist),
                    "kind": "handheld",
                    "freq_mhz": freq,
                    "dist_km": dist,
                    "g_tx": PARAMS["handheld_gain_dbi"],
                    "g_rx": 0.0,
                    "h_tx_m": PARAMS["handheld_height_m"],
                    "h_rx_m": PARAMS["station_height_m"],
                    "bandwidth_hz": 12000.0 if band == "2m" else 25000.0,
                    "pair_note": "HH-to-station and station-to-HH budgets are identical; this pair is run once",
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
        axes[1].step(t, [r.get("mode_rate_bps", 0) for r in adapt_rows], where="post")
        axes[1].set_ylabel("Mode data rate (bit/s)")
        axes[2].plot(t, [r["goodput_bps"] for r in adapt_rows])
        axes[2].set_ylabel("Goodput (bit/s)")
        axes[2].set_xlabel("Step")
        fig.tight_layout()
        fig.savefig(os.path.join(PLOTS, "adapt_snr_mode_goodput.png"))
        plt.close(fig)


def mode_name_of(mode, modes):
    for name in modes:
        if mode_enum(name) == mode:
            return name
    return modes[0]


def mode_rate_bps(mode, rc):
    return int(rc.get_data_rate_for_mode(mode))


def pack_control_payload(cmd, data, payload_len=64):
    """Put a negotiation command and CRC-bearing payload in a 64-byte FX.25 frame.

    The CRC is the last two bytes of the negotiation payload. Padding must come
    after a length prefix so those CRC bytes stay at the end of the recovered
    control payload.
    """
    body = bytes([int(cmd) & 0xFF]) + bytes(int(x) & 0xFF for x in data)
    if len(body) < 2 or len(body) > payload_len - 1:
        raise ValueError("negotiation payload does not fit in the FX.25 frame")
    payload = bytes([len(body)]) + body
    if len(payload) < payload_len:
        payload = payload + bytes(payload_len - len(payload))
    return payload


def unpack_control_payload(payload):
    """Recover the negotiation command and CRC-bearing payload from a 64-byte frame."""
    if not payload:
        return None
    length = int(payload[0])
    if length < 2 or 1 + length > len(payload):
        return None
    body = payload[1 : 1 + length]
    return body[0], list(body[1:])


def send_control_over_radio(cmd, data, mode, sample_rate, snr_db, rng, drop, corrupt, peer):
    """Send one negotiation frame over the simulated FX.25 IQ link."""
    if drop:
        peer.note_missed_control_frame()
        return False
    payload = pack_control_payload(cmd, data)
    bits = encode_payloads("fx25", [payload])
    if corrupt and bits:
        bits[min(80, len(bits) - 1)] ^= 1
    stream = [i & 1 for i in range(400)] + bits + [0, 1] * 80
    iq = modulate_bits(stream, mode, sample_rate)
    iq = awgn(iq, snr_db, rng)
    raw, _snr, _rx = demod_decode(iq, mode, "fx25", sample_rate)
    recovered = b""
    pdu = 16 + 64 + 2
    for i in range(0, max(0, len(raw) - pdu + 1)):
        chunk = extract_payload("fx25", raw[i : i + pdu])
        unpacked = unpack_control_payload(chunk)
        if unpacked is not None:
            recovered = chunk
            break
    unpacked = unpack_control_payload(recovered)
    if unpacked is None:
        peer.note_missed_control_frame()
        return False
    peer.handle_negotiation_frame(unpacked[0], unpacked[1])
    return True


def adaptation_sweep(
    link,
    frames_per_step,
    drop_negotiation=False,
    corrupt_negotiation=False,
    fade="none",
    snr_series=None,
    cn0_series=None,
):
    setup_paths()
    from gnuradio.packet_protocols import adaptive_rate_control, modulation_mode_t, modulation_negotiation
    from gnuradio.packet_protocols.adaptive_modulator import MODE_BAUD

    modes = allowed_modes(link["freq_mhz"])
    mode_enums = [mode_enum(n) for n in modes]
    rc_a = adaptive_rate_control(initial_mode=mode_enums[0], enable_adaptation=True)
    rc_b = adaptive_rate_control(initial_mode=mode_enums[0], enable_adaptation=True)
    neg_a = modulation_negotiation("A", mode_enums, 1000)
    neg_b = modulation_negotiation("B", mode_enums, 1000)
    neg_a.set_auto_negotiation_enabled(True, rc_a)
    neg_b.set_auto_negotiation_enabled(True, rc_b)
    rng = numpy.random.default_rng(PARAMS["seed"] + 99)

    def radio_sender(peer, drop, corrupt, tx_rc):
        def sender(cmd, data):
            mode = tx_rc.get_modulation_mode()
            name = mode_name_of(mode, modes)
            sample_rate = float(MODE_BAUD[name]) * float(PARAMS["samples_per_symbol"])
            snr = adaptation_sweep.current_snr
            send_control_over_radio(
                cmd, data, mode, sample_rate, snr, rng, drop, corrupt, peer
            )

        return sender

    adaptation_sweep.current_snr = 20.0
    neg_a.set_kiss_frame_sender(
        radio_sender(neg_b, drop_negotiation, corrupt_negotiation, rc_a)
    )
    neg_b.set_kiss_frame_sender(
        radio_sender(neg_a, drop_negotiation, corrupt_negotiation, rc_b)
    )

    rows = []
    agree = True
    flap = 0
    cycling = 0
    last_mode = rc_a.get_modulation_mode()
    protocol = "fx25"
    payload_len = 64
    if cn0_series is not None:
        sweep = list(cn0_series)
    elif snr_series is None:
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
    for step, level in enumerate(sweep):
        mode_name = mode_name_of(rc_a.get_modulation_mode(), modes)
        sample_rate = float(MODE_BAUD[mode_name]) * float(PARAMS["samples_per_symbol"])
        if cn0_series is not None:
            snr = sample_snr_db(float(level), sample_rate)
        else:
            snr = float(level)
        adaptation_sweep.current_snr = float(snr)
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
        meas = point.get("measured_snr_db")
        if meas is None:
            meas = float(snr)
        meas = float(meas)
        ber = float(point.get("ber", 1.0))
        quality = min(1.0, max(0.0, (meas - 5.0) / 25.0))
        rc_b.update_quality(meas, ber, quality)
        if drop_negotiation:
            neg_a.note_missed_control_frame()
            neg_b.note_missed_control_frame()
        else:
            neg_b.send_quality_feedback("A", meas, ber, quality)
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
            "ber",
            round(ber, 4),
            flush=True,
        )
        if rc_a.get_modulation_mode() != rc_b.get_modulation_mode():
            agree = False
        if rc_a.get_modulation_mode() != last_mode:
            flap += 1
            last_mode = rc_a.get_modulation_mode()
        rate = mode_rate_bps(rc_a.get_modulation_mode(), rc_a)
        rows.append(
            {
                "t": step,
                "snr_db": float(snr),
                "mode": mode_name_of(rc_a.get_modulation_mode(), modes),
                "mode_rate_bps": rate,
                "goodput_bps": point["goodput_bps"],
                "fer": point["fer"],
                "ber": ber,
                "link": link["name"],
            }
        )
        if step > 0 and abs(float(level) - float(sweep[step - 1])) < 1e-9:
            if rows[-1]["mode_rate_bps"] != rows[-2]["mode_rate_bps"]:
                cycling += 1
    went_up = False
    went_down = False
    if len(rows) >= 4:
        mid = len(rows) // 2
        peak = max(rows[: mid + 1], key=lambda r: r["mode_rate_bps"])
        went_up = peak["mode_rate_bps"] > rows[0]["mode_rate_bps"]
        went_down = rows[-1]["mode_rate_bps"] < peak["mode_rate_bps"]
    return {
        "link": link["name"],
        "rows": rows,
        "ends_agree": agree,
        "mode_changes": flap,
        "steady_snr_cycling": cycling,
        "step_up_then_down": went_up and went_down,
        "drop_negotiation": drop_negotiation,
        "corrupt_negotiation": corrupt_negotiation,
        "fade": fade,
    }


def relay_payloads(protocol, payloads, hops):
    """Decode and re-encode every payload at each intermediate station."""
    current = list(payloads)
    for hop in hops:
        budget = hop_budget(hop)
        mode_name = allowed_modes(hop["freq_mhz"])[0]
        from gnuradio.packet_protocols.adaptive_modulator import MODE_BAUD

        sample_rate = float(MODE_BAUD[mode_name]) * float(PARAMS["samples_per_symbol"])
        snr = sample_snr_db(budget["cn0_dbhz"], sample_rate)
        bits = encode_payloads(protocol, current)
        stream = [i & 1 for i in range(400)] + bits + [0, 1] * 80
        iq = modulate_bits(stream, mode_enum(mode_name), sample_rate)
        rng = numpy.random.default_rng(PARAMS["seed"] + 7)
        iq = awgn(iq, snr, rng)
        raw, _snr, _rx = demod_decode(iq, mode_enum(mode_name), protocol, sample_rate)
        recovered = []
        payload_len = len(current[0])
        if protocol == "il2p":
            for i in range(len(current)):
                recovered.append(raw[i * payload_len : (i + 1) * payload_len])
        else:
            pdu = 16 + payload_len + 2
            for i in range(0, len(raw) - pdu + 1, pdu):
                recovered.append(extract_payload(protocol, raw[i : i + pdu]))
        current = recovered
        if len(current) != len(payloads):
            return current
    return current


def reverse_hop(hop):
    """Swap transmitter and receiver on a hop."""
    rev = dict(hop)
    rev["g_tx"], rev["g_rx"] = hop["g_rx"], hop["g_tx"]
    if "h_tx_m" in hop:
        rev["h_tx_m"], rev["h_rx_m"] = hop["h_rx_m"], hop["h_tx_m"]
    rev["name"] = hop["name"] + "-rev"
    return rev


def run_end_to_end(frames):
    setup_paths()
    links = {link["name"]: link for link in build_links()}
    hh_to_a = dict(links["HHSTA-2m-4km"])
    a_to_b = dict(links["BB-2m"])
    b_to_hh = dict(hh_to_a)
    b_to_hh["h_tx_m"] = PARAMS["station_height_m"]
    b_to_hh["h_rx_m"] = PARAMS["handheld_height_m"]
    b_to_hh["g_tx"] = 0.0
    b_to_hh["g_rx"] = PARAMS["handheld_gain_dbi"]
    b_to_hh["name"] = "STA-HH-2m-4km"
    forward = [hh_to_a, a_to_b, b_to_hh]
    reverse = [reverse_hop(b_to_hh), reverse_hop(a_to_b), reverse_hop(hh_to_a)]
    payloads = [payload_bytes(64, PARAMS["seed"], i) for i in range(frames)]
    fwd = relay_payloads("fx25", payloads, forward)
    back = relay_payloads("fx25", payloads, reverse)
    fwd_ok = sum(1 for a, b in zip(payloads, fwd) if a == b)
    back_ok = sum(1 for a, b in zip(payloads, back) if a == b)
    return {
        "frames": frames,
        "forward_ok": fwd_ok,
        "reverse_ok": back_ok,
        "forward_fer": 1.0 - fwd_ok / float(frames),
        "reverse_fer": 1.0 - back_ok / float(frames),
        "path": "Handheld 1 -> A -> B -> Handheld 2 and back, FX.25 64-byte, 2 m",
    }


def write_results(report):
    lines = []
    lines.append("# Link-budget simulation results")
    lines.append("")
    lines.append("This file records the IQ simulation required after the protocol and modem fixes.")
    lines.append("Earlier figures recorded before these fixes were invalid and are replaced here.")
    lines.append("Missing matrix points are listed as not run. They are not estimated.")
    lines.append("Handheld-to-station and station-to-handheld budgets are identical, so each pair was run once.")
    lines.append("")
    lines.append("## Assumptions")
    lines.append("")
    lines.append("- Peak transmit power is 3.5 W. Average power is reduced by the mode PAPR backoff.")
    lines.append("- Noise figure is 6 dB. External noise uses the ITU-R P.372 rural man-made formula Fam = 67.2 - 27.7 log10(f_MHz).")
    lines.append("- Handheld antennas are -3 dBi at 1.5 m. Station height is 300 m above smooth earth.")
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
        "- C/N0 is calculated once per link. Each mode uses sample SNR = C/N0 - 10 log10(sample rate)."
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
    weather_by_key = {}
    for row in report.get("weather_budgets", []):
        weather_by_key[(row["link"], row["weather"])] = row
        lines.append(
            "| %s | %s | %.2f | %.2f |"
            % (row["link"], row["weather"], row["snr_db"], row["path_loss_db"])
        )
    lines.append("")
    lines.append("## 3 cm link loss")
    lines.append("")
    hop_by_name = {row["name"]: row["budget"] for row in report.get("budgets", [])}
    lines.append(
        "The hop-budget table records the 3 cm paths with the fog climate assumption."
    )
    for name in ("BB-3cm-AB", "BB-3cm-BA"):
        budget = hop_by_name.get(name)
        fog = weather_by_key.get((name, "fog"))
        rain50 = weather_by_key.get((name, "rain_50"))
        rain5 = weather_by_key.get((name, "rain_5"))
        rain20 = weather_by_key.get((name, "rain_20"))
        rain0 = weather_by_key.get((name, "rain_0"))
        clear = weather_by_key.get((name, "clear"))
        if not (budget and fog and rain50):
            continue
        extra_fog = budget["path_loss_db"] - budget["fspl_db"]
        rain_extra = rain50["path_loss_db"] - fog["path_loss_db"]
        snr_drop = fog["snr_db"] - rain50["snr_db"]
        freq_ghz = 10.2 if name.endswith("AB") else 10.4
        p838 = p838_rain_db(freq_ghz, PARAMS["backbone_km"], 50.0)
        lines.append("")
        lines.append(
            "%s free-space loss is %.2f dB. The recorded fog path loss is %.2f dB, so the extra %.2f dB is P.526 diffraction plus P.676 gaseous absorption plus P.840 fog. Fog SNR is %.2f dB. Clear-air SNR without fog is %.2f dB."
            % (
                name,
                budget["fspl_db"],
                fog["path_loss_db"],
                extra_fog,
                fog["snr_db"],
                clear["snr_db"] if clear else fog["snr_db"],
            )
        )
        if rain5 and rain20:
            lines.append(
                "Rain at 5 mm/h raised path loss to %.2f dB and lowered SNR to %.2f dB. Rain at 20 mm/h raised path loss to %.2f dB and lowered SNR to %.2f dB."
                % (
                    rain5["path_loss_db"],
                    rain5["snr_db"],
                    rain20["path_loss_db"],
                    rain20["snr_db"],
                )
            )
        lines.append(
            "Rain at 50 mm/h raised path loss to %.2f dB. That is %.2f dB above the fog path loss and matches the P.838-3 rain attenuation of %.2f dB on the P.530 effective rain path. SNR fell from %.2f dB to %.2f dB, a drop of %.2f dB."
            % (
                rain50["path_loss_db"],
                rain_extra,
                p838,
                fog["snr_db"],
                rain50["snr_db"],
                snr_drop,
            )
        )
        if rain0:
            lines.append(
                "After rain returned to 0 mm/h, path loss returned to %.2f dB and SNR returned to %.2f dB."
                % (rain0["path_loss_db"], rain0["snr_db"])
            )
        for note in budget.get("notes", []):
            if "P.530 multipath" in note:
                lines.append(note + ".")
    lines.append("")
    lines.append(
        "P.530 multipath fade depth is required margin only and is not subtracted from the recorded median SNR."
    )
    weather_points = report.get("weather_points", [])
    if weather_points:
        rain50_rows = [row for row in weather_points if row.get("weather") == "rain_50"]
        rain50_fail = [row for row in rain50_rows if float(row.get("fer", 0.0)) > 0.0]
        other_fail = [
            row
            for row in weather_points
            if row.get("weather") != "rain_50" and float(row.get("fer", 0.0)) > 0.0
        ]
        lines.append("")
        lines.append(
            "Weather IQ sample SNR is hop C/N0 converted at the mode sample rate, so slower modes show a higher sample SNR than the hop SNR above. Clear air, fog, rain at 5 mm/h, rain at 20 mm/h, and the return to 0 mm/h recorded frame error rate greater than 0 on %d of %d points. Rain at 50 mm/h recorded frame error rate greater than 0 on %d of %d points."
            % (
                len(other_fail),
                len(weather_points) - len(rain50_rows),
                len(rain50_fail),
                len(rain50_rows),
            )
        )
    rain_adapt = [row for row in report.get("adaptation", []) if row.get("rain_event")]
    if rain_adapt:
        lines.append("")
        lines.append(
            "The 3 cm weather adaptation runs used the stepped rain budgets with %d frames per step."
            % report.get("frames", PARAMS["frames"])
        )
        for row in rain_adapt:
            rain_rows = row.get("rows", [])
            rain_step = None
            for item in rain_rows:
                if rain_step is None or item["snr_db"] < rain_step["snr_db"]:
                    rain_step = item
            last = rain_rows[-1] if rain_rows else None
            if rain_step and last:
                lines.append(
                    "%s weather adaptation: both ends agreed=%s. Lowest-SNR step used %s at sample SNR %.2f dB with frame error rate %.3f. After rain cleared the mode was %s."
                    % (
                        row["link"],
                        row["ends_agree"],
                        rain_step["mode"],
                        rain_step["snr_db"],
                        rain_step["fer"],
                        last["mode"],
                    )
                )
    lines.append("")
    lines.append("## 3 cm isolation")
    lines.append("")
    lines.append(report.get("isolation_note", "Isolation was not computed."))
    lines.append("")
    lines.append("## 3 cm weather IQ runs")
    lines.append("")
    lines.append("| Link | Mode | Weather | SNR dB | FER |")
    lines.append("|---|---|---|---:|---:|")
    for row in report.get("weather_points", []):
        lines.append(
            "| %s | %s | %s | %.2f | %.4f |"
            % (row.get("link"), row["mode"], row.get("weather"), row["snr_db"], row["fer"])
        )
    lines.append("")
    lines.append("## End to end")
    lines.append("")
    e2e = report.get("end_to_end")
    if e2e:
        lines.append(e2e.get("path", ""))
        lines.append(
            "Forward ok %s / %s FER %.4f. Reverse ok %s / %s FER %.4f."
            % (
                e2e.get("forward_ok"),
                e2e.get("frames"),
                e2e.get("forward_fer"),
                e2e.get("reverse_ok"),
                e2e.get("frames"),
                e2e.get("reverse_fer"),
            )
        )
    else:
        lines.append("End-to-end dual-hop was not run.")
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
            "- %s: ends agree=%s, step up then down=%s, mode changes=%s, steady SNR cycling=%s, dropped negotiation=%s, corrupted negotiation=%s, fade=%s, rain event=%s"
            % (
                row["link"],
                row["ends_agree"],
                row.get("step_up_then_down", row.get("step_down_and_up")),
                row["mode_changes"],
                row.get("steady_snr_cycling", 0),
                row["drop_negotiation"],
                row.get("corrupt_negotiation", False),
                row.get("fade", "none"),
                bool(row.get("rain_event")),
            )
        )
        verdict = (
            row["ends_agree"]
            and row.get("step_up_then_down", row.get("step_down_and_up", False))
            and row.get("steady_snr_cycling", 0) == 0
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
            ("rain_0", 0.0, saved_fog),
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
                                "cn0_dbhz": budget["cn0_dbhz"],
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

    adapt_frames = 20 if args.quick else PARAMS["frames"]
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
            dropped = adaptation_sweep(link, adapt_frames, drop_negotiation=True)
            report["adaptation"].append(dropped)
            corrupted = adaptation_sweep(
                link, adapt_frames, corrupt_negotiation=True
            )
            report["adaptation"].append(corrupted)
            if link["freq_mhz"] < 1000.0:
                faded = adaptation_sweep(link, adapt_frames, fade="rician3")
                report["adaptation"].append(faded)
            if link["freq_mhz"] >= 10000.0:
                budget = hop_budget(link)
                saved_fog = CLIMATE["fog_liquid_g_m3"]
                weather_cn0 = []
                for weather_name, rain, fog in (
                    ("clear", 0.0, 0.0),
                    ("fog", 0.0, saved_fog),
                    ("rain_5", 5.0, saved_fog),
                    ("rain_20", 20.0, saved_fog),
                    ("rain_50", 50.0, saved_fog),
                    ("rain_0", 0.0, saved_fog),
                ):
                    CLIMATE["fog_liquid_g_m3"] = fog
                    rainy = dict(link)
                    rainy["rain_mm_h"] = rain
                    weather_cn0.append(hop_budget(rainy)["cn0_dbhz"])
                CLIMATE["fog_liquid_g_m3"] = saved_fog
                weather = adaptation_sweep(link, adapt_frames, cn0_series=weather_cn0)
                weather["rain_event"] = True
                weather["clear_snr_db"] = budget["snr_db"]
                report["adaptation"].append(weather)
        except Exception as exc:
            report["not_run"].append("adaptation %s failed: %s" % (link["name"], exc))
            print("adaptation failed", link["name"], exc)
        with open(RAW, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)
        write_results(report)

    weather_points = []
    if not args.quick:
        saved_fog = CLIMATE["fog_liquid_g_m3"]
        for link in links:
            if link["freq_mhz"] < 10000.0:
                continue
            modes = allowed_modes(link["freq_mhz"])
            for weather, rain, fog in (
                ("clear", 0.0, 0.0),
                ("fog", 0.0, saved_fog),
                ("rain_5", 5.0, saved_fog),
                ("rain_20", 20.0, saved_fog),
                ("rain_50", 50.0, saved_fog),
                ("rain_0", 0.0, saved_fog),
            ):
                CLIMATE["fog_liquid_g_m3"] = fog
                rainy = dict(link)
                rainy["rain_mm_h"] = rain
                budget = hop_budget(rainy)
                for mode in modes:
                    job = {
                        "protocol": "fx25",
                        "mode": mode,
                        "payload": 64,
                        "frames": PARAMS["frames"],
                        "snr_db": budget["snr_db"],
                        "cn0_dbhz": budget["cn0_dbhz"],
                        "seed": PARAMS["seed"] + 1000 + len(weather_points),
                        "fade": "none",
                        "link": "%s-%s" % (link["name"], weather),
                    }
                    row = run_frames_point(job)
                    row["weather"] = weather
                    weather_points.append(row)
                    print(
                        "weather-iq",
                        row["link"],
                        mode,
                        "fer",
                        round(row["fer"], 4),
                        flush=True,
                    )
        CLIMATE["fog_liquid_g_m3"] = saved_fog
    report["weather_points"] = weather_points

    try:
        report["end_to_end"] = run_end_to_end(PARAMS["frames"] if not args.quick else 8)
    except Exception as exc:
        report["not_run"].append("end-to-end dual-hop failed: %s" % exc)
        print("end-to-end failed", exc)

    if args.quick:
        report["not_run"].append("quick mode skipped some modes, payload 256, and fading cases")
        report["not_run"].append("quick mode skipped 3 cm weather IQ runs")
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
