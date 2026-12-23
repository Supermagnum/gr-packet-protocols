#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from qa_gr_test_env import ensure_build_packet_protocols_first

ensure_build_packet_protocols_first()

from gnuradio import blocks, gr, gr_unittest

from gnuradio.packet_protocols import ax25_decoder, ax25_encoder

from qa_codec_utils import ax25_ui_payload, split_fixed_chunks


class qa_ax25_encoder(gr_unittest.TestCase):
    def _run_roundtrip(self, payload_bytes, payload_length=None):
        tb = gr.top_block()
        plen = len(payload_bytes) if payload_length is None else payload_length
        enc = ax25_encoder("N0CALL", "0", "N1CALL", "0", payload_length=plen)
        dec = ax25_decoder()
        src = blocks.vector_source_b(list(payload_bytes), False)
        sink = blocks.vector_sink_b()
        tb.connect(src, enc)
        tb.connect(enc, dec)
        tb.connect(dec, sink)
        tb.run()
        return bytes([x & 0xFF for x in sink.data()])

    def test_roundtrip_short_single_byte(self):
        payload = bytes([0x42])
        raw = self._run_roundtrip(payload)
        self.assertGreater(len(raw), 0)
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_roundtrip_all_zeros(self):
        payload = bytes([0x00])
        raw = self._run_roundtrip(payload)
        self.assertEqual(ax25_ui_payload(raw), payload)

    def test_roundtrip_64_and_256_as_one_frame(self):
        for n in (64, 256):
            payload = bytes(range(n))
            raw = self._run_roundtrip(payload)
            self.assertEqual(ax25_ui_payload(raw), payload)

    def test_roundtrip_many_frames_max_coverage(self):
        payload = bytes(range(256))
        raw = self._run_roundtrip(payload, payload_length=1)
        pdu_len = 19
        self.assertEqual(len(raw) % pdu_len, 0)
        pdus = split_fixed_chunks(raw, pdu_len)
        self.assertEqual(len(pdus), 256)
        recovered = b"".join(ax25_ui_payload(p) for p in pdus)
        self.assertEqual(recovered, payload)

    def test_fcs_rejects_corrupted_frame(self):
        tb = gr.top_block()
        enc = ax25_encoder("N0CALL", "0", "N1CALL", "0")
        src = blocks.vector_source_b([0x42], False)
        sink_bits = blocks.vector_sink_b()
        tb.connect(src, enc)
        tb.connect(enc, sink_bits)
        tb.run()
        bits = [int(x) & 1 for x in sink_bits.data()]
        bits[40] ^= 1
        tb2 = gr.top_block()
        dec = ax25_decoder()
        src2 = blocks.vector_source_b(bits, False)
        sink = blocks.vector_sink_b()
        tb2.connect(src2, dec)
        tb2.connect(dec, sink)
        tb2.run()
        self.assertEqual(len(sink.data()), 0)


if __name__ == "__main__":
    gr_unittest.run(qa_ax25_encoder)
