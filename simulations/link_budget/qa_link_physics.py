#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Regression checks for the link-budget physics used by run_link_sim.py."""

import math
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import run_link_sim as sim


class LinkPhysicsTests(unittest.TestCase):
    def test_station_height_is_300_m(self):
        self.assertEqual(sim.PARAMS["station_height_m"], 300.0)
        fade = sim.p526_knife_edge_db(145.0, 100.0, 300.0, 300.0)
        self.assertEqual(fade, 0.0)

    def test_p838_near_half_db_per_km_at_10p4_ghz_20_mm_h(self):
        gamma = sim.p838_specific_attenuation_db_per_km(10.4, 20.0)
        self.assertGreater(gamma, 0.3)
        self.assertLess(gamma, 0.8)
        full = gamma * 100.0
        effective = sim.p838_rain_db(10.4, 100.0, 20.0)
        self.assertLess(effective, full / 2.0)

    def test_p530_margin_is_not_required_to_change_snr_math(self):
        margin = sim.p530_multipath_fade_db(10.4, 100.0)
        self.assertGreater(margin, 0.0)

    def test_p372_rural_fam_at_145_mhz(self):
        fam = sim.p372_rural_fam_db(145.0)
        expect = 67.2 - 27.7 * math.log10(145.0)
        self.assertAlmostEqual(fam, expect, places=6)
        self.assertLess(fam, 20.0)
        n0 = sim.p372_noise_density_dbm_hz(145.0, 6.0)
        self.assertGreater(n0, -174.0)
        self.assertLess(n0, -160.0)

    def test_sample_snr_falls_with_sample_rate(self):
        cn0 = 80.0
        low = sim.sample_snr_db(cn0, 19200.0)
        high = sim.sample_snr_db(cn0, 192000.0)
        self.assertAlmostEqual(low - high, 10.0, places=5)

    def test_handheld_pair_budgets_match(self):
        sim.setup_paths()
        links = {row["name"]: row for row in sim.build_links()}
        self.assertIn("HHSTA-2m-4km", links)
        self.assertNotIn("STA-2m-4km", links)
        hh = dict(links["HHSTA-2m-4km"])
        sta = dict(hh)
        sta["g_tx"], sta["g_rx"] = hh["g_rx"], hh["g_tx"]
        sta["h_tx_m"], sta["h_rx_m"] = hh["h_rx_m"], hh["h_tx_m"]
        a = sim.hop_budget(hh)
        b = sim.hop_budget(sta)
        self.assertAlmostEqual(a["cn0_dbhz"], b["cn0_dbhz"], places=4)

    def test_p1812_is_used_for_handheld_links(self):
        sim.setup_paths()
        link = [row for row in sim.build_links() if row["name"] == "HHSTA-2m-4km"][0]
        budget = sim.hop_budget(link)
        joined = " ".join(budget["notes"])
        self.assertIn("P.1812-8 via Py1812", joined)
        self.assertNotIn("FSPL plus 6 dB", joined)

    def test_control_payload_keeps_crc_at_the_end(self):
        data = [1, 2, 3, 0xAA, 0xBB]
        payload = sim.pack_control_payload(5, data)
        self.assertEqual(len(payload), 64)
        cmd, recovered = sim.unpack_control_payload(payload)
        self.assertEqual(cmd, 5)
        self.assertEqual(recovered, data)
        self.assertEqual(recovered[-2:], [0xAA, 0xBB])
        naive = bytes([5] + data) + bytes(64 - 6)
        self.assertEqual(list(naive[-2:]), [0, 0])

    def test_reverse_hop_swaps_ends(self):
        hop = {
            "name": "HHSTA-2m-4km",
            "g_tx": -3.0,
            "g_rx": 0.0,
            "h_tx_m": 1.5,
            "h_rx_m": 300.0,
        }
        rev = sim.reverse_hop(hop)
        self.assertEqual(rev["g_tx"], 0.0)
        self.assertEqual(rev["g_rx"], -3.0)
        self.assertEqual(rev["h_tx_m"], 300.0)
        self.assertEqual(rev["h_rx_m"], 1.5)

    def test_weather_sample_snr_uses_mode_sample_rate(self):
        cn0 = 90.73
        two_fsk = sim.sample_snr_db(cn0, 1200.0 * 16.0)
        qam = sim.sample_snr_db(cn0, 12500.0 * 16.0)
        self.assertGreater(two_fsk, qam)
        self.assertAlmostEqual(two_fsk - qam, 10.0 * math.log10(12500.0 / 1200.0), places=5)

    def test_ber_estimator_aligns_long_delay(self):
        rng = __import__("numpy").random.default_rng(7)
        tx = [int(x) for x in rng.integers(0, 2, size=8000)]
        delay = 2687
        rx = [0] * delay + tx[:-40]
        ber = sim.estimate_ber(tx, rx)
        self.assertLess(ber, 0.01)
        other = [int(x) for x in rng.integers(0, 2, size=8000)]
        mismatched = sim.estimate_ber(tx, other)
        self.assertGreater(mismatched, 0.4)


if __name__ == "__main__":
    unittest.main()
