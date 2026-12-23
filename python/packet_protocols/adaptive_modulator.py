#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
"""Adaptive modulator. Input is one unpacked bit per byte.

All modes share one sample rate. Each mode uses its own samples-per-symbol so
that switching the mode changes the baud rate. 8FSK and 16FSK are true M-FSK
tone sets, not 4FSK.
"""

import math

from gnuradio import analog
from gnuradio import blocks
from gnuradio import digital
from gnuradio import filter
from gnuradio import gr
from gnuradio.filter import firdes
import numpy

try:
    from gnuradio.packet_protocols.modulation_switch import modulation_switch as ModulationSwitch
except ImportError:
    try:
        from .modulation_switch import modulation_switch as ModulationSwitch
    except ImportError:
        from modulation_switch import modulation_switch as ModulationSwitch


def _import_packet_protocols():
    try:
        from gnuradio import packet_protocols

        return packet_protocols
    except (ImportError, ModuleNotFoundError):
        from . import packet_protocols_python as pp_python

        class PacketProtocols:
            modulation_mode_t = pp_python.modulation_mode_t
            adaptive_rate_control = pp_python.adaptive_rate_control

        return PacketProtocols()


# Known bits sent before every burst. The demodulator uses them to recover
# absolute carrier phase and gain. Non-differential PSK and QAM otherwise
# lose the constellation when the channel starts at an arbitrary phase.
# The sequence must not repeat under a short shift, or correlation can lock
# onto a rotated copy of the same training symbols.
def _training_bits(count=2064, seed=0xC0FFEE):
    bits = []
    state = seed
    for i in range(count):
        state = (1664525 * state + 1013904223 + 97 * i) & 0xFFFFFFFF
        bits.append((state >> 17) & 1)
    return bits


# 2064 bits divide every supported bits-per-symbol value: 1, 2, 3, 4, 6 and 8.
TRAINING_BITS = _training_bits()

# Linear modes insert pilots so the demodulator can reacquire phase after a
# fade. Lengths divide every supported bits-per-symbol value, including 3 and 6.
PILOT_DATA_BITS = 384
PILOT_BITS = [((i * 41) ^ (i >> 1) ^ 0x3C) & 1 for i in range(48)]


class pilot_bit_inserter(gr.basic_block):
    """Insert PILOT_BITS after every PILOT_DATA_BITS of caller data."""

    def __init__(self):
        gr.basic_block.__init__(
            self,
            name="pilot_bit_inserter",
            in_sig=[numpy.uint8],
            out_sig=[numpy.uint8],
        )
        self._data_left = PILOT_DATA_BITS
        self._pilot_at = 0

    def forecast(self, noutput_items, ninputs):
        if self._pilot_at > 0:
            return [0] * ninputs
        return [noutput_items] * ninputs

    def general_work(self, input_items, output_items):
        out = output_items[0]
        produced = 0
        consumed = 0
        incoming = input_items[0]
        while produced < len(out):
            if self._pilot_at > 0 or self._data_left == 0:
                if self._pilot_at == 0:
                    self._pilot_at = 1
                    self._data_left = PILOT_DATA_BITS
                idx = self._pilot_at - 1
                if idx >= len(PILOT_BITS):
                    self._pilot_at = 0
                    continue
                out[produced] = PILOT_BITS[idx]
                produced += 1
                self._pilot_at += 1
                if self._pilot_at > len(PILOT_BITS):
                    self._pilot_at = 0
                continue
            if consumed >= len(incoming):
                break
            out[produced] = int(incoming[consumed]) & 1
            produced += 1
            consumed += 1
            self._data_left -= 1
        self.consume(0, consumed)
        return produced


class linear_pilot_mod(gr.hier_block2):
    """Linear modulator that prefixes periodic pilot bits."""

    def __init__(self, inner):
        gr.hier_block2.__init__(
            self,
            "linear_pilot_mod",
            gr.io_signature(1, 1, gr.sizeof_char),
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
        )
        self.pilots = pilot_bit_inserter()
        self.inner = inner
        self.connect(self, self.pilots, self.inner, self)


