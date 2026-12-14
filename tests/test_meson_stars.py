"""Independent print-position, fractional and high-precision checks of Etappe 63."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
import unittest

from scripts import audit_meson_stars as stars, build_eta_visual as visual


class MesonStarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = stars.calculate()
        cls.pairs = cls.report["pairs"]
        cls.rows, cls.controls = stars.tables()

    def test_snapshot_and_display(self):
        self.assertEqual(self.report, json.loads(stars.OUTPUT.read_text(encoding="utf-8")))
        self.assertEqual(visual.payload()["stars"], self.report)

    def test_all_six_lists_in_print_order(self):
        self.assertEqual(list(self.rows), ["eta", "mu-", "K0", "K+", "pi0", "pi+-"])
        self.assertEqual([len(r) for r in self.rows.values()], [35, 1, 12, 12, 11, 14])
        self.assertEqual([v["stars"] for v in self.report["families"].values()], [8, 0, 4, 4, 2, 0])
        self.assertEqual([v["kappa"] for v in self.report["families"].values()], [0, 1, 1, 1, 0, 0])
        self.assertEqual(self.report["other_runs"], [])
        self.assertEqual([p["orders"] for p in self.pairs],
                         [[6, 9], [287, 266], [355, 356], [813, 814], [22, 23], [29, 30],
                          [23, 24], [116, 117], [598, 599]])
        self.assertEqual([p["positions"] for p in self.pairs],
                         [[3, 4], [23, 24], [28, 29], [31, 32], [2, 3], [5, 6], [4, 5], [10, 11], [9, 10]])

    def test_order_six_used_twice_with_different_marks(self):
        self.assertEqual(self.rows["eta"][1:4],
                         [[6, "956.8302", ""], [6, "956.8302", "*"], [9, "981.0233", "*"]])
        self.assertEqual([r["positions"] for r in self.report["historical"][:2]], [[2], [3, 4]])
        self.assertEqual(self.pairs[0]["mean_MeV"], "968.92675")
        self.assertEqual(self.pairs[0]["mean_interval_MeV"], ["968.926700", "968.926800"])

    def test_runs_are_maximal_and_ignore_named_unmarked_terms(self):
        items = [[i, "1.0", m] for i, m in enumerate(["*", "", "*", "*", "*", "D+", "*"])]
        self.assertEqual([[n for n, _ in g] for g in stars.runs(items)], [[1], [3, 4, 5], [7]])

    def test_midpoints_and_half_units(self):
        self.assertEqual([D(p["mean_MeV"]) for p in self.pairs],
                         list(map(D, ("968.92675", "3556.4785", "4158.367", "9460.6545",
                                      "1350.6635", "1424.3805", "1425.2795", "2010.248", "4159.6075"))))
        for p in self.pairs+[dict(terms_MeV=["0.11", "1.120"], **stars.midpoint("0.11", "1.120"))]:
            a, b = map(D, p["terms_MeV"])
            delta = sum(D(10)**t.as_tuple().exponent for t in (a, b))/4
            self.assertEqual(list(map(D, p["mean_interval_MeV"])), [(a+b)/2-delta, (a+b)/2+delta])
        with self.assertRaises(ValueError):
            stars.decimal(F(1, 3), 5)

    def test_historical_bands_include_or_exclude_whole_print_ranges(self):
        refs = self.report["historical"]
        self.assertEqual([r["terms"] for r in refs],
                         [["below"], ["below", "above"], ["below", "above"],
                          ["inside", "inside"], ["inside", "above"]])
        self.assertEqual([r.get("mean") for r in refs], [None, "below", "above", "inside", "inside"])
        for r, p, (lo, hi) in zip(refs[1:], self.pairs[:4],
                                  [(971, 979), ("3555.2", "3556.4"), (4139, 4179), (9446, 9466)], strict=True):
            left, right = map(F, p["mean_interval_MeV"])
            if r["mean"] == "inside":
                self.assertTrue(F(lo) <= left < right <= F(hi))
                self.assertIn("inside", r["terms"])
            else:
                self.assertTrue(right < F(lo) or left > F(hi))
        self.assertEqual(stars.control([[1], "test", "1", "0.1", 1, 1], ["1.1"])["terms"], ["partial"])

    def test_even_fine_orders_match_old_grid(self):
        for name, params in stars.structure.profiles():
            if name in stars.PROFILES:
                for n, _, _ in self.rows["eta"]:
                    W = stars.structure.total(params, n)
                    fine = stars.fine_target(params, 2*n)
                    self.assertTrue(fine.lo <= W.hi and W.lo <= fine.hi)
                    self.assertEqual(stars.boundary.bracket(W)[0::2], stars.boundary.bracket(fine)[0::2])
        for order in (-1, 0, 1, 2, 3, 5.0, False):
            with self.assertRaises(ValueError):
                stars.fine_target((0, 0, 0), order)

    def test_decimal_half_orders_via_old_expression(self):
        with localcontext() as ctx:
            ctx.prec = 72
            for key, params in stars.eta.parameters():
                for p in self.pairs[:4]:
                    mid = p["grid"][key]
                    case = mid["center"]
                    half = D(sum(p["orders"]))/2
                    W = params["W"]*(1+params["a"]*half/(half+2)+params["b"]*(half*(half-2)).sqrt())
                    self.assertTrue(D(case["W1"][0]) < W < D(case["W1"][1]))
                    u = max(i for i in range(50) if i**3 <= W)
                    v = int((W-u**3).sqrt())
                    w = int(W-u**3-v*v)
                    d = min(w, int(-3*(W-int(W)).ln()))
                    self.assertEqual(case["x"], [u, v, w, d])
                    m = sum(sum(i**j for i in range(1, x+1)) for x, j in zip(case["x"], (3, 2, 1, 0)))
                    self.assertEqual(case["m"], m)
                    E = m*D("548.8072")/59093
                    self.assertTrue(D(mid["center_energy_MeV"][0]) < E < D(mid["center_energy_MeV"][1]))
                    self.assertGreater(abs(E-D(p["mean_MeV"])), D(".049"))
                    self.assertFalse(mid["overlaps_print_mean"])
                    self.assertNotEqual(mid["twice_m_minus_endpoints"], 0)

    def test_first_pair_fails_bandwidth(self):
        case = self.pairs[0]["grid"]["printed_inverses"]
        self.assertEqual(case["even_orders"], [12, 18])
        self.assertEqual(case["center"]["order"], 15)
        self.assertEqual(case["center"]["x"], [24, 38, 52, 0])
        self.assertEqual(case["center"]["beta"][0], 24**3-sum(i*i for i in range(39)))
        self.assertEqual(case["center"]["beta"][0], -5195)
        self.assertTrue(all("grid" not in p for p in self.pairs[4:]))
