#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
"""Adaptive demodulator matching adaptive_modulator.

IQ in, unpacked bits out. SNR is measured from the received IQ stream.
"""

import math

from gnuradio import analog
from gnuradio import blocks
from gnuradio import digital
from gnuradio import filter
from gnuradio import gr
import numpy

from gnuradio.packet_protocols.adaptive_modulator import (
    LINEAR_INTERNAL_SPS,
    MODE_BAUD,
    PILOT_BITS,
    PILOT_DATA_BITS,
    RESAMPLER_FRACTIONAL_BW,
    TRAINING_BITS,
    _import_packet_protocols,
    _ratio,
    integer_samples_per_symbol,
    mfsk_internal_sps,
)


def _mode_is_qam(mode):
    name = str(mode)
    return "QAM" in name


class iq_snr_estimator(gr.sync_block):
    """Pass IQ through and estimate SNR from the received samples.

    Constant-envelope FSK and PSK use envelope variance. Complex noise makes
    that variance half the noise power, so the estimate doubles it. QAM uses
    the quieter first differences inside a symbol. Differences across every
    sample include QAM symbol edges and under-report SNR once the payload is
    not a constant symbol.
    """

    def __init__(self, rate_control=None):
        gr.sync_block.__init__(
            self,
            name="iq_snr_estimator",
            in_sig=[numpy.complex64],
            out_sig=[numpy.complex64],
        )
        self._rate_control = rate_control
        self._snr_db = 0.0
        self._noise = 1e-12
        self._power = 0.0
        self._sum_power = 0.0
        self._sum_noise = 0.0
        self._count = 0

    def work(self, input_items, output_items):
        x = input_items[0]
        output_items[0][:] = x
        if len(x) >= 8:
            x64 = numpy.asarray(x, dtype=numpy.complex128)
            power = float(numpy.mean(numpy.abs(x64) ** 2))
            mode = None
            if self._rate_control is not None:
                mode = self._rate_control.get_modulation_mode()
            if mode is not None and _mode_is_qam(mode):
                diff = numpy.abs(x64[1:] - x64[:-1])
                cut = float(numpy.percentile(diff, 85))
                quiet = diff[diff <= cut]
                if len(quiet) == 0:
                    quiet = diff
                noise = 0.5 * float(numpy.mean(quiet ** 2))
            else:
                noise = 2.0 * float(numpy.var(numpy.abs(x64)))
            noise = max(noise, 1e-12)
            # Accumulate over the received stream. Per-chunk smoothing stayed
            # low on short high-baud captures and under-reported QAM SNR.
            self._sum_power += power * len(x)
            self._sum_noise += noise * len(x)
            self._count += len(x)
            power = self._sum_power / float(self._count)
            noise = max(self._sum_noise / float(self._count), 1e-12)
            signal = max(power - noise, 1e-12)
            self._snr_db = 10.0 * math.log10(signal / noise)
            self._power = power
            self._noise = noise
        return len(x)

    def get_snr_db(self):
        return float(self._snr_db)