class training_prefix(gr.basic_block):
    """Emit TRAINING_BITS, then pass the caller bit stream through."""

    def __init__(self, bits=None):
        gr.basic_block.__init__(
            self,
            name="training_prefix",
            in_sig=[numpy.uint8],
            out_sig=[numpy.uint8],
        )
        self._bits = list(TRAINING_BITS if bits is None else bits)
        self._sent = 0

    def forecast(self, noutput_items, ninputs):
        if self._sent < len(self._bits):
            return [0] * ninputs
        return [noutput_items] * ninputs

    def general_work(self, input_items, output_items):
        out = output_items[0]
        if self._sent < len(self._bits):
            n = min(len(out), len(self._bits) - self._sent)
            out[:n] = self._bits[self._sent : self._sent + n]
            self._sent += n
            self.consume(0, 0)
            return n
        n = min(len(input_items[0]), len(out))
        if n:
            out[:n] = input_items[0][:n]
        self.consume(0, n)
        return n


# Baud rates that match adaptive_rate_control data rates.
MODE_BAUD = {
    "MODE_2FSK": 1200,
    "MODE_4FSK": 1200,
    "MODE_8FSK": 1200,
    "MODE_16FSK": 1200,
    "MODE_BPSK": 1200,
    "MODE_QPSK": 1200,
    "MODE_8PSK": 1200,
    "MODE_QAM16": 2400,
    "MODE_QAM64_6250": 6250,
    "MODE_QAM64_12500": 12500,
    "MODE_QAM256": 12500,
    "MODE_BPSK_12500": 12500,
    "MODE_QPSK_12500": 12500,
    "MODE_8PSK_12500": 12500,
    "MODE_QAM16_12500": 12500,
    "MODE_SOQPSK_1M": 781000,
    "MODE_SOQPSK_5M": 3900000,
    "MODE_SOQPSK_10M": 7800000,
    "MODE_SOQPSK_20M": 15600000,
    "MODE_SOQPSK_40M": 31300000,
}

MODE_BITS = {
    "MODE_2FSK": 1,
    "MODE_4FSK": 2,
    "MODE_8FSK": 3,
    "MODE_16FSK": 4,
    "MODE_BPSK": 1,
    "MODE_QPSK": 2,
    "MODE_8PSK": 3,
    "MODE_QAM16": 4,
    "MODE_QAM64_6250": 6,
    "MODE_QAM64_12500": 6,
    "MODE_QAM256": 8,
    "MODE_BPSK_12500": 1,
    "MODE_QPSK_12500": 2,
    "MODE_8PSK_12500": 3,
    "MODE_QAM16_12500": 4,
    "MODE_SOQPSK_1M": 2,
    "MODE_SOQPSK_5M": 2,
    "MODE_SOQPSK_10M": 2,
    "MODE_SOQPSK_20M": 2,
    "MODE_SOQPSK_40M": 2,
}

# Occupied bandwidth estimates used for the 144.900 MHz 12 kHz rule.
# FSK: Carson with modulation index 0.5. Linear modes: baud * (1 + 0.35).
def occupied_bandwidth_hz(mode_name):
    baud = MODE_BAUD[mode_name]
    bits = MODE_BITS[mode_name]
    if "FSK" in mode_name:
        arity = 1 << bits
        return baud * (arity + 1) * 0.5 + baud
    return baud * 1.35


def modes_fitting_bandwidth(max_hz, enable_tier4=False):
    names = []
    for name in MODE_BAUD:
        if name.startswith("MODE_SOQPSK") and not enable_tier4:
            continue
        if occupied_bandwidth_hz(name) <= max_hz:
            names.append(name)
    return names


def samples_per_symbol_for(sample_rate, baud):
    sps = float(sample_rate) / float(baud)
    if sps < 2.0:
        raise ValueError(
            "sample_rate %s is too low for baud %s (need sps >= 2)" % (sample_rate, baud)
        )
    return sps


def bits_to_symbols(bits_per_symbol):
    """Group unpacked bits (one bit per byte) into one symbol index per byte."""
    return blocks.repack_bits_bb(1, bits_per_symbol, "", False, gr.GR_MSB_FIRST)


def mfsk_internal_sps(arity):
    """Samples per symbol so M-FSK tones stay inside Nyquist at baud*sps."""
    # Highest tone is ((arity-1)/2)*baud. Need sample_rate > 2*fmax, i.e. sps > arity-1.
    return max(4, int(arity) * 2)


