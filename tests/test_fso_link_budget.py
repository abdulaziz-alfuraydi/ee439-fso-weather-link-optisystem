import math
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from fso_link_budget import (  # noqa: E402
    SCENARIOS,
    evaluate_scenario,
    geometrical_loss_db,
)


class TestFSOLinkBudget(unittest.TestCase):
    def test_all_four_optisystem_scenarios_match_theory(self):
        self.assertEqual(len(SCENARIOS), 4)
        results = [evaluate_scenario(sc) for sc in SCENARIOS]
        for r in results:
            self.assertLessEqual(r["abs_err_db"], 0.01, f"Theory/OptiSystem mismatch on {r['scenario']}")

        self.assertEqual(results[0]["status"], "PASS")
        self.assertEqual(results[1]["status"], "PASS")
        self.assertEqual(results[2]["status"], "FAIL")
        self.assertEqual(results[3]["status"], "PASS")

    def test_aperture_doubling_and_fog_rescue_margin(self):
        l_15cm = geometrical_loss_db(0.15, 0.05, 2e-3, 1.0)
        l_30cm = geometrical_loss_db(0.30, 0.05, 2e-3, 1.0)
        aperture_gain_db = l_15cm - l_30cm
        # Doubling receiver diameter quadruples capture area -> 10*log10(4) = 20*log10(2) = 6.0206 dB
        self.assertAlmostEqual(aperture_gain_db, 20.0 * math.log10(2.0), places=4)
        # +4.00 dB TX boost + 6.02 dB aperture gain = +10.02 dB engineered fog rescue margin
        tx_boost_db = SCENARIOS[3].p_tx_post_mzm_dbm - SCENARIOS[2].p_tx_post_mzm_dbm
        self.assertAlmostEqual(tx_boost_db + aperture_gain_db, 10.0206, places=3)

    def test_geometrical_loss_zero_when_aperture_exceeds_beam(self):
        self.assertEqual(geometrical_loss_db(3.0, 0.05, 2e-3, 1.0), 0.0)


if __name__ == "__main__":
    unittest.main()
