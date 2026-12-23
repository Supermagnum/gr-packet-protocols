#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

import threading
import time

from qa_gr_test_env import ensure_build_packet_protocols_first

ensure_build_packet_protocols_first()

from gnuradio import blocks, gr, gr_unittest
from gnuradio.packet_protocols import (
    adaptive_rate_control,
    modulation_mode_t,
    modulation_negotiation,
)


class qa_modulation_negotiation(gr_unittest.TestCase):
    def test_auto_negotiation_does_not_deadlock(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QAM256,
        ]
        neg = modulation_negotiation("STA", modes, 500)
        rc = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK, enable_adaptation=True
        )
        sent = []

        def sender(cmd, data):
            sent.append((cmd, list(data)))

        neg.set_kiss_frame_sender(sender)
        neg.set_auto_negotiation_enabled(True, rc)
        neg.initiate_negotiation("PEER", modulation_mode_t.MODE_2FSK)
        rc.set_modulation_mode(modulation_mode_t.MODE_4FSK)

        tb = gr.top_block()
        src = blocks.vector_source_b([1, 2, 3, 4], False)
        sink = blocks.vector_sink_b()
        tb.connect(src, neg, sink)

        done = []

        def run():
            tb.run()
            done.append(True)

        t = threading.Thread(target=run)
        t.start()
        t.join(2.0)
        self.assertTrue(done, "modulation_negotiation.work deadlocked")
        self.assertEqual(list(sink.data()), [1, 2, 3, 4])

    def test_quality_feedback_and_ack_switch_both_ends(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
            modulation_mode_t.MODE_QAM16,
            modulation_mode_t.MODE_QAM256,
        ]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)

        def make_sender(peer):
            def sender(cmd, data):
                peer.handle_negotiation_frame(cmd, list(data))

            return sender

        a.set_kiss_frame_sender(make_sender(b))
        b.set_kiss_frame_sender(make_sender(a))

        b.send_quality_feedback("A", 40.0, 0.00001, 0.99)
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_QAM256)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_QAM256)
        self.assertFalse(a.is_negotiating())
        self.assertFalse(b.is_negotiating())

    def test_quality_feedback_clamps_to_supported_modes(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_8FSK,
            modulation_mode_t.MODE_16FSK,
            modulation_mode_t.MODE_BPSK,
            modulation_mode_t.MODE_QPSK,
            modulation_mode_t.MODE_8PSK,
            modulation_mode_t.MODE_QAM16,
            modulation_mode_t.MODE_QAM64_6250,
        ]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)

        def make_sender(peer):
            def sender(cmd, data):
                peer.handle_negotiation_frame(cmd, list(data))

            return sender

        a.set_kiss_frame_sender(make_sender(b))
        b.set_kiss_frame_sender(make_sender(a))
        unconstrained = rca.recommend_mode(40.0, 0.00001)
        self.assertNotIn(unconstrained, modes)
        b.send_quality_feedback("A", 40.0, 0.00001, 0.99)
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(rca.get_modulation_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_QAM64_6250)

    def test_quality_feedback_does_not_leave_unsupported_mode(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_8FSK,
            modulation_mode_t.MODE_16FSK,
            modulation_mode_t.MODE_BPSK,
            modulation_mode_t.MODE_QPSK,
            modulation_mode_t.MODE_8PSK,
            modulation_mode_t.MODE_QAM16,
            modulation_mode_t.MODE_QAM64_6250,
        ]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_QAM64_6250)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_QAM64_6250)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)

        def make_sender(peer):
            def sender(cmd, data):
                peer.handle_negotiation_frame(cmd, list(data))

            return sender

        a.set_kiss_frame_sender(make_sender(b))
        b.set_kiss_frame_sender(make_sender(a))
        b.send_quality_feedback("A", 55.0, 0.0, 0.99)
        self.assertEqual(rca.get_modulation_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_QAM64_6250)


if __name__ == "__main__":
    gr_unittest.run(qa_modulation_negotiation)