# Linear PSK/QAM clock recovery needs more than 4 samples/symbol. At 4 sps,
# Mueller-Muller recovery loses lock on AX.25/FX.25 flag runs (symbols 7 and 14).
LINEAR_INTERNAL_SPS = 16


class mfsk_mod(gr.hier_block2):
    """M-FSK modulator. Input is unpacked bits. Output is complex baseband."""

    def __init__(self, arity, sample_rate, samples_per_symbol):
        gr.hier_block2.__init__(
            self,
            "mfsk_mod",
            gr.io_signature(1, 1, gr.sizeof_char),
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
        )
        bits = int(round(math.log2(arity)))
        baud = float(sample_rate) / float(samples_per_symbol)
        tones = []
        for k in range(arity):
            tones.append((k - (arity - 1) / 2.0) * baud)
        self.packer = bits_to_symbols(bits)
        self.mapper = digital.chunks_to_symbols_bf(tones, 1)
        interp = max(1, int(round(samples_per_symbol)))
        self.repeat = blocks.repeat(gr.sizeof_float, interp)
        sensitivity = 2.0 * math.pi / float(sample_rate)
        self.fm = analog.frequency_modulator_fc(sensitivity)
        self.connect(self, self.packer, self.mapper, self.repeat, self.fm, self)

    def set_samples_per_symbol(self, samples_per_symbol):
        self.repeat.set_interpolation(max(1, int(round(samples_per_symbol))))


def _psk_points(constellation_points):
    const = digital.psk.psk_constellation(
        constellation_points, mod_code=digital.utils.mod_codes.GRAY_CODE, differential=False
    )
    return list(const.points()), const


def _qam_points(constellation_points):
    const = digital.qam.qam_constellation(
        constellation_points=constellation_points,
        differential=False,
        mod_code="gray",
    )
    return list(const.points()), const


class packed_psk_mod(gr.hier_block2):
    """Linear PSK. Input is one unpacked bit per byte; symbols are not packed."""

    def __init__(self, constellation_points, samples_per_symbol):
        gr.hier_block2.__init__(
            self,
            "packed_psk_mod",
            gr.io_signature(1, 1, gr.sizeof_char),
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
        )
        bits = int(round(math.log2(constellation_points)))
        points, self.const = _psk_points(constellation_points)
        self.packer = bits_to_symbols(bits)
        self.mapper = digital.chunks_to_symbols_bc(points, 1)
        interp = max(1, int(round(samples_per_symbol)))
        self.repeat = blocks.repeat(gr.sizeof_gr_complex, interp)
        self.connect(self, self.packer, self.mapper, self.repeat, self)


class packed_qam_mod(gr.hier_block2):
    """Linear QAM. Input is one unpacked bit per byte; symbols are not packed."""

    def __init__(self, constellation_points, samples_per_symbol):
        gr.hier_block2.__init__(
            self,
            "packed_qam_mod",
            gr.io_signature(1, 1, gr.sizeof_char),
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
        )
        bits = int(round(math.log2(constellation_points)))
        points, self.const = _qam_points(constellation_points)
        self.packer = bits_to_symbols(bits)
        self.mapper = digital.chunks_to_symbols_bc(points, 1)
        interp = max(1, int(round(samples_per_symbol)))
        self.repeat = blocks.repeat(gr.sizeof_gr_complex, interp)
        self.connect(self, self.packer, self.mapper, self.repeat, self)


def _ratio(sample_rate, internal_rate):
    from fractions import Fraction

    frac = Fraction(sample_rate / internal_rate).limit_denominator(1000)
    return frac.numerator, frac.denominator


def integer_samples_per_symbol(sample_rate, baud):
    """Return integer samples/symbol when the common rate divides the baud rate."""
    sps = float(sample_rate) / float(baud)
    rounded = int(round(sps))
    if rounded >= 4 and abs(sps - rounded) < 1e-6:
        return rounded
    return None


# Narrower transition than the GNU Radio default. The default resampler
# and a 0.2 fractional bandwidth leave enough ISI to break 64-QAM and
# 256-QAM after resampling. A 0.1 transition recovered QAM256 at 48 kHz.
RESAMPLER_FRACTIONAL_BW = 0.1


