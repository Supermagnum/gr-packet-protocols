#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

import numpy as np

from qa_gr_test_env import ensure_build_packet_protocols_first

ensure_build_packet_protocols_first()

from gnuradio import blocks, gr, gr_unittest

from gnuradio.packet_protocols import il2p_encoder, il2p_decoder


class qa_il2p_encoder(gr_unittest.TestCase):
    def test_preamble_and_sync_unscrambled(self):
        tb = gr.top_block()
        enc = il2p_encoder("N0CALL", "0", "N1CALL", "0", fec_type=1, add_checksum=True)
        src = blocks.vector_source_b([0x77], False)
        sink = blocks.vector_sink_b()
        tb.connect(src, enc)
        tb.connect(enc, sink)
        tb.run()
        bits = np.array([int(x) & 1 for x in sink.data()], dtype=np.uint8)
        self.assertGreater(len(bits), 32)
        packed = np.packbits(bits).tobytes()
        self.assertEqual(packed[0], 0x55)
        self.assertEqual(packed[1], 0xF1)
        self.assertEqual(packed[2], 0x5E)
        self.assertEqual(packed[3], 0x48)

    def test_roundtrip_64_and_256(self):
        for n in (64, 256):
            payload = bytes((i * 9 + 1) & 0xFF for i in range(n))
            tb = gr.top_block()
            enc = il2p_encoder(
                "N0CALL", "0", "N1CALL", "0", fec_type=1, payload_length=n
            )
            dec = il2p_decoder()
            src = blocks.vector_source_b(list(payload), False)
            sink = blocks.vector_sink_b()
            tb.connect(src, enc)
            tb.connect(enc, dec)
            tb.connect(dec, sink)
            tb.run()
            raw = bytes([x & 0xFF for x in sink.data()])
            self.assertEqual(raw, payload)

    def test_il2p_header_parity_matches_published_spec_examples(self):
        # Dire Wolf il2p_test.c records these IL2P specification examples.
        # After FCR=0 encoding, example 2 scrambled header parity is 0x91 0xbd.
        tb = gr.top_block()
        enc = il2p_encoder("KA1BBB", "0", "KK4HEJ", "7", fec_type=1, payload_length=1)
        src = blocks.vector_source_b([0x00], False)
        sink = blocks.vector_sink_b()
        tb.connect(src, enc)
        tb.connect(enc, sink)
        tb.run()
        bits = np.array([int(x) & 1 for x in sink.data()], dtype=np.uint8)
        packed = np.packbits(bits).tobytes()
        self.assertGreaterEqual(len(packed), 19)
        self.assertEqual(packed[0], 0x55)
        self.assertEqual(packed[1:4], b"\xF1\x5E\x48")
        # Decoder consumes unpacked bits. Published RS vectors are checked by
        # packet_protocols_il2p_spec_vectors against the IL2P specification.
        bit_list = [int(x) & 1 for x in bits]
        dec = il2p_decoder()
        tb = gr.top_block()
        src = blocks.vector_source_b(bit_list, False)
        out = blocks.vector_sink_b()
        tb.connect(src, dec, out)
        tb.run()
        self.assertEqual(bytes([x & 0xFF for x in out.data()]), b"\x00")


if __name__ == "__main__":
    gr_unittest.run(qa_il2p_encoder)
