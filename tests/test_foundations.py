"""Independent arithmetic and hand-off checks from the first inputs to later audits."""
import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import io
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_alpha as alpha
import audit_book_pseudosinglet as book
import audit_book_wz as wz
import audit_initial_masses as initial
import audit_eta_prime as prime
import audit_slope_intervals as inv
import heim_extended as ext


class OriginalComparison(unittest.TestCase):
    def test_signed_convention_both_directions(self):
        for direction in (1, -1):
            delta, percent, units = initial.residuals(D(100+direction), D(100), D("0.5"))
            self.assertEqual(list(map(D, (delta, percent, units))),
                             [direction, direction, 2*direction])
        with self.assertRaises(ValueError):
            initial.residuals(D(1), D(1), D(0))

    def test_all_residuals_as_rationals(self):
        rows = list(csv.DictReader(io.StringIO(initial.render())))
        self.assertEqual(len(rows), 13)
        for row in rows:
            with self.subTest(row=row["locator"]):
                h, r, u = [F(row[k]) for k in ("heim_value_mev", "modern_value_mev",
                                               "modern_uncertainty_mev")]
                self.assertEqual(F(row["heim_minus_reference_mev"]), h-r)
                self.assertEqual(F(row["relative_error_percent"]), round((h-r)*100/r, 12))
                units = F(row["difference_over_reference_uncertainty"])
                self.assertEqual(units, round((h-r)/u, 10))
        self.assertEqual(initial.OUTPUT.read_text("utf-8"), initial.render())

    def test_sensitive_rows(self):
        rows = initial.read(initial.OUTPUT)
        self.assertEqual(D(rows[0]["difference_over_reference_uncertainty"]), D("27995.6875"))
        self.assertEqual(D(rows[5]["heim_minus_reference_mev"]), D("-0.00252570458918"))
        self.assertEqual([r["symbol"] for r in rows if D(r["heim_minus_reference_mev"]) < 0],
                         ["e", "mu", "p", "n"])

    def test_addendum_matches_typescript_and_detects_one_digit(self):
        rows = initial.read(initial.TRANSCRIPT)
        self.assertEqual(len(initial.check_ground(rows)), 16)
        rows[0]["mass_mev"] = "0.51100344"
        with self.assertRaises(ValueError):
            initial.check_ground(rows)

    def test_independent_book_candidates(self):
        table = [(r["symbol"], int(r["locator"].split("=")[1]), D(r["mass_mev"]))
                 for r in initial.read(initial.TRANSCRIPT) if r["symbol"] in ("W", "Z")]
        self.assertEqual(table, [(name[0], n, D(m)) for name, _, _, _, _, n, m, *_ in wz.CASES])


class FormulaHandOff(unittest.TestCase):
    def test_printed_alpha_pairs_by_exact_bounds(self):
        # No Decimal operations, root solver or code from the original interval test.
        printed = json.loads(alpha.INPUTS.read_text("utf-8"))["printed"]
        def interval(s, inverse):
            s = s.replace(",", ".")
            half = F(1, 2*10**len(s.split(".")[1]))
            lo, hi = F(s)-half, F(s)+half
            return (1/hi, 1/lo) if inverse else (lo, hi)
        for year, key in [("1982", "inverse"), ("1989", "alpha"), ("1989", "inverse")]:
            bounds = [interval(printed[year][key+"_"+sign], key == "inverse")
                      for sign in ("plus", "minus")]
            self.assertGreater(sum(lo**2 for lo, _ in bounds), 1)

    def test_eta_index_order_against_defining_fourth_power(self):
        with localcontext() as ctx:
            ctx.prec = 55
            pi = alpha.mathematical_pi()
            for k in range(3):
                for q in range(3):
                    value = alpha.eta_k_q(pi, k=k, q=q)
                    self.assertLess(abs(value**4*(pi**4+(4+k)*q**4)-pi**4), D("1e-49"))
                    self.assertLess(abs(book.eta(q, k, pi)-value), D("1e-49"))
                    self.assertAlmostEqual(ext.eta(q, k), float(value), places=14)
            self.assertNotEqual(ext.eta(1, 2), ext.eta(2, 1))

    def test_additive_charge_outside_plus(self):
        # Subtract the neutral shift at P=Q=0. The comparison cannot see the masses.
        for k, q in [(1, 1), (2, 1), (2, 2)]:
            expected = 4*q*ext.MU*ext.MEV_KG*ext.MINUS
            for sign in (-1, 1):
                observed = ext.shift(k, 0, 0, sign*q)
                self.assertAlmostEqual(observed, expected, places=14)
                self.assertNotAlmostEqual(observed, expected*ext.PLUS, places=8)
        printed = prime.inputs()
        spec = printed["editions"]["H013"]
        charge = 4*D(spec["mu_e31"])*D(spec["MeV_per_1e_minus31_kg"])*D(inv.DATA["alpha_minus"])
        self.assertAlmostEqual(inv.CHARGE, float(charge), places=14)

    def test_two_eta_inputs_and_ten_resonances(self):
        data = prime.inputs()
        self.assertEqual(data["W0"], next(r[6] for r in inv.DATA["ground"] if r[0] == "eta"))
        self.assertEqual(data["N3"], next(r[-1] for r in inv.DATA["coeff"] if r[:2] == [1, 0]))
        rows = json.loads((initial.INPUTS / "wessel_inputs.json").read_text("utf-8"), parse_float=D)
        target = [(n, kb, mass) for k, _, p, q, n, kb, mass, *_ in rows["resonances"]
                  if (k, p, q) == (1, 0, 0)]
        self.assertEqual(sorted(target), sorted((n, kb, D(m)) for _, n, kb, m, _ in data["table_IV_P0"]))