class mfsk_demod(gr.hier_block2):
    def __init__(self, arity, sample_rate, samples_per_symbol):
        gr.hier_block2.__init__(
            self,
            "mfsk_demod",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        bits = int(round(math.log2(arity)))
        baud = float(sample_rate) / float(samples_per_symbol)
        sensitivity = 2.0 * math.pi / float(sample_rate)
        self.quad = analog.quadrature_demod_cf(1.0 / sensitivity)
        sps = max(1, int(round(samples_per_symbol)))
        self.avg = blocks.moving_average_ff(sps, 1.0 / float(sps))
        self.keep = blocks.keep_one_in_n(gr.sizeof_float, sps)
        tones = [(k - (arity - 1) / 2.0) * baud for k in range(arity)]
        self.slicer = mfsk_slicer(tones, bits)
        self.connect(self, self.quad, self.avg, self.keep, self.slicer, self)


class mfsk_slicer(gr.interp_block):
    def __init__(self, tones, bits_per_symbol):
        gr.interp_block.__init__(
            self,
            name="mfsk_slicer",
            in_sig=[numpy.float32],
            out_sig=[numpy.uint8],
            interp=bits_per_symbol,
        )
        self.tones = list(tones)
        self.bits = bits_per_symbol

    def work(self, input_items, output_items):
        n_in = min(len(input_items[0]), len(output_items[0]) // self.bits)
        for i in range(n_in):
            v = float(input_items[0][i])
            best = 0
            best_d = abs(v - self.tones[0])
            for k, tone in enumerate(self.tones):
                d = abs(v - tone)
                if d < best_d:
                    best = k
                    best_d = d
            for b in range(self.bits):
                shift = self.bits - 1 - b
                output_items[0][i * self.bits + b] = (best >> shift) & 1
        return n_in * self.bits


def symbols_to_bits(bits_per_symbol):
    return blocks.repack_bits_bb(bits_per_symbol, 1, "", False, gr.GR_MSB_FIRST)


def training_symbols(points, bits_per_symbol, bits=None):
    """Map TRAINING_BITS to constellation symbols, MSB first."""
    bits = TRAINING_BITS if bits is None else bits
    points = numpy.array(points, dtype=numpy.complex64)
    usable = (len(bits) // bits_per_symbol) * bits_per_symbol
    symbols = []
    for i in range(0, usable, bits_per_symbol):
        index = 0
        for bit in bits[i : i + bits_per_symbol]:
            index = (index << 1) | (int(bit) & 1)
        symbols.append(points[index])
    return numpy.array(symbols, dtype=numpy.complex64)


class symbol_channel_corrector(gr.basic_block):
    """Recover complex gain from the training symbols, then track it.

    The modulator prefixes TRAINING_BITS. Correlation against those symbols
    fixes the arbitrary start phase of a fading channel. Decision-directed
    updates follow the later gain. Training symbols are not forwarded.
    """

    def __init__(self, points, bits_per_symbol, gain=0.08, search=192):
        gr.basic_block.__init__(
            self,
            name="symbol_channel_corrector",
            in_sig=[numpy.complex64],
            out_sig=[numpy.complex64],
        )
        self.points = numpy.array(points, dtype=numpy.complex64)
        self.bits_per_symbol = int(bits_per_symbol)
        self.train = training_symbols(points, bits_per_symbol)
        self.pilot = training_symbols(points, bits_per_symbol, PILOT_BITS)
        self.data_symbols = PILOT_DATA_BITS // self.bits_per_symbol
        self.pilot_symbols = len(self.pilot)
        self.gain = float(gain)
        self.search = int(search)
        self._buf = []
        self._pending = []
        self._h = numpy.complex64(1.0 + 0.0j)
        self._amp = 1.0
        self._ready = False
        self._payload_index = 0

    def forecast(self, noutput_items, ninputs):
        if not self._ready:
            return [max(1, self.search + len(self.train))] * ninputs
        return [max(1, noutput_items)] * ninputs

    def _acquire(self):
        buf = numpy.array(self._buf, dtype=numpy.complex64)
        train = self.train
        n = len(train)
        # Search a strong training window. The start of a burst can sit in a fade.
        win = min(48, n)
        best = None
        max_off = min(self.search, max(0, len(buf) - n))
        for off in range(max_off + 1):
            for start in range(0, n - win + 1, 16):
                rx = buf[off + start : off + start + win]
                ref = train[start : start + win]
                if float(numpy.median(numpy.abs(rx))) < 0.15:
                    continue
                denom = numpy.vdot(ref, ref)
                h = numpy.vdot(ref, rx) / denom
                err = float(numpy.mean(numpy.abs(rx - h * ref) ** 2))
                if best is None or err < best[0] - 1e-6:
                    best = (err, off, start, numpy.complex64(h))
        if best is None:
            best = (0.0, 0, 0, numpy.complex64(1.0 + 0.0j))
        _err, off, start, h = best
        if abs(h) < 1e-6:
            h = numpy.complex64(1.0 + 0.0j)
        self._h = h
        self._amp = max(abs(h), 1e-3)
        for k in range(start, n):
            self._follow(buf[off + k], train[k])
        self._pending = []
        for sample in buf[off + n :]:
            corrected = self._consume_payload_symbol(sample)
            if corrected is not None:
                self._pending.append(corrected)
        self._buf = []
        self._ready = True

    def _follow(self, sample, symbol):
        if abs(symbol) <= 1e-6:
            return
        if abs(sample) < 0.20 * self._amp:
            return
        measured = sample / symbol
        self._h = numpy.complex64((1.0 - self.gain) * self._h + self.gain * measured)
        self._amp = (1.0 - self.gain) * self._amp + self.gain * abs(sample) / abs(symbol)

    def _consume_payload_symbol(self, sample):
        cycle = self.data_symbols + self.pilot_symbols
        pos = self._payload_index % cycle
        self._payload_index += 1
        if pos >= self.data_symbols:
            self._follow(sample, self.pilot[pos - self.data_symbols])
            return None
        return self._equalize(sample)

    def _equalize(self, sample):
        h = self._h
        if abs(h) < 1e-6:
            h = numpy.complex64(1.0 + 0.0j)
        equalized = sample / h
        nearest = self.points[int(numpy.argmin(numpy.abs(self.points - equalized)))]
        if abs(sample) >= 0.20 * self._amp and abs(nearest) > 1e-6:
            measured = sample / nearest
            self._h = numpy.complex64((1.0 - self.gain) * self._h + self.gain * measured)
            self._amp = (1.0 - self.gain) * self._amp + self.gain * abs(sample)
        return numpy.complex64(equalized)

    def general_work(self, input_items, output_items):
        incoming = input_items[0]
        out = output_items[0]
        consumed = 0
        if not self._ready:
            need = self.search + len(self.train)
            take = min(max(need - len(self._buf), 0), len(incoming))
            if take:
                self._buf.extend(numpy.complex64(v) for v in incoming[:take])
                consumed = take
            if len(self._buf) < need:
                self.consume(0, consumed)
                return 0
            self._acquire()

        produced = 0
        while self._pending and produced < len(out):
            out[produced] = self._pending.pop(0)
            produced += 1
        while consumed < len(incoming) and produced < len(out):
            corrected = self._consume_payload_symbol(incoming[consumed])
            consumed += 1
            if corrected is None:
                continue
            out[produced] = corrected
            produced += 1
        self.consume(0, consumed)
        return produced


class training_bit_strip(gr.basic_block):
    """Drop the recovered TRAINING_BITS prefix from an FSK bit stream."""

    def __init__(self, bits=None, search=512):
        gr.basic_block.__init__(
            self,
            name="training_bit_strip",
            in_sig=[numpy.uint8],
            out_sig=[numpy.uint8],
        )
        self._bits = numpy.array(TRAINING_BITS if bits is None else bits, dtype=numpy.uint8)
        self._search = int(search)
        self._buf = []
        self._pending = []
        self._ready = False

    def forecast(self, noutput_items, ninputs):
        if not self._ready:
            return [max(1, self._search + len(self._bits))] * ninputs
        return [max(1, noutput_items)] * ninputs

    def _acquire(self):
        buf = numpy.array(self._buf, dtype=numpy.uint8)
        pattern = self._bits
        n = len(pattern)
        best_off = 0
        best_score = -1
        max_off = min(self._search, max(0, len(buf) - n))
        for off in range(max_off + 1):
            score = int(numpy.sum(buf[off : off + n] == pattern))
            if score > best_score:
                best_score = score
                best_off = off
        self._pending = [int(v) for v in buf[best_off + n :]]
        self._buf = []
        self._ready = True

    def general_work(self, input_items, output_items):
        incoming = input_items[0]
        out = output_items[0]
        consumed = 0
        if not self._ready:
            need = self._search + len(self._bits)
            take = min(max(need - len(self._buf), 0), len(incoming))
            if take:
                self._buf.extend(int(v) & 1 for v in incoming[:take])
                consumed = take
            if len(self._buf) < need:
                self.consume(0, consumed)
                return 0
            self._acquire()

        produced = 0
        while self._pending and produced < len(out):
            out[produced] = self._pending.pop(0)
            produced += 1
        while consumed < len(incoming) and produced < len(out):
            out[produced] = int(incoming[consumed]) & 1
            consumed += 1
            produced += 1
        self.consume(0, consumed)
        return produced


class gfsk_channel_demod(gr.hier_block2):
    """2FSK receiver with a channel filter before the FM discriminator.

    Stock gfsk_demod has no channel filter. At 16 samples/symbol the IQ sample
    bandwidth is far wider than the 2FSK signal, so wideband noise reaches the
    discriminator and FX.25 frames are lost even when Eb/N0 is high. The filter
    keeps the GFSK spectrum and rejects the extra noise.
    """

    def __init__(self, samples_per_symbol, sample_rate, sensitivity=1.0, baud=1200.0):
        gr.hier_block2.__init__(
            self,
            "gfsk_channel_demod",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        sps = max(2, int(round(samples_per_symbol)))
        deviation_hz = abs(float(sensitivity)) * float(sample_rate) / (2.0 * math.pi)
        cutoff_hz = min(0.45 * float(sample_rate), deviation_hz + 2.0 * float(baud))
        cutoff_hz = max(cutoff_hz, 1.5 * float(baud))
        trans_hz = max(200.0, 0.25 * cutoff_hz)
        if cutoff_hz + trans_hz >= 0.5 * float(sample_rate):
            trans_hz = max(100.0, 0.5 * float(sample_rate) - cutoff_hz - 1.0)
        taps = filter.firdes.low_pass(1.0, float(sample_rate), cutoff_hz, trans_hz)
        self.chan = filter.fir_filter_ccf(1, taps)
        self.demod = digital.gfsk_demod(samples_per_symbol=sps, sensitivity=sensitivity)
        self.connect(self, self.chan, self.demod, self)


class fsk_bit_demod(gr.hier_block2):
    """FSK demodulator that removes the modulator training prefix."""

    def __init__(self, inner):
        gr.hier_block2.__init__(
            self,
            "fsk_bit_demod",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        self.inner = inner
        self.strip = training_bit_strip()
        self.connect(self, self.inner, self.strip, self)


class packed_psk_demod(gr.hier_block2):
    def __init__(self, constellation_points, samples_per_symbol):
        gr.hier_block2.__init__(
            self,
            "packed_psk_demod",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        bits = int(round(math.log2(constellation_points)))
        self.const = digital.psk.psk_constellation(
            constellation_points, mod_code=digital.utils.mod_codes.GRAY_CODE, differential=False
        )
        sps = max(2, int(round(samples_per_symbol)))
        # symbol_sync stays locked on long AX.25/FX.25 streams. The older
        # Mueller-Muller clock_recovery_mm_cc lost lock after a few QAM frames.
        # Gardner timing does not need a phase-aligned slicer. Mueller-Muller
        # lost lock when the carrier started away from zero phase.
        self.clock = digital.symbol_sync_cc(
            digital.TED_GARDNER,
            float(sps),
            0.045,
            1.0,
            1.0,
            1.5,
            1,
            self.const.base(),
            digital.IR_MMSE_8TAP,
            128,
            [],
        )
        self.carrier = symbol_channel_corrector(self.const.points(), bits)
        self.slicer = digital.constellation_decoder_cb(self.const.base())
        self.unpack = symbols_to_bits(bits)
        self.connect(self, self.clock, self.carrier, self.slicer, self.unpack, self)


class packed_qam_demod(gr.hier_block2):
    def __init__(self, constellation_points, samples_per_symbol):
        gr.hier_block2.__init__(
            self,
            "packed_qam_demod",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        bits = int(round(math.log2(constellation_points)))
        self.const = digital.qam.qam_constellation(
            constellation_points=constellation_points,
            differential=False,
            mod_code="gray",
        )
        sps = max(2, int(round(samples_per_symbol)))
        self.clock = digital.symbol_sync_cc(
            digital.TED_GARDNER,
            float(sps),
            0.045,
            1.0,
            1.0,
            1.5,
            1,
            self.const.base(),
            digital.IR_MMSE_8TAP,
            128,
            [],
        )
        self.carrier = symbol_channel_corrector(self.const.points(), bits, gain=0.04)
        self.slicer = digital.constellation_decoder_cb(self.const.base())
        self.unpack = symbols_to_bits(bits)
        self.connect(self, self.clock, self.carrier, self.slicer, self.unpack, self)


class bit_switch(gr.basic_block):
    def __init__(self, rate_control, mode_to_index, num_inputs):
        gr.basic_block.__init__(
            self,
            name="bit_switch",
            in_sig=[numpy.uint8] * num_inputs,
            out_sig=[numpy.uint8],
        )
        self.rate_control = rate_control
        self.mode_to_index = mode_to_index

    def _selected(self):
        mode = self.rate_control.get_modulation_mode()
        return self.mode_to_index.get(mode, 0)

    def forecast(self, noutput_items, ninputs):
        selected = self._selected()
        required = [0] * ninputs
        if 0 <= selected < ninputs:
            required[selected] = noutput_items
        return required

    def general_work(self, input_items, output_items):
        selected = self._selected()
        n = min(len(input_items[selected]), len(output_items[0]))
        if n > 0:
            output_items[0][:n] = input_items[selected][:n]
        self.consume(selected, n)
        for i in range(len(input_items)):
            if i != selected:
                self.consume(i, len(input_items[i]))
        return n


class resample_from_common(gr.hier_block2):
    def __init__(self, inner, baud, sample_rate, internal_sps=4):
        gr.hier_block2.__init__(
            self,
            "resample_from_common",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        internal = float(baud) * float(internal_sps)
        interp, decim = _ratio(internal, float(sample_rate))
        self.rr = filter.rational_resampler_ccc(interp, decim, [], RESAMPLER_FRACTIONAL_BW)
        self.inner = inner
        self.connect(self, self.rr, self.inner, self)


class adaptive_demodulator(gr.hier_block2):
    def __init__(
        self,
        rate_control,
        sample_rate=300000,
        enable_tier4=False,
        fixed_mode=False,
    ):
        packet_protocols = _import_packet_protocols()
        gr.hier_block2.__init__(
            self,
            "adaptive_demodulator",
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
            gr.io_signature(1, 1, gr.sizeof_char),
        )
        self.d_rate_control = rate_control
        self.d_sample_rate = float(sample_rate)
        self.d_fixed_mode = bool(fixed_mode)
        # The receiver reports quality. Mode changes happen only after negotiation.
        if hasattr(rate_control, "set_local_switching_enabled"):
            rate_control.set_local_switching_enabled(False)
        self.d_snr = iq_snr_estimator(rate_control)
        self.d_demod_blocks = {}
        self.d_mode_to_index = {}
        self.d_index = 0
        pp = packet_protocols.modulation_mode_t

        def add(mode, block):
            # Running every demodulator on every sample makes a 1000-frame
            # capture take many minutes. A fixed-mode receiver only needs the
            # mode already selected by the rate controller.
            if self.d_fixed_mode and mode != self.d_rate_control.get_modulation_mode():
                return
            self.d_demod_blocks[mode] = block
            self.d_mode_to_index[mode] = self.d_index
            self.d_index += 1

        sr = self.d_sample_rate
        gfsk_sps = integer_samples_per_symbol(sr, MODE_BAUD["MODE_2FSK"])
        if gfsk_sps is None:
            add(
                pp.MODE_2FSK,
                fsk_bit_demod(
                    resample_from_common(
                        gfsk_channel_demod(4, 4800.0, 1.0, MODE_BAUD["MODE_2FSK"]),
                        1200,
                        sr,
                    )
                ),
            )
        else:
            add(
                pp.MODE_2FSK,
                fsk_bit_demod(
                    gfsk_channel_demod(
                        gfsk_sps, sr, 1.0, MODE_BAUD["MODE_2FSK"]
                    )
                ),
            )
        for arity, mode in ((4, pp.MODE_4FSK), (8, pp.MODE_8FSK), (16, pp.MODE_16FSK)):
            baud = MODE_BAUD["MODE_%dFSK" % arity]
            direct = integer_samples_per_symbol(sr, baud)
            sps = direct if direct is not None else mfsk_internal_sps(arity)
            inner = mfsk_demod(arity, baud * sps, sps)
            if direct is None:
                inner = resample_from_common(inner, baud, sr, sps)
            add(mode, fsk_bit_demod(inner))
        lin = LINEAR_INTERNAL_SPS

        def add_linear(mode, factory, baud):
            direct = integer_samples_per_symbol(sr, baud)
            sps = direct if direct is not None else lin
            inner = factory(sps)
            if direct is None:
                inner = resample_from_common(inner, baud, sr, sps)
            add(mode, inner)

        add_linear(pp.MODE_BPSK, lambda sps: packed_psk_demod(2, sps), 1200)
        add_linear(pp.MODE_QPSK, lambda sps: packed_psk_demod(4, sps), 1200)
        add_linear(pp.MODE_8PSK, lambda sps: packed_psk_demod(8, sps), 1200)
        add_linear(pp.MODE_BPSK_12500, lambda sps: packed_psk_demod(2, sps), 12500)
        add_linear(pp.MODE_QPSK_12500, lambda sps: packed_psk_demod(4, sps), 12500)
        add_linear(pp.MODE_8PSK_12500, lambda sps: packed_psk_demod(8, sps), 12500)
        add_linear(pp.MODE_QAM16, lambda sps: packed_qam_demod(16, sps), 2400)
        add_linear(pp.MODE_QAM64_6250, lambda sps: packed_qam_demod(64, sps), 6250)
        add_linear(pp.MODE_QAM64_12500, lambda sps: packed_qam_demod(64, sps), 12500)
        add_linear(pp.MODE_QAM256, lambda sps: packed_qam_demod(256, sps), 12500)
        add_linear(pp.MODE_QAM16_12500, lambda sps: packed_qam_demod(16, sps), 12500)
        if enable_tier4 and hasattr(pp, "MODE_SOQPSK_1M"):
            for name in (
                "MODE_SOQPSK_1M",
                "MODE_SOQPSK_5M",
                "MODE_SOQPSK_10M",
                "MODE_SOQPSK_20M",
                "MODE_SOQPSK_40M",
            ):
                if sr < MODE_BAUD[name] * 2:
                    continue
                direct = integer_samples_per_symbol(sr, MODE_BAUD[name])
                sps = direct if direct is not None else LINEAR_INTERNAL_SPS
                inner = packed_psk_demod(4, sps)
                if direct is None:
                    inner = resample_from_common(inner, MODE_BAUD[name], sr, sps)
                add(getattr(pp, name), inner)

        self.d_switch = bit_switch(
            self.d_rate_control, self.d_mode_to_index, len(self.d_demod_blocks)
        )
        self.connect(self, self.d_snr)
        mods = [None] * len(self.d_demod_blocks)
        for mode, block in self.d_demod_blocks.items():
            mods[self.d_mode_to_index[mode]] = block
        for block in mods:
            self.connect(self.d_snr, block)
        for idx, block in enumerate(mods):
            self.connect(block, (self.d_switch, idx))
        self.connect(self.d_switch, self)

    def get_snr_db(self):
        return self.d_snr.get_snr_db()

    def measure_and_adapt(self, ber=0.0, quality_score=None):
        snr = self.get_snr_db()
        if quality_score is None:
            quality_score = min(1.0, max(0.0, (snr - 5.0) / 25.0))
        # Record quality only. A two-station link changes mode through negotiation.
        self.d_rate_control.update_quality(snr, ber, quality_score)
        return snr
