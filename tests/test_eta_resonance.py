"""Independent checks for the fixed eta branch and standalone visualization."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest

from scripts import audit_eta_resonance as eta, build_eta_visual as visual

# Etappe 55 uses absolute imports between the older scripts.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
try:
    from audit_book_wz import evaluate
finally:
    sys.path.pop(0)


class EtaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = eta.calculate()
        cls.main = cls.report["profiles"]["printed_inverses"]
        cls.rows = {x["N"]: x for x in cls.main["states"]}
        cls.checks = {x["N"]: x for x in cls.main["checks"]}

    def test_precision_and_snapshot(self):
        self.assertEqual(self.report, eta.calculate(90))
        self.assertEqual(self.report, json.loads(eta.OUTPUT.read_text(encoding="utf-8")))

    def test_ground_and_two_fixed_orders(self):
        for N, n, m in [(0, [18, 22, 17, 16], 59093), (6, [21, 30, 29, 1], 103027),
                        (373, [33, 42, 24, -1], 475302)]:
            row = self.rows[N]
            self.assertEqual((row["n"], row["m"]), (n, m))
            self.assertGreater(min(row["beta_107a"]), 0)
            self.assertGreater(D(row["residual_108"]), 0)

    def test_cancellation_and_range(self):
        p = dict(eta.parameters())["printed_inverses"]
        self.assertEqual(eta.select(1, p)["f"], p["a"]/3)
        self.assertEqual(eta.select(2, p)["f"], p["a"]/2)
        for n in (-1, 2489, 0.5, True):
            with self.assertRaises(ValueError):
                eta.select(n, p)

    def test_all_printed_rows_against_general_solver(self):
        with localcontext() as ctx:
            ctx.prec = 70
            pi = eta.book.coupling.mathematical_pi()
            for name, p in eta.parameters():
                for row in self.report["profiles"][name]["states"]:
                    test = evaluate(pi, D(1).exp(), (1+D(5).sqrt())/2, p["alpha"], p["beta"],
                                    0, 0, 0, row["N"], D(1), D(0))
                    self.assertEqual(test["integers"], row["x"])
                    self.assertEqual(test["mass_MeV"], 4*row["m"])
                    self.assertEqual(test["phi"], 0)
                    self.assertEqual(test["beta_107a"], row["beta_107a"])

    def test_sum_of_powers_and_floor(self):
        for row in self.rows.values():
            a, b, c, d = row["x"]
            self.assertEqual(a**3+b**2+c, int(D(row["W1"])))
            self.assertEqual(d, min(c, int(D(row["W5"]))))
            self.assertEqual(row["G"], [sum(j**(3-i) for j in range(1, x+1))
                                        for i, x in enumerate(row["x"])])

    def test_printed_multiplicity_and_marks(self):
        checks = self.main["checks"][1:]
        self.assertEqual((len(checks), len(self.rows)-1), (35, 34))
        self.assertEqual(sum(r["mark"] == "*" for r in checks), 8)
        self.assertEqual([r["mark"] for r in checks if r["N"] == 6], ["", "*"])

    def test_spacing_options_and_exception(self):
        reference = json.loads(eta.spacing.OUTPUT.read_text(encoding="utf-8"))
        for key in ("half", "full"):
            rows = reference[key+"_unit"]["families"]["eta"]["rows"]
            self.assertEqual([(r["N"], r["possible_m"]) for r in rows],
                             [(r["N"], r[key]["possible_m"]) for r in self.main["checks"][1:]])
        self.assertEqual([n for n, r in self.checks.items() if not r["half"]["compatible"]], [813])
        self.assertEqual(self.main["summary"]["full"], 35)

    def test_common_scale_with_exact_rationals(self):
        def interval(n, half_steps):
            r = self.checks[n]
            v = r["printed_MeV"]
            radius = F(half_steps, 2*10**len(v.split(".")[1]))
            return [(F(v)+s*radius)/(4*r["m"]) for s in (-1, 1)]
        self.assertGreater(interval(6, 1)[0], interval(373, 1)[1])
        self.assertLess(max(interval(n, 2)[0] for n in self.rows),
                        min(interval(n, 2)[1] for n in self.rows))

    def test_profiles_and_fixed_scales(self):
        direct = self.report["profiles"]["printed_direct"]
        self.assertEqual(self.main["checks"], direct["checks"])
        self.assertEqual([r["x"] for r in self.main["states"]], [r["x"] for r in direct["states"]])
        solved = self.report["profiles"]["equation_105"]
        self.assertEqual([r["m"] for r in solved["states"] if r["N"] in (6, 373)], [103026, 103026, 475303])
        self.assertEqual(solved["summary"]["half"], 9)
        self.assertEqual([self.main["summary"][k] for k in ("book", "eta_ground")], [0, 23])

    def test_bandwidth_warnings_are_retained(self):
        summary = self.main["summary"]
        self.assertEqual(len(summary["negative_bandwidth_N"]), 14)
        self.assertEqual(len(summary["zero_minimum_N"]), 5)
        self.assertEqual(self.rows[21]["beta_107a"][0], -6515)

    def test_limit_is_separate_from_last_order(self):
        r = self.main["limit"]
        self.assertEqual(r["N_floor"], 2488)
        self.assertLess(D(r["last"]["W1"]), D(r["target"]))
        self.assertLess(D(r["target"]), D(r["next_W1"]))
        self.assertEqual(r["top"]["x"], [61, 87, 122, 122])
        self.assertEqual(r["m_gap"], 6494)
        self.assertTrue(r["maximum_check"]["half"]["compatible"])
        self.assertFalse(r["maximum_check"]["eta_ground"]["in_half_unit"])


class VisualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = visual.payload()

    def test_entire_slider_matches_integer_sums(self):
        self.assertEqual(len(self.data["series"]), 2489)
        for a, b, c, d, m, w, raw in self.data["series"]:
            self.assertEqual(4*m, eta.book.structure((a, b, c, d), (1, F(2, 3), 2)))
            self.assertEqual(a**3+b*b+c, int(w))
            self.assertEqual(d, min(c, int(raw)))
        self.assertEqual(len(self.data["ground"]), 25)

    def test_standalone_html(self):
        html = visual.render(self.data)
        self.assertEqual(html, visual.OUTPUT.read_text(encoding="utf-8"))
        self.assertNotIn("/*HEIM_DATA*/", html)
        self.assertNotRegex(html, r"(?i)\b(?:src|href)\s*=|\bfetch\(")
        self.assertEqual(html.count("<script>"), 1)
        self.assertEqual(html.count("</script>"), 1)