class resample_to_common(gr.hier_block2):
    """Run a modulator at baud*internal_sps, then resample to the common sample rate."""

    def __init__(self, inner, baud, sample_rate, internal_sps=4):
        gr.hier_block2.__init__(
            self,
            "resample_to_common",
            gr.io_signature(1, 1, gr.sizeof_char),
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
        )
        internal = float(baud) * float(internal_sps)
        interp, decim = _ratio(float(sample_rate), internal)
        self.inner = inner
        self.rr = filter.rational_resampler_ccc(interp, decim, [], RESAMPLER_FRACTIONAL_BW)
        self.connect(self, self.inner, self.rr, self)


class adaptive_modulator(gr.hier_block2):
    """Bits in, complex baseband out. Mode switch changes baud via sps."""

    def __init__(
        self,
        initial_mode=None,
        samples_per_symbol=2,
        enable_adaptation=True,
        hysteresis_db=2.0,
        enable_tier4=False,
        sample_rate=300000,
        fixed_mode=False,
    ):
        packet_protocols = _import_packet_protocols()
        if initial_mode is None:
            initial_mode = packet_protocols.modulation_mode_t.MODE_2FSK

        gr.hier_block2.__init__(
            self,
            "adaptive_modulator",
            gr.io_signature(1, 1, gr.sizeof_char),
            gr.io_signature(1, 1, gr.sizeof_gr_complex),
        )

        self.d_packet_protocols = packet_protocols
        self.d_sample_rate = float(sample_rate)
        self.d_samples_per_symbol = samples_per_symbol
        self.d_current_mode = initial_mode
        self.d_fixed_mode = bool(fixed_mode)
        self.d_rate_control = packet_protocols.adaptive_rate_control(
            initial_mode=initial_mode,
            enable_adaptation=enable_adaptation,
            hysteresis_db=hysteresis_db,
            enable_tier4=enable_tier4,
        )
        self.d_mod_blocks = {}
        self.d_mode_to_index = {}
        self.d_index = 0
        self._create_modulators()
        self.d_switch = ModulationSwitch(
            self.d_rate_control, self.d_mode_to_index, len(self.d_mod_blocks)
        )
        self.d_branch_heads = {}
        self._keepalive = []
        self._connect_modulators()
        self.connect(self.d_switch, self)

    def _mode_name(self, mode):
        for name in MODE_BAUD:
            enum_val = getattr(self.d_packet_protocols.modulation_mode_t, name, None)
            if enum_val == mode:
                return name
        return None

    def _sps_for(self, mode_name):
        return samples_per_symbol_for(self.d_sample_rate, MODE_BAUD[mode_name])

    def _add(self, mode, block):
        # A fixed-mode burst does not need every modulator running. Building
        # only the selected mode keeps a long IQ capture from modulating the
        # same bits once per unused mode.
        if self.d_fixed_mode and mode != self.d_current_mode:
            return
        self.d_mod_blocks[mode] = block
        self.d_mode_to_index[mode] = self.d_index
        self.d_index += 1

    def _create_modulators(self):
        pp = self.d_packet_protocols.modulation_mode_t
        # Prefer an integer samples/symbol at the shared sample rate. Resample
        # only when the baud rate does not divide that rate. A mode change
        # still changes the baud rate.
        sr = self.d_sample_rate
        gfsk_sps = integer_samples_per_symbol(sr, MODE_BAUD["MODE_2FSK"])
        if gfsk_sps is None:
            self._add(
                pp.MODE_2FSK,
                resample_to_common(
                    digital.gfsk_mod(
                        samples_per_symbol=4, sensitivity=1.0, bt=0.35, do_unpack=False
                    ),
                    MODE_BAUD["MODE_2FSK"],
                    sr,
                ),
            )
        else:
            self._add(
                pp.MODE_2FSK,
                digital.gfsk_mod(
                    samples_per_symbol=gfsk_sps,
                    sensitivity=1.0,
                    bt=0.35,
                    do_unpack=False,
                ),
            )
        for arity, mode in ((4, pp.MODE_4FSK), (8, pp.MODE_8FSK), (16, pp.MODE_16FSK)):
            baud = MODE_BAUD["MODE_%dFSK" % arity]
            direct = integer_samples_per_symbol(sr, baud)
            sps = direct if direct is not None else mfsk_internal_sps(arity)
            inner = mfsk_mod(arity, baud * sps, sps)
            if direct is None:
                inner = resample_to_common(inner, baud, sr, sps)
            self._add(mode, inner)
        lin = LINEAR_INTERNAL_SPS

        def add_linear(mode, factory, baud):
            direct = integer_samples_per_symbol(sr, baud)
            sps = direct if direct is not None else lin
            inner = factory(sps)
            if direct is None:
                inner = resample_to_common(inner, baud, sr, sps)
            self._add(mode, inner)

        add_linear(pp.MODE_BPSK, lambda sps: packed_psk_mod(2, sps), 1200)
        add_linear(pp.MODE_QPSK, lambda sps: packed_psk_mod(4, sps), 1200)
        add_linear(pp.MODE_8PSK, lambda sps: packed_psk_mod(8, sps), 1200)
        add_linear(pp.MODE_BPSK_12500, lambda sps: packed_psk_mod(2, sps), 12500)
        add_linear(pp.MODE_QPSK_12500, lambda sps: packed_psk_mod(4, sps), 12500)
        add_linear(pp.MODE_8PSK_12500, lambda sps: packed_psk_mod(8, sps), 12500)
        add_linear(pp.MODE_QAM16, lambda sps: packed_qam_mod(16, sps), 2400)
        add_linear(pp.MODE_QAM64_6250, lambda sps: packed_qam_mod(64, sps), 6250)
        add_linear(pp.MODE_QAM64_12500, lambda sps: packed_qam_mod(64, sps), 12500)
        add_linear(pp.MODE_QAM256, lambda sps: packed_qam_mod(256, sps), 12500)
        add_linear(pp.MODE_QAM16_12500, lambda sps: packed_qam_mod(16, sps), 12500)
        if hasattr(pp, "MODE_SOQPSK_1M"):
            for name, enum_name in (
                ("MODE_SOQPSK_1M", "MODE_SOQPSK_1M"),
                ("MODE_SOQPSK_5M", "MODE_SOQPSK_5M"),
                ("MODE_SOQPSK_10M", "MODE_SOQPSK_10M"),
                ("MODE_SOQPSK_20M", "MODE_SOQPSK_20M"),
                ("MODE_SOQPSK_40M", "MODE_SOQPSK_40M"),
            ):
                if self.d_sample_rate < MODE_BAUD[name] * 2:
                    continue
                self._add(
                    getattr(pp, enum_name),
                    packed_psk_mod(
                        4,
                        integer_samples_per_symbol(sr, MODE_BAUD[name])
                        or LINEAR_INTERNAL_SPS,
                    )
                    if integer_samples_per_symbol(sr, MODE_BAUD[name]) is not None
                    else resample_to_common(
                        packed_psk_mod(4, LINEAR_INTERNAL_SPS),
                        MODE_BAUD[name],
                        sr,
                        LINEAR_INTERNAL_SPS,
                    ),
                )

    def _connect_modulators(self):
        mods_by_index = [None] * len(self.d_mod_blocks)
        for mode, mod_block in self.d_mod_blocks.items():
            idx = self.d_mode_to_index[mode]
            mods_by_index[idx] = mod_block
        # Pilots are inserted before the training prefix. Putting the prefix
        # first would splice pilots into the training sequence.
        for idx, mod_block in enumerate(mods_by_index):
            if mod_block is None:
                continue
            training = training_prefix()
            self.d_branch_heads[idx] = training
            self._keepalive.append(training)
            mode = None
            for candidate, candidate_idx in self.d_mode_to_index.items():
                if candidate_idx == idx:
                    mode = candidate
                    break
            name = self._mode_name(mode) or ""
            if "FSK" in name:
                self.connect(self, training, mod_block)
            else:
                pilots = pilot_bit_inserter()
                self._keepalive.append(pilots)
                self.connect(self, pilots, training, mod_block)
        for idx, mod_block in enumerate(mods_by_index):
            if mod_block is not None:
                self.connect(mod_block, (self.d_switch, idx))

    def get_rate_control(self):
        return self.d_rate_control

    def get_modulation_mode(self):
        return self.d_rate_control.get_modulation_mode()

    def set_modulation_mode(self, mode):
        self.d_rate_control.set_modulation_mode(mode)
        self.d_current_mode = mode

    def set_adaptation_enabled(self, enabled):
        self.d_rate_control.set_adaptation_enabled(enabled)

    def get_sample_rate(self):
        return self.d_sample_rate
