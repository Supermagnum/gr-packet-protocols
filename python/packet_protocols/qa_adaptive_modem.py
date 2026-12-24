#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from qa_gr_test_env import ensure_build_packet_protocols_first

ensure_build_packet_protocols_first()

from gnuradio import blocks, gr, gr_unittest
from gnuradio.packet_protocols import adaptive_modulator, modulation_mode_t
from gnuradio.packet_protocols.adaptive_modulator import occupied_bandwidth_hz
from gnuradio.packet_protocols.adaptive_demodulator import adaptive_demodulator
import math
import numpy


def _tone_count(iq, sample_rate):
    """Count distinct M-FSK tones from instantaneous frequency dwell clusters."""
    x = numpy.array(iq, dtype=numpy.complex64)
    if len(x) < 64:
        return 0
    start = min(2000, max(0, len(x) // 5))
    stop = min(len(x) - 1, start + 50000)
    prod = x[start + 1 : stop] * numpy.conj(x[start:stop - 1])
    freq = numpy.angle(prod) * float(sample_rate) / (2.0 * numpy.pi)
    rounded = numpy.round(freq / 400.0) * 400.0
    _vals, counts = numpy.unique(rounded, return_counts=True)
    min_dwell = max(80, int(0.01 * len(rounded)))
    return int(numpy.sum(counts >= min_dwell))


class qa_adaptive_modem(gr_unittest.TestCase):
    def test_8fsk_and_16fsk_are_not_4fsk(self):
        # Cycle through all symbol values so every M-FSK tone is transmitted.
        bits = []
        for i in range(800):
            sym = i & 15
            bits.extend([(sym >> 3) & 1, (sym >> 2) & 1, (sym >> 1) & 1, sym & 1])
        sample_rate = 300000
        counts = {}
        for mode in (
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_8FSK,
            modulation_mode_t.MODE_16FSK,
        ):
            tb = gr.top_block()
            mod = adaptive_modulator(
                initial_mode=mode,
                enable_adaptation=False,
                sample_rate=sample_rate,
            )
            src = blocks.vector_source_b(bits, False)
            sink = blocks.vector_sink_c()
            tb.connect(src, mod, sink)
            tb.run()
            counts[mode] = _tone_count(sink.data(), sample_rate)
        self.assertGreater(
            counts[modulation_mode_t.MODE_8FSK], counts[modulation_mode_t.MODE_4FSK]
        )
        self.assertGreater(
            counts[modulation_mode_t.MODE_16FSK], counts[modulation_mode_t.MODE_8FSK]
        )

    def test_mode_switch_changes_output_length_for_same_bits(self):
        bits = [i & 1 for i in range(1200)]
        lengths = {}
        for mode in (
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_QAM16,
            modulation_mode_t.MODE_BPSK_12500,
        ):
            tb = gr.top_block()
            mod = adaptive_modulator(
                initial_mode=mode, enable_adaptation=False, sample_rate=300000
            )
            src = blocks.vector_source_b(bits, False)
            sink = blocks.vector_sink_c()
            tb.connect(src, mod, sink)
            tb.run()
            lengths[mode] = len(sink.data())
        self.assertNotEqual(
            lengths[modulation_mode_t.MODE_2FSK],
            lengths[modulation_mode_t.MODE_BPSK_12500],
        )

    def test_demodulator_reports_measured_snr(self):
        bits = [i & 1 for i in range(800)]
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=modulation_mode_t.MODE_2FSK,
            enable_adaptation=False,
            sample_rate=300000,
        )
        demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=300000)
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, mod, demod, sink)
        tb.run()
        snr = demod.get_snr_db()
        self.assertGreater(snr, 5.0)
        self.assertGreater(len(sink.data()), 0)

    def test_144900_12khz_rejects_12500_baud_modes(self):
        self.assertGreater(occupied_bandwidth_hz("MODE_BPSK_12500"), 12000.0)
        self.assertLess(occupied_bandwidth_hz("MODE_2FSK"), 12000.0)

    def _fx25_bits(self, payload):
        from gnuradio.packet_protocols import fx25_encoder

        tb = gr.top_block()
        enc = fx25_encoder(fec_type=2, interleaver_depth=1, payload_length=len(payload))
        src = blocks.vector_source_b(list(payload), False)
        sink = blocks.vector_sink_b()
        tb.connect(src, enc, sink)
        tb.run()
        return [int(x) & 1 for x in sink.data()]

    def test_qam16_recovers_fx25_flag_stream(self):
        bits = [i & 1 for i in range(2000)]
        for i in range(4):
            bits.extend(self._fx25_bits(bytes([i + 1, 2, 3, 4, 5, 6, 7, 8] * 8)))
            bits.extend([0, 1] * 8)
        bits.extend([0, 1] * 200)
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=modulation_mode_t.MODE_QAM16,
            enable_adaptation=False,
            sample_rate=48000,
        )
        demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=48000)
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, mod, demod, sink)
        tb.run()
        rec = [int(x) & 1 for x in sink.data()]
        from gnuradio.packet_protocols import fx25_decoder

        tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(rec, False)
        decoded = blocks.vector_sink_b()
        tb.connect(src, dec, decoded)
        tb.run()
        raw = bytes(int(x) & 0xFF for x in decoded.data())
        found = 0
        for i in range(4):
            payload = bytes([i + 1, 2, 3, 4, 5, 6, 7, 8] * 8)
            if raw.find(payload) >= 0:
                found += 1
        self.assertGreaterEqual(found, 3)

    def test_qam256_random_bits_roundtrip(self):
        bits = [i & 1 for i in range(2000)]
        bits.extend([((i * 17) >> 3) & 1 for i in range(4000)])
        bits.extend([0, 1] * 200)
        payload_bits = bits[2000:6000]
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=modulation_mode_t.MODE_QAM256,
            enable_adaptation=False,
            sample_rate=150000,
        )
        demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=150000)
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, mod, demod, sink)
        tb.run()
        rec = [int(x) & 1 for x in sink.data()]
        best = 0
        n_best = 1
        for delay in range(0, 240):
            start = 2000 + delay
            n = min(len(payload_bits), max(0, len(rec) - start))
            if n <= 0:
                continue
            match = sum(rec[start + j] == payload_bits[j] for j in range(n))
            if match > best:
                best = match
                n_best = n
        self.assertGreater(best / float(n_best), 0.98)

    def test_qam256_recovers_long_fx25_stream(self):
        bits = [i & 1 for i in range(2000)]
        payloads = []
        for i in range(16):
            payload = bytes([i + 1, 9, 8, 7, 6, 5, 4, 3] * 8)
            payloads.append(payload)
            bits.extend(self._fx25_bits(payload))
            bits.extend([0, 1] * 8)
        bits.extend([0, 1] * 400)
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=modulation_mode_t.MODE_QAM256,
            enable_adaptation=False,
            sample_rate=150000,
        )
        demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=150000)
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, mod, demod, sink)
        tb.run()
        rec = [int(x) & 1 for x in sink.data()]
        from gnuradio.packet_protocols import fx25_decoder

        tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(rec, False)
        decoded = blocks.vector_sink_b()
        tb.connect(src, dec, decoded)
        tb.run()
        raw = bytes(int(x) & 0xFF for x in decoded.data())
        found = sum(1 for payload in payloads if raw.find(payload) >= 0)
        self.assertGreaterEqual(found, 15)

    def _snr_after_awgn(self, mode, snr_db):
        bits = [((i * 13) >> 2) & 1 for i in range(4000)]
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=mode, enable_adaptation=False, sample_rate=150000
        )
        src = blocks.vector_source_b(bits, False)
        iq_sink = blocks.vector_sink_c()
        tb.connect(src, mod, iq_sink)
        tb.run()
        iq = numpy.array(iq_sink.data(), dtype=numpy.complex64)
        power = float(numpy.mean(numpy.abs(iq) ** 2)) or 1.0
        noise_power = power / (10.0 ** (snr_db / 10.0))
        rng = numpy.random.default_rng(7)
        noise = numpy.sqrt(noise_power / 2.0) * (
            rng.normal(size=len(iq)) + 1j * rng.normal(size=len(iq))
        )
        noisy = (iq + noise).astype(numpy.complex64)
        demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=150000)
        tb = gr.top_block()
        src = blocks.vector_source_c(noisy, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, demod, sink)
        tb.run()
        return demod.get_snr_db()

    def test_psk_and_qam_recover_faded_fx25_frames(self):
        from gnuradio.packet_protocols import fx25_decoder

        rng = numpy.random.default_rng(11)
        payloads = [bytes([i + 3, 4, 5, 6, 7, 8, 9, 10] * 8) for i in range(4)]
        for mode in (
            modulation_mode_t.MODE_QPSK,
            modulation_mode_t.MODE_8PSK,
            modulation_mode_t.MODE_QAM16,
        ):
            bits = [i & 1 for i in range(2000)]
            for payload in payloads:
                bits.extend(self._fx25_bits(payload))
                bits.extend([0, 1] * 8)
            bits.extend([0, 1] * 400)
            tb = gr.top_block()
            mod = adaptive_modulator(
                initial_mode=mode, enable_adaptation=False, sample_rate=150000
            )
            src = blocks.vector_source_b(bits, False)
            iq_sink = blocks.vector_sink_c()
            tb.connect(src, mod, iq_sink)
            tb.run()
            iq = numpy.array(iq_sink.data(), dtype=numpy.complex64)
            n = len(iq)
            # Slow Rician fade with a random start phase. This is a modem test,
            # not a link-budget result.
            t = numpy.arange(n) / 150000.0
            los = numpy.exp(1j * (0.7 + 2.0 * numpy.pi * 0.3 * t))
            scatter = (rng.normal(size=n) + 1j * rng.normal(size=n)) / math.sqrt(2.0)
            fade = (0.95 * los + 0.20 * scatter).astype(numpy.complex64)
            faded = iq * fade
            demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=150000)
            tb = gr.top_block()
            src = blocks.vector_source_c(faded, False)
            sink = blocks.vector_sink_b()
            tb.connect(src, demod, sink)
            tb.run()
            rec = [int(x) & 1 for x in sink.data()]
            tb = gr.top_block()
            dec = fx25_decoder()
            src = blocks.vector_source_b(rec, False)
            decoded = blocks.vector_sink_b()
            tb.connect(src, dec, decoded)
            tb.run()
            raw = bytes(int(x) & 0xFF for x in decoded.data())
            found = sum(1 for payload in payloads if raw.find(payload) >= 0)
            self.assertGreaterEqual(found, 3)

    def test_qpsk_recovers_after_carrier_phase_rotation(self):
        bits = [((i * 11) >> 2) & 1 for i in range(3000)]
        bits.extend([0, 1] * 200)
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=modulation_mode_t.MODE_QPSK,
            enable_adaptation=False,
            sample_rate=150000,
        )
        src = blocks.vector_source_b(bits, False)
        iq_sink = blocks.vector_sink_c()
        tb.connect(src, mod, iq_sink)
        tb.run()
        rotated = numpy.array(iq_sink.data(), dtype=numpy.complex64) * numpy.exp(
            1j * 1.0
        )
        demod = adaptive_demodulator(mod.get_rate_control(), sample_rate=150000)
        tb = gr.top_block()
        src = blocks.vector_source_c(rotated, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, demod, sink)
        tb.run()
        rec = [int(x) & 1 for x in sink.data()]
        best = 0
        payload = bits[200:2800]
        for delay in range(0, 400):
            start = 200 + delay
            n = min(len(payload), max(0, len(rec) - start))
            if n <= 0:
                continue
            match = sum(rec[start + j] == payload[j] for j in range(n))
            if match > best:
                best = match
                n_best = n
        self.assertGreater(best / float(n_best), 0.95)

    def test_2fsk_fx25_recovers_at_8db_sample_snr_16sps(self):
        from gnuradio.packet_protocols import fx25_decoder

        payload_len = 64
        frames = 20
        sample_rate = 1200.0 * 16.0
        rng = numpy.random.default_rng(3)
        payloads = [bytes(int(x) for x in rng.integers(0, 256, size=payload_len)) for _ in range(frames)]
        bits = [i & 1 for i in range(2000)]
        for payload in payloads:
            bits.extend(self._fx25_bits(payload))
            bits.extend([0, 1] * 8)
        bits.extend([0, 1] * 400)
        tb = gr.top_block()
        mod = adaptive_modulator(
            initial_mode=modulation_mode_t.MODE_2FSK,
            enable_adaptation=False,
            sample_rate=sample_rate,
            fixed_mode=True,
        )
        src = blocks.vector_source_b(bits, False)
        iq_sink = blocks.vector_sink_c()
        tb.connect(src, mod, iq_sink)
        tb.run()
        iq = numpy.array(iq_sink.data(), dtype=numpy.complex64)
        power = float(numpy.mean(numpy.abs(iq) ** 2)) or 1.0
        noise_power = power / (10.0 ** (8.0 / 10.0))
        noise = numpy.sqrt(noise_power / 2.0) * (
            rng.normal(size=len(iq)) + 1j * rng.normal(size=len(iq))
        )
        noisy = (iq + noise).astype(numpy.complex64)
        demod = adaptive_demodulator(
            mod.get_rate_control(), sample_rate=sample_rate, fixed_mode=True
        )
        tb = gr.top_block()
        src = blocks.vector_source_c(noisy, False)
        sink = blocks.vector_sink_b()
        tb.connect(src, demod, sink)
        tb.run()
        rec = [int(x) & 1 for x in sink.data()]
        tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(rec, False)
        decoded = blocks.vector_sink_b()
        tb.connect(src, dec, decoded)
        tb.run()
        raw = bytes(int(x) & 0xFF for x in decoded.data())
        found = sum(1 for payload in payloads if raw.find(payload) >= 0)
        self.assertGreaterEqual(found, 16)

    def test_measured_snr_tracks_channel_for_fsk_and_qam(self):
        fsk_low = self._snr_after_awgn(modulation_mode_t.MODE_2FSK, 12.0)
        fsk_high = self._snr_after_awgn(modulation_mode_t.MODE_2FSK, 28.0)
        qam_low = self._snr_after_awgn(modulation_mode_t.MODE_QAM16, 12.0)
        qam_high = self._snr_after_awgn(modulation_mode_t.MODE_QAM16, 28.0)
        self.assertGreater(fsk_high, fsk_low + 8.0)
        self.assertGreater(qam_high, qam_low + 8.0)
        self.assertGreater(fsk_high, 18.0)
        self.assertGreater(qam_high, 18.0)
        self.assertLess(abs(fsk_low - 12.0), 6.0)
        self.assertLess(abs(qam_low - 12.0), 6.0)


if __name__ == "__main__":
    gr_unittest.run(qa_adaptive_modem)
