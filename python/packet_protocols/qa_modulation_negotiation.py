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

        for _ in range(12):
            b.send_quality_feedback("A", 40.0, 0.00001, 0.99)
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_QAM256)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_QAM256)
        self.assertEqual(rca.get_modulation_mode(), modulation_mode_t.MODE_QAM256)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_QAM256)
        self.assertFalse(a.is_negotiating())
        self.assertFalse(b.is_negotiating())

    def test_both_ends_agree_after_successful_negotiation(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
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
        for _ in range(8):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        self.assertNotEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        self.assertEqual(rca.get_modulation_mode(), rcb.get_modulation_mode())
        self.assertFalse(a.is_negotiating())
        self.assertFalse(b.is_negotiating())

    def test_lost_ack_does_not_leave_ends_on_different_modes(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
        ]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)
        drop_ack = {"on": True}

        def make_sender(peer):
            def sender(cmd, data):
                if drop_ack["on"] and int(cmd) == 0x12:
                    peer.note_missed_control_frame()
                    return
                peer.handle_negotiation_frame(cmd, list(data))

            return sender

        a.set_kiss_frame_sender(make_sender(b))
        b.set_kiss_frame_sender(make_sender(a))
        b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        self.assertEqual(rca.get_modulation_mode(), modulation_mode_t.MODE_2FSK)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_2FSK)

    def test_repeated_loss_notifies_peer_and_falls_both_ends_back(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
        ]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)
        drop_feedback = {"on": False}

        def sender_from_a(cmd, data):
            b.handle_negotiation_frame(cmd, list(data))

        def sender_from_b(cmd, data):
            if drop_feedback["on"] and int(cmd) == 0x14:
                a.note_missed_control_frame()
                return
            a.handle_negotiation_frame(cmd, list(data))

        a.set_kiss_frame_sender(sender_from_a)
        b.set_kiss_frame_sender(sender_from_b)
        for _ in range(8):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        self.assertNotEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        drop_feedback["on"] = True
        for _ in range(3):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        drop_feedback["on"] = False
        for _ in range(8):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        self.assertNotEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)

    def test_receiver_quality_measurement_does_not_change_mode(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
        ]
        b = modulation_negotiation("B", modes, 1000)
        rcb = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK, enable_adaptation=True
        )
        b.set_auto_negotiation_enabled(True, rcb)
        rcb.update_quality(40.0, 0.00001, 0.99)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_2FSK)
        self.assertNotEqual(rcb.get_recommended_mode(), modulation_mode_t.MODE_2FSK)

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
        unconstrained = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK
        ).recommend_mode(40.0, 0.00001)
        self.assertNotIn(unconstrained, modes)
        rcb.set_local_switching_enabled(False)
        rcb.update_quality(40.0, 0.00001, 0.99)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_2FSK)
        for _ in range(16):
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
        rca.set_modulation_mode(modulation_mode_t.MODE_QAM64_6250)
        rcb.set_modulation_mode(modulation_mode_t.MODE_QAM64_6250)
        for _ in range(16):
            b.send_quality_feedback("A", 55.0, 0.0, 0.99)
        self.assertEqual(rca.get_modulation_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(rcb.get_modulation_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_QAM64_6250)

    def test_crc_rejects_corrupted_negotiation_frame(self):
        modes = [modulation_mode_t.MODE_2FSK, modulation_mode_t.MODE_4FSK]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_4FSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_4FSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)
        captured = []

        def capture(cmd, data):
            captured.append((cmd, list(data)))

        b.set_kiss_frame_sender(capture)
        b.send_quality_feedback("A", 12.0, 0.001, 0.6)
        self.assertEqual(len(captured), 1)
        cmd, payload = captured[0]
        self.assertGreaterEqual(len(payload), 3)
        good_mode = a.get_negotiated_mode()
        bad = list(payload)
        bad[0] ^= 0xFF
        a.handle_negotiation_frame(cmd, bad)
        self.assertEqual(a.get_negotiated_mode(), good_mode)
        a.handle_negotiation_frame(cmd, payload)
        self.assertEqual(a.get_missed_control_frames(), 0)

    def test_repeated_loss_falls_back_to_2fsk_then_recovers(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
        ]
        a = modulation_negotiation("A", modes, 1000)
        b = modulation_negotiation("B", modes, 1000)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_QPSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_QPSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)

        def make_sender(peer):
            def sender(cmd, data):
                peer.handle_negotiation_frame(cmd, list(data))

            return sender

        a.set_kiss_frame_sender(make_sender(b))
        b.set_kiss_frame_sender(make_sender(a))
        for _ in range(8):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        a.note_missed_control_frame()
        b.note_missed_control_frame()
        a.note_missed_control_frame()
        b.note_missed_control_frame()
        a.note_missed_control_frame()
        b.note_missed_control_frame()
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        self.assertEqual(b.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        for _ in range(8):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        self.assertNotEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)

    def test_lost_negotiation_request_times_out_and_retries(self):
        modes = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
        ]
        a = modulation_negotiation("A", modes, 50)
        b = modulation_negotiation("B", modes, 50)
        rca = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        rcb = adaptive_rate_control(initial_mode=modulation_mode_t.MODE_2FSK)
        a.set_auto_negotiation_enabled(True, rca)
        b.set_auto_negotiation_enabled(True, rcb)
        drop_requests = {"n": 1}

        def make_sender(peer):
            def sender(cmd, data):
                if int(cmd) == 0x10 and drop_requests["n"] > 0:
                    drop_requests["n"] -= 1
                    peer.note_missed_control_frame()
                    return
                peer.handle_negotiation_frame(cmd, list(data))

            return sender

        a.set_kiss_frame_sender(make_sender(b))
        b.set_kiss_frame_sender(make_sender(a))
        b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertTrue(a.is_negotiating())
        self.assertEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)
        time.sleep(0.08)
        for _ in range(8):
            b.send_quality_feedback("A", 18.0, 0.0001, 0.9)
        self.assertFalse(a.is_negotiating())
        self.assertEqual(a.get_negotiated_mode(), b.get_negotiated_mode())
        self.assertNotEqual(a.get_negotiated_mode(), modulation_mode_t.MODE_2FSK)


if __name__ == "__main__":
    gr_unittest.run(qa_modulation_negotiation)
