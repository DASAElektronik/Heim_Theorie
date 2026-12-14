"""Independent sums, Decimal exponential brackets and print checks for the eta boundary."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
import unittest

from scripts import audit_eta_107a as audit, build_eta_visual as visual


def all_triples():
    """Enumerate by direct sums. W < 46^3 for every resonance in the three profiles."""
    for u in range(46):
        g1 = sum(i**3 for i in range(1, u+1))
        v = g2 = 0
        while g2 <= u**3:
            w = g3 = 0
            while g3 <= v*v:
                yield u**3+v*v+w, g1+g2+g3, w, g2 < u**3 and g3 < v*v
                w += 1
                g3 += w
            v += 1
            g2 += v*v


class EtaBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit.calculate()
        cls.profiles = cls.report["profiles"]
        cls.main = cls.profiles["printed_inverses"]["cases"]
        cls.old = json.loads(audit.eta.OUTPUT.read_text(encoding="utf-8"))["profiles"]

    def test_snapshot_and_interactive_data(self):
        self.assertEqual(self.report, json.loads(audit.OUTPUT.read_text(encoding="utf-8")))
        data = visual.payload()
        self.assertEqual(data["eta107a"], self.main)
        self.assertEqual(data["stepKeV"], self.report["step_keV"][0])
        self.assertEqual([r["N"] for r in self.main], [9, 36, 130, 307, 317])
        self.assertEqual([r["N"] for r in self.main if r["mark"]], [9])

    def test_reset_is_a_shifted_occupation(self):
        self.assertEqual(audit.reset([30, 17, 4, 4]), [30, 17, 5, 0])
        after = audit.eta.structure([30, 17, 5, 0])
        self.assertEqual(after["n"][2:], [3, -1])
        for bad in ([2, 2, 1, 0], [2, 2, 1, 2], [2, 2, -1, -1], [1, 1, True, 1]):
            with self.assertRaises(ValueError):
                audit.reset(bad)

    def test_increment_by_direct_sums(self):
        for w in range(128):
            old = sum(range(1, w+1))+w
            new = sum(range(1, w+2))
            self.assertEqual(new-old, 1)
        for row in self.main:
            old, new = row["selected"], row["reset"]["after"]
            self.assertEqual(new["m"]-old["m"], 1)
            self.assertEqual(row["reset"]["change_m"], 1)
            self.assertEqual(old["beta"][-1], 0)
            self.assertGreater(min(new["beta"]), 0)
            self.assertTrue(new["delta_ordered"])
            for state in (old, new):
                m = sum(sum(i**power for i in range(1, count+1))
                        for count, power in zip(state["x"], (3, 2, 1, 0), strict=True))
                self.assertEqual(state["m"], m)

    def test_empty_zones_have_no_dynamic_precursor(self):
        for row in self.main:
            old, d = row["selected"], row["reset"]["precursor_d"]
            if row["N"] in (36, 307):
                self.assertIsNone(d)
                self.assertFalse(old["delta_ordered"])
                self.assertEqual(old["x"][2:], [0, 0])
            else:
                self.assertTrue(old["delta_ordered"])
                self.assertGreaterEqual(d, 0)
                precursor = audit.eta.structure(old["x"][:3]+[d])
                self.assertEqual(precursor["beta_107a"][-1], 1)
                self.assertEqual(precursor["m"]+2, row["reset"]["after"]["m"])

    def test_print_intervals_with_independent_endpoints(self):
        step = F("548.8072")*1000/59093
        lo, hi = map(F, self.report["step_keV"])
        self.assertTrue(lo <= step <= hi)
        for row in self.main:
            E = F(row["printed_MeV"])
            m = row["selected"]["m"]
            for key, width in audit.WIDTHS:
                dg = F(width, 20000)
                dt = F(width, 20000 if row["N"] == 9 else 2000)
                low, high = (F("548.8072")-dg)/59093, (F("548.8072")+dg)/59093
                self.assertTrue((m-1)*high < E-dt <= m*high)
                self.assertTrue(m*low <= E+dt < (m+1)*low)
                self.assertTrue(row["selected"]["compatible"][key])
                self.assertFalse(row["reset"]["after"]["compatible"][key])
                self.assertEqual(row["energy_indices"][key], [m])

    def test_108_residual_is_larger_after_reset(self):
        with localcontext() as ctx:
            ctx.prec = 65
            for profile in self.profiles.values():
                for row in profile["cases"]:
                    if row["reset"] is None:
                        continue
                    a, b = row["selected"], row["reset"]["after"]
                    w, d = a["x"][2:]
                    self.assertEqual(w, d)
                    self.assertGreater((-D(w)/3).exp(), D(row["R"][1]))
                    change = 2-(-D(w)/3).exp()
                    lo, hi = map(D, row["reset"]["change_lhs_108"])
                    self.assertTrue(lo <= change <= hi)
                    self.assertTrue(0 < D(a["residual_108"][0]) < 1 < D(b["residual_108"][0]) < 2)

    def test_all_exponential_brackets_by_decimal(self):
        with localcontext() as ctx:
            ctx.prec = 80
            for name, params in audit.eta.parameters():
                cert = self.profiles[name]["exact_108"]
                self.assertEqual(len(cert["bracket_d"]), 34)
                errors = {}
                for key, d in cert["bracket_d"].items():
                    W = params["W"]*(1+audit.eta.excitation(int(key), params))
                    R = W-int(W)
                    lo, hi = (-D(d+1)/3).exp(), (-D(d)/3).exp()
                    self.assertTrue(0 < lo < R < hi <= 1)
                    self.assertEqual(int(-3*R.ln()), d)
                    errors[int(key)] = min(hi-R, R-lo)
                self.assertEqual(min(errors, key=errors.get), cert["smallest_bound_N"])
                self.assertTrue(D("0.0004") < D(cert["absolute_lower_bound"]) <= min(errors.values()))

    def test_unresolved_bracket_fails_closed(self):
        for box in (audit.I.point(4), audit.I(4, 5), 4+audit.FACTOR):
            with self.assertRaises(ArithmeticError):
                audit.bracket(box)

    def test_joint_counts_by_direct_fourth_zone_enumeration(self):
        triples = list(all_triples())
        for name, profile in self.profiles.items():
            previous = self.old[name]
            states = {r["N"]: r for r in previous["states"][1:]}
            checks = {r["N"]: r for r in previous["checks"][1:]}
            floors = {n: int(D(row["W1"])) for n, row in states.items()}
            self.assertLess(max(floors.values()), 46**3)
            targets = set(floors.values())
            weak, strict = Counter(), Counter()
            for base, m, w, admissible in triples:
                if base in targets:
                    for d in range(w+1):
                        weak[base, m+d] += 1
                        if admissible and d < w:
                            strict[base, m+d] += 1
            for width in ("half", "full"):
                for kind, counts in [("weak", weak), ("strict", strict)]:
                    result = {n: sum(counts[base, m] for m in checks[n][width]["possible_m"])
                              for n, base in floors.items()}
                    self.assertEqual(sorted(n for n, count in result.items() if count),
                                     profile["admitted_joint_N"][width][kind])
                    for r in profile["cases"]:
                        self.assertEqual(result[r["N"]], r["joint"][width][kind])

    def test_strict_scope_and_other_couplings(self):
        for name, result in self.profiles.items():
            solved = name == "equation_105"
            for counts in result["admitted_joint_N"].values():
                self.assertEqual((len(counts["weak"]), len(counts["strict"])), (19, 14) if solved else (20, 15))
                self.assertEqual(sorted(set(counts["weak"])-set(counts["strict"])),
                                 [9, 36, 130, 307, 880 if solved else 317])
            self.assertEqual(result["cases"][-1]["reset"] is None, solved)
        self.assertEqual(self.profiles["equation_105"]["cases"][-1]["selected"]["x"], [35, 30, 5, 0])
