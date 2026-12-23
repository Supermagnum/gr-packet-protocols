#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from qa_gr_test_env import ensure_build_packet_protocols_first

ensure_build_packet_protocols_first()

from gnuradio import blocks, gr, gr_unittest

from gnuradio.packet_protocols import fx25_decoder, fx25_encoder

from qa_codec_utils import ax25_ui_payload


class qa_fx25_decoder(gr_unittest.TestCase):
    FEC = 2

    def setUp(self):
        self.tb = gr.top_block()

    def tearDown(self):
        self.tb = None

    def _encoder_bits(self, payload):
        tb = gr.top_block()
        enc = fx25_encoder(
            fec_type=self.FEC,
            interleaver_depth=1,
            add_checksum=True,
            payload_length=len(payload),
        )
        src = blocks.vector_source_b(list(payload), False)
        sink = blocks.vector_sink_b()
        tb.connect(src, enc)
        tb.connect(enc, sink)
        tb.run()
        return [int(x) & 1 for x in sink.data()]

    def test_decoder_from_encoder_bits(self):
        payload = bytes([0x3C])
        bits = self._encoder_bits(payload)
        self.tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        self.tb.connect(src, dec)
        self.tb.connect(dec, sink)
        self.tb.run()
        raw = bytes([x & 0xFF for x in sink.data()])
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_corrects_payload_bit_error_before_fcs(self):
        payload = bytes([0x55, 0x66, 0x77])
        bits = self._encoder_bits(payload)
        # Flip a bit inside the RS codeblock (after the 64-bit tag).
        bits[64 + 20] ^= 1
        self.tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        self.tb.connect(src, dec)
        self.tb.connect(dec, sink)
        self.tb.run()
        raw = bytes([x & 0xFF for x in sink.data()])
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_header_tag_bit_error_still_decodes(self):
        payload = bytes([0x55])
        bits = self._encoder_bits(payload)
        bits[8] ^= 1
        self.tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        self.tb.connect(src, dec)
        self.tb.connect(dec, sink)
        self.tb.run()
        raw = bytes([x & 0xFF for x in sink.data()])
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_uncorrectable_block_is_dropped(self):
        payload = bytes([0x21, 0x22, 0x23, 0x24])
        bits = self._encoder_bits(payload)
        # FX.25 FEC type 2 corrects at most 8 symbols. Flip 20 separated bits
        # inside the Reed-Solomon block so correction and the AX.25 FCS fail.
        for n in range(20):
            bits[64 + 8 * n] ^= 1
        self.tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        self.tb.connect(src, dec)
        self.tb.connect(dec, sink)
        self.tb.run()
        self.assertEqual(len(sink.data()), 0)

    def test_noise_inputs_no_crash(self):
        bits = [((i * 17) >> 3) & 1 for i in range(4000)]
        self.tb = gr.top_block()
        dec = fx25_decoder()
        src = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        self.tb.connect(src, dec)
        self.tb.connect(dec, sink)
        self.tb.run()
        self.assertIsNotNone(sink.data())


if __name__ == "__main__":
    gr_unittest.run(qa_fx25_decoder)
