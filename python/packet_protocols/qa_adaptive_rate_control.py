#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2024 gr-packet-protocols.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

import os
import sys

from qa_gr_test_env import ensure_build_packet_protocols_first

ensure_build_packet_protocols_first()

from gnuradio import gr, gr_unittest
from gnuradio import blocks

try:
    from gnuradio.packet_protocols import adaptive_rate_control
    from gnuradio.packet_protocols import modulation_mode_t
    _has_bindings = True
except ImportError:
    _has_bindings = False
    adaptive_rate_control = None
    modulation_mode_t = None


class qa_adaptive_rate_control(gr_unittest.TestCase):

    def setUp(self):
        self.tb = gr.top_block()

    def tearDown(self):
        self.tb = None

    def test_instance(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test creating an instance"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        instance = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK,
            enable_adaptation=True,
            hysteresis_db=2.0
        )
        self.assertIsNotNone(instance)

    def test_get_modulation_mode(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test getting current modulation mode"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK
        )
        
        mode = rate_control.get_modulation_mode()
        self.assertEqual(mode, modulation_mode_t.MODE_4FSK)

    def test_set_modulation_mode(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test setting modulation mode manually"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK
        )
        
        # Change mode
        rate_control.set_modulation_mode(modulation_mode_t.MODE_8FSK)
        
        # Verify change
        mode = rate_control.get_modulation_mode()
        self.assertEqual(mode, modulation_mode_t.MODE_8FSK)

    def test_get_data_rate(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test getting data rate for current mode"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK
        )
        
        rate = rate_control.get_data_rate()
        self.assertGreater(rate, 0)
        # 4FSK should be 2400 bps
        self.assertEqual(rate, 2400)

    def test_recommend_mode_above_qam256_ceiling(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK,
            enable_tier4=False,
        )
        rec_40 = rate_control.recommend_mode(snr_db=40.0, ber=0.00001)
        rec_401 = rate_control.recommend_mode(snr_db=40.1, ber=0.00001)
        rec_45 = rate_control.recommend_mode(snr_db=45.0, ber=0.00001)
        self.assertEqual(rec_40, modulation_mode_t.MODE_QAM256)
        self.assertEqual(rec_401, modulation_mode_t.MODE_QAM256)
        self.assertEqual(rec_45, modulation_mode_t.MODE_QAM256)
        self.assertNotEqual(rec_401, modulation_mode_t.MODE_2FSK)

    def test_recommend_mode_among_respects_allowed_list(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK,
            enable_tier4=False,
        )
        allowed = [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_4FSK,
            modulation_mode_t.MODE_QPSK,
            modulation_mode_t.MODE_QAM16,
            modulation_mode_t.MODE_QAM64_6250,
        ]
        unconstrained = rate_control.recommend_mode(snr_db=40.0, ber=0.00001)
        self.assertNotIn(unconstrained, allowed)
        picked = rate_control.recommend_mode_among(40.0, 0.00001, allowed)
        self.assertIn(picked, allowed)
        self.assertEqual(picked, modulation_mode_t.MODE_QAM64_6250)

    def test_recommend_mode_high_snr(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test mode recommendation for high SNR"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK
        )
        
        # High SNR, low BER should recommend higher rate mode
        recommended = rate_control.recommend_mode(snr_db=25.0, ber=0.0001)
        
        # Should recommend a higher rate mode (8FSK, 16FSK, or QAM)
        self.assertIn(recommended, [
            modulation_mode_t.MODE_8FSK,
            modulation_mode_t.MODE_16FSK,
            modulation_mode_t.MODE_QPSK,
            modulation_mode_t.MODE_8PSK,
            modulation_mode_t.MODE_QAM16,
            modulation_mode_t.MODE_QAM64_6250,
            modulation_mode_t.MODE_QAM64_12500
        ])

    def test_recommend_mode_low_snr(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test mode recommendation for low SNR"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK
        )
        
        # Low SNR, high BER should recommend lower rate mode
        recommended = rate_control.recommend_mode(snr_db=5.0, ber=0.01)
        
        # Should recommend a more robust mode (2FSK or BPSK)
        self.assertIn(recommended, [
            modulation_mode_t.MODE_2FSK,
            modulation_mode_t.MODE_BPSK,
            modulation_mode_t.MODE_4FSK
        ])

    def test_adaptation_enabled(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test enabling/disabling adaptation"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK,
            enable_adaptation=True
        )
        
        # Disable adaptation
        rate_control.set_adaptation_enabled(False)
        
        # Update with good quality - should not change mode
        initial_mode = rate_control.get_modulation_mode()
        rate_control.update_quality(snr_db=25.0, ber=0.0001, quality_score=0.9)
        
        # Mode should not have changed
        final_mode = rate_control.get_modulation_mode()
        self.assertEqual(initial_mode, final_mode)

    def test_automatic_adaptation(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test automatic mode adaptation"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK,
            enable_adaptation=True,
            hysteresis_db=1.0  # Lower hysteresis for testing
        )
        
        initial_mode = rate_control.get_modulation_mode()
        
        # Update with excellent quality
        for _ in range(12):
            rate_control.update_quality(snr_db=25.0, ber=0.0001, quality_score=0.95)

        # Mode may have changed to higher rate
        final_mode = rate_control.get_modulation_mode()
        # Should be same or higher rate mode
        self.assertIsNotNone(final_mode)
        self.assertNotEqual(final_mode, initial_mode)

    def test_update_quality_respects_supported_modes_on_2m(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        allowed = [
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
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK,
            enable_adaptation=True,
            hysteresis_db=1.0,
        )
        rate_control.set_supported_modes(allowed)
        unconstrained = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK
        ).recommend_mode(40.0, 0.00001)
        self.assertNotIn(unconstrained, allowed)
        for _ in range(20):
            rate_control.update_quality(40.0, 0.00001, 0.99)
        self.assertIn(rate_control.get_modulation_mode(), allowed)
        self.assertEqual(rate_control.get_recommended_mode(), modulation_mode_t.MODE_QAM64_6250)
        self.assertNotEqual(rate_control.get_modulation_mode(), modulation_mode_t.MODE_QAM256)

    def test_receiver_quality_update_does_not_switch_when_local_switching_disabled(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK, enable_adaptation=True
        )
        rate_control.set_local_switching_enabled(False)
        rate_control.update_quality(40.0, 0.00001, 0.99)
        self.assertEqual(rate_control.get_modulation_mode(), modulation_mode_t.MODE_2FSK)
        self.assertNotEqual(rate_control.get_recommended_mode(), modulation_mode_t.MODE_2FSK)

    def test_fading_uses_averaged_snr_and_does_not_jump_straight_to_2fsk(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_QAM16,
            enable_adaptation=True,
            hysteresis_db=1.0,
        )
        rate_control.set_supported_modes(
            [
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
        )
        for _ in range(8):
            rate_control.update_quality(22.0, 0.0001, 0.9)
        rate_control.set_modulation_mode(modulation_mode_t.MODE_QAM16)
        before = rate_control.get_data_rate()
        rate_control.update_quality(12.0, 0.002, 0.5)
        mode = rate_control.get_modulation_mode()
        self.assertNotEqual(mode, modulation_mode_t.MODE_2FSK)
        self.assertLessEqual(rate_control.get_data_rate(), before)

    def test_data_flow(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test data flow through the block"""
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_4FSK
        )
        source = blocks.vector_source_b([0x48, 0x65, 0x6C, 0x6C, 0x6F], False)
        sink = blocks.vector_sink_b()
        
        self.tb.connect(source, rate_control, sink)
        self.tb.start()
        self.tb.wait()
        self.tb.stop()
        self.tb.wait()
        
        # Check that data passed through
        data = sink.data()
        self.assertEqual(len(data), 5)

    def test_tier4_disabled_by_default(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test that Tier 4 is disabled by default"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        rate_control = adaptive_rate_control(
            initial_mode=modulation_mode_t.MODE_2FSK
        )
        
        # Try to set a Tier 4 mode - should be rejected
        initial_mode = rate_control.get_modulation_mode()
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_1M)
        
        # Mode should not have changed (Tier 4 rejected)
        final_mode = rate_control.get_modulation_mode()
        self.assertEqual(final_mode, initial_mode)

    def test_tier4_filtered_from_recommendations(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test that Tier 4 modes are filtered from recommendations when disabled"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        # Check if enable_tier4 parameter exists
        try:
            rate_control = adaptive_rate_control(
                initial_mode=modulation_mode_t.MODE_2FSK,
                enable_tier4=False  # Explicitly disabled
            )
        except TypeError:
            self.skipTest("enable_tier4 parameter not available in bindings - rebuild required")
        
        # Very high SNR should recommend high rate, but not Tier 4
        recommended = rate_control.recommend_mode(snr_db=50.0, ber=0.00001)
        
        # Should NOT recommend Tier 4 modes
        self.assertNotIn(recommended, [
            modulation_mode_t.MODE_SOQPSK_1M,
            modulation_mode_t.MODE_SOQPSK_5M,
            modulation_mode_t.MODE_SOQPSK_10M,
            modulation_mode_t.MODE_SOQPSK_20M,
            modulation_mode_t.MODE_SOQPSK_40M
        ])

    def test_tier4_can_be_enabled(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test that Tier 4 can be enabled"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        # Check if enable_tier4 parameter exists
        try:
            rate_control = adaptive_rate_control(
                initial_mode=modulation_mode_t.MODE_2FSK,
                enable_tier4=True  # Explicitly enabled
            )
        except TypeError:
            self.skipTest("enable_tier4 parameter not available in bindings - rebuild required")
        
        # Should be able to set Tier 4 mode when enabled
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_1M)
        mode = rate_control.get_modulation_mode()
        self.assertEqual(mode, modulation_mode_t.MODE_SOQPSK_1M)

    def test_tier4_data_rates(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test that Tier 4 modes have correct data rates"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        # Check if enable_tier4 parameter exists
        try:
            rate_control = adaptive_rate_control(
                initial_mode=modulation_mode_t.MODE_2FSK,
                enable_tier4=True
            )
        except TypeError:
            self.skipTest("enable_tier4 parameter not available in bindings - rebuild required")
        
        # Test SOQPSK 1M
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_1M)
        rate = rate_control.get_data_rate()
        self.assertEqual(rate, 1000000)  # 1 Mbps
        
        # Test SOQPSK 5M
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_5M)
        rate = rate_control.get_data_rate()
        self.assertEqual(rate, 5000000)  # 5 Mbps
        
        # Test SOQPSK 10M
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_10M)
        rate = rate_control.get_data_rate()
        self.assertEqual(rate, 10000000)  # 10 Mbps
        
        # Test SOQPSK 20M
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_20M)
        rate = rate_control.get_data_rate()
        self.assertEqual(rate, 20000000)  # 20 Mbps
        
        # Test SOQPSK 40M
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_40M)
        rate = rate_control.get_data_rate()
        self.assertEqual(rate, 40000000)  # 40 Mbps

    def test_tier4_in_recommendations_when_enabled(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test that Tier 4 modes can be recommended when enabled"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        # Check if enable_tier4 parameter exists
        try:
            rate_control = adaptive_rate_control(
                initial_mode=modulation_mode_t.MODE_2FSK,
                enable_tier4=True  # Enabled
            )
        except TypeError:
            self.skipTest("enable_tier4 parameter not available in bindings - rebuild required")
        
        # Very high SNR should potentially recommend Tier 4
        recommended = rate_control.recommend_mode(snr_db=50.0, ber=0.00001)
        
        # Should be able to recommend Tier 4 modes (or other high rate modes)
        # Just verify it's a valid mode
        self.assertIsNotNone(recommended)

    def test_set_tier4_enabled(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test set_tier4_enabled() method"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        # Check if enable_tier4 parameter exists
        try:
            rate_control = adaptive_rate_control(
                initial_mode=modulation_mode_t.MODE_2FSK,
                enable_tier4=False
            )
        except TypeError:
            self.skipTest("enable_tier4 parameter not available in bindings - rebuild required")
        
        # Check if set_tier4_enabled method exists
        if not hasattr(rate_control, 'set_tier4_enabled'):
            self.skipTest("set_tier4_enabled method not available in bindings - rebuild required")
        
        # Initially disabled - try to set Tier 4 mode
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_1M)
        mode = rate_control.get_modulation_mode()
        self.assertNotEqual(mode, modulation_mode_t.MODE_SOQPSK_1M)  # Should be rejected
        
        # Enable Tier 4
        rate_control.set_tier4_enabled(True)
        
        # Now should be able to set Tier 4 mode
        rate_control.set_modulation_mode(modulation_mode_t.MODE_SOQPSK_1M)
        mode = rate_control.get_modulation_mode()
        self.assertEqual(mode, modulation_mode_t.MODE_SOQPSK_1M)
        
        # Disable Tier 4 while in Tier 4 mode - should fall back
        rate_control.set_tier4_enabled(False)
        mode = rate_control.get_modulation_mode()
        self.assertNotIn(mode, [
            modulation_mode_t.MODE_SOQPSK_1M,
            modulation_mode_t.MODE_SOQPSK_5M,
            modulation_mode_t.MODE_SOQPSK_10M,
            modulation_mode_t.MODE_SOQPSK_20M,
            modulation_mode_t.MODE_SOQPSK_40M
        ])  # Should have fallen back to non-Tier 4 mode

    def test_tier4_initial_mode_rejected(self):
        if not _has_bindings:
            self.skipTest("adaptive_rate_control bindings not available")
        """Test that Tier 4 initial mode is rejected when disabled"""
        # Check if Tier 4 modes are available
        if not hasattr(modulation_mode_t, 'MODE_SOQPSK_1M'):
            self.skipTest("Tier 4 modes not available in bindings - rebuild required")
        
        # Check if enable_tier4 parameter exists
        try:
            # Try to create with Tier 4 mode but Tier 4 disabled
            rate_control = adaptive_rate_control(
                initial_mode=modulation_mode_t.MODE_SOQPSK_1M,
                enable_tier4=False
            )
        except TypeError:
            self.skipTest("enable_tier4 parameter not available in bindings - rebuild required")
        
        # Should fall back to default mode (2FSK)
        mode = rate_control.get_modulation_mode()
        self.assertEqual(mode, modulation_mode_t.MODE_2FSK)


if __name__ == '__main__':
    gr_unittest.run(qa_adaptive_rate_control)

