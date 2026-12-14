"""Fixed tests for the two different questions in stages 77-78."""
from decimal import Decimal as D
import unittest

from scripts import audit_resonance_scale as sc


class ResonanceScale(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = sc.calculate()
        cls.profiles = cls.s["profiles"]
        cls.result = cls.profiles[sc.TRANSFER]

    def test_baseline_against_stage_75(self):
        old = sc.read("eta_product_results.json")["manuscripts"]["delta"]["rows"]
        for saved, row in zip(old, self.s["delta"], strict=True):
            self.assertEqual((row["N"], row["x"]), (saved["N"], saved["x"]))
            self.assertLess(abs(saved["mass"]-row["base_MeV"]), D("1e-10"))
            self.assertLess(abs(saved["kb"]-row["kb"]), D("1e-10"))
        self.assertEqual([r["target_MeV"] for r in self.s["delta"] if r["N"] in (134, 137)],
                         [D("1949.3571"), D("1965.2695")])

    def test_only_one_exclusion_allows_common_rounding(self):
        cases = self.s["leave_one_out"]
        self.assertEqual(len({r["N"] for r in cases}), 12)
        match, = [r for r in cases if r["interval"]]
        self.assertEqual(match["N"], 302)
        lo, hi = match["interval"]
        self.assertTrue(lo < match["scale"] < hi)
        self.assertEqual(self.result["delta"]["hits"], [11, 11])
        self.assertEqual(match["possible"], ["2422.5385", "2422.5386"])
        self.assertEqual(match["one_digit"], ["2422.5386"])
        self.assertEqual(round(match["error_eV"], 3), D("19964.855"))
        r, = [r for r in self.s["delta"] if r["N"] == 302]
        self.assertEqual(r["target_MeV"], D("2422.5186"))
        self.assertEqual(round((r["base_MeV"]-r["target_MeV"])*1000, 6), D("16.681388"))

    def test_profiles_and_independent_ground(self):
        self.assertEqual(len(self.profiles), 11)
        for k, v in self.profiles.items():
            if k != sc.TRANSFER:
                self.assertEqual(v["delta"]["hits"][0], 0)
        self.assertEqual(round(self.profiles["H013_FF"]["step_keV"], 11), D("9.28718038997"))
        self.assertEqual(round(self.profiles["H014_ground"]["step_keV"], 11), D("9.28718311881"))
        self.assertEqual(self.profiles["H014_ground"]["eta"]["hits"], [3, 9])

    def test_rounding_limits(self):
        ranges = self.s["print_bounds_keV"]
        low, high = self.s["delta_step_keV"]
        self.assertTrue(ranges["H013"][1] < ranges["H014"][0] < low < high < ranges["H014"][1])
        conversion = self.s["sensitivity"]["conversion"]
        self.assertFalse(conversion["H013"]["overlaps"])
        self.assertTrue(conversion["H014"]["overlaps"])
        h = conversion["H014"]
        self.assertTrue(h["required_U"][0] < h["printed_U"][1] < h["required_U"][1])

    def test_eta_conflict_and_reverse_comparison(self):
        self.assertEqual(self.result["eta"]["hits"], [9, 10])
        self.assertGreater(*self.s["eta_limits_keV"])
        eta = {r["N"]: r for r in self.s["eta"]}
        self.assertGreater((eta[323]["target_MeV"]-sc.HALF)/eta[323]["energy"],
                           (eta[342]["target_MeV"]+sc.HALF)/eta[342]["energy"])
        for group, score, misses in [("eta", self.result["eta"], [342]),
                                     ("delta", self.s["delta_from_eta"], [129, 211, 302])]:
            pairs = zip(self.s[group], score["errors_eV"], strict=True)
            self.assertEqual([r["N"] for r, err in pairs if abs(err) > 50], misses)

    def test_neutral_grid(self):
        rows = [r for g in self.s["mesons"].values() if g["q"] == 0 for r in g["rows"]]
        self.assertEqual(len(rows), 13)
        self.assertTrue(all(r["multiple"] == r["nearest"] for r in rows))
        self.assertEqual(sc.shift(1, 1, 0, 0), D("-1.15773470"))
        self.assertEqual(sc.shift(1, 2, 0, 0), D("4.63093880"))

    def test_two_zone_selections(self):
        for family, fixed, forward in [("KAPPA_0", 3, 3), ("pi_0", 9, 1), ("pi_+-", 9, 2)]:
            self.assertEqual(self.result[family]["fixed"]["hits"], [fixed, fixed])
            self.assertEqual(self.result[family]["forward"]["hits"], [forward, forward])
        self.assertEqual(self.s["sensitivity"]["first_difference"],
                         dict(same=6, u=0, v=0, w=5, d=11, failed=0))
        for g in self.s["mesons"].values():
            for r in g["rows"]:
                x = sc.forward(r["N"], g["W"], g["a"], g["inverse_b"], g["q"])
                self.assertEqual(x, r["fixed"]["x"])

    def test_edge_cases(self):
        edges = self.s["sensitivity"]["outside_at_either_edge"]
        self.assertEqual([r["N"] for v in edges.values() for r in v], [161, 215, 165])
        lo, hi = edges["KAPPA_0"][0]["range_eV"]
        self.assertTrue(99 < lo < 100 < hi < 119)
        self.assertIsNone(sc.forward(1, D(8), D(0), D(0), 0))

    def test_joint_count_and_non_solution(self):
        rows = [dict(target_MeV=D(1), target_kb=2, forward=s) for s in
                [None, dict(kb=3, energy=D(1)), dict(kb=D("2.5"), energy=D("1.00005")),
                 dict(kb=2, energy=D("0.99990"))]]
        result = sc.score(rows, (D(1), D(0)), 0, "forward")
        self.assertEqual(result["hits"], [1, 2])
        self.assertEqual(result["errors_eV"], [None, 0, 50, -100])

    def test_precision_and_stored_result(self):
        result = sc.render()
        self.assertEqual(result, sc.render(75))
        self.assertEqual(result, sc.OUT.read_text("utf-8"))
