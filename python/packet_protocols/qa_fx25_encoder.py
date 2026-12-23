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


class qa_fx25_encoder(gr_unittest.TestCase):
    FEC = 2

    def _run_roundtrip(self, payload_bytes, fec_type=None, depth=1):
        tb = gr.top_block()
        fec = self.FEC if fec_type is None else fec_type
        enc = fx25_encoder(
            fec_type=fec,
            interleaver_depth=depth,
            add_checksum=True,
            payload_length=len(payload_bytes),
        )
        dec = fx25_decoder(interleaver_depth=depth)
        src = blocks.vector_source_b(list(payload_bytes), False)
        sink = blocks.vector_sink_b()
        tb.connect(src, enc)
        tb.connect(enc, dec)
        tb.connect(dec, sink)
        tb.run()
        return bytes([x & 0xFF for x in sink.data()])

    def test_roundtrip_short(self):
        payload = bytes([0x55])
        raw = self._run_roundtrip(payload)
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_roundtrip_zeros(self):
        payload = bytes([0x00])
        raw = self._run_roundtrip(payload)
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_roundtrip_64_and_256_byte_payloads(self):
        for n in (64, 256):
            payload = bytes((i * 17 + 3) & 0xFF for i in range(n))
            raw = self._run_roundtrip(payload)
            self.assertEqual(ax25_ui_payload(raw), payload)

    def test_roundtrip_each_fx25_fec_mode(self):
        for fec_id in range(1, 9):
            with self.subTest(fec_type=fec_id):
                payload = bytes([0xA0 + fec_id])
                raw = self._run_roundtrip(payload, fec_type=fec_id)
                self.assertEqual(ax25_ui_payload(raw), payload)

    def test_interleaver_depths_roundtrip(self):
        payload = bytes([0x11, 0x22, 0x33, 0x44])
        for depth in range(2, 33):
            with self.subTest(depth=depth):
                raw = self._run_roundtrip(payload, depth=depth)
                self.assertEqual(ax25_ui_payload(raw), payload)


if __name__ == "__main__":
    gr_unittest.run(qa_fx25_encoder)
