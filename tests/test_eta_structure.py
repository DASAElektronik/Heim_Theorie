"""Independent enumeration for the relaxed eta structure test."""
from fractions import Fraction as F
import json
import unittest

from scripts import audit_eta_structure as audit, build_eta_visual as visual


def enumerate_zones():
    """Direct integer sums, no inverse triangular function or prefix formulas.

    Every tabulated W1 < 46^3, every tested m < sum(j^3, j=1..46).
    The last c sum grows beyond b^2. The fourth zone can run from 0 to c.
    """
    for a in range(46):
        first = sum(j**3 for j in range(1, a+1))
        second = b = 0
        while second <= a**3:
            third = c = 0
            while third <= b*b:
                yield (a, b, c), first+second+third, a**3+b*b+c
                c += 1
                third += c
            b += 1
            second += b*b


class StructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit.calculate()
        cls.profiles = cls.report["profiles"]
        cls.main = cls.profiles["printed_inverses"]
        cls.by_order = {row["N"]: row for row in cls.main["rows"]}
        cls.zones = list(enumerate_zones())

    def test_snapshot_and_order_scope(self):
        self.assertEqual(self.report, json.loads(audit.OUTPUT.read_text(encoding="utf-8")))
        self.assertEqual(len(self.main["rows"]), 36)  # includes the ground state
        self.assertEqual(len(self.by_order), 35)

    def test_expanded_integer_envelope_all_profiles(self):
        floors = {v for _, _, v in self.zones}
        for profile in self.profiles.values():
            for row in profile["rows"]:
                lo, hi = map(F, row["W1"])
                self.assertLess(hi, 46**3)
                # All these intervals lie strictly between two consecutive integers.
                self.assertTrue(int(lo) < lo <= hi < int(lo)+1)
                if int(lo) in floors:
                    self.assertIsNone(row["excluded_gap"])
                else:
                    l = max(f for f in floors if f < int(lo))+1
                    h = min([46**3]+[f for f in floors if f > int(hi)])
                    self.assertEqual(row["excluded_gap"], [l, h])

    def test_all_energy_counts_by_explicit_fourth_zone(self):
        targets = {v["m"] for row in self.main["rows"] for v in row["energy_candidates"]}
        self.assertLess(max(targets), sum(j**3 for j in range(1, 47)))
        seen = {m: [] for m in targets}
        for (a, b, c), base, W in self.zones:
            for d in range(c+1):
                if base+d in targets:
                    strict = (sum(j*j for j in range(b+1)) < a**3 and sum(range(c+1)) < b*b and d < c)
                    seen[base+d].append((strict, W))
        for profile in self.profiles.values():
            for row in profile["rows"]:
                for item in row["energy_candidates"]:
                    candidates = seen[item["m"]]
                    self.assertEqual(item["weak"], len(candidates))
                    self.assertEqual(item["strict"], sum(s for s, w in candidates))
                    self.assertEqual(item["weak_and_relaxed_W1"],
                                     sum(w == int(F(row["W1"][0])) for s, w in candidates))

    def test_eta_21_simple_bounds(self):
        row = self.by_order[21]
        self.assertEqual(row["excluded_gap"], [16900, 17576])
        self.assertEqual(list(audit.prefixes(25))[-1], (35, 49))
        self.assertLessEqual(sum(j*j for j in range(36)), 25**3)
        self.assertGreater(sum(j*j for j in range(37)), 25**3)
        self.assertLess(F("17271.28770"), F(row["W1"][0]))
        self.assertGreater(F("17271.28771"), F(row["W1"][1]))
        self.assertEqual(row["energy_candidates"], [
            dict(m=128849, weak=1, strict=1, weak_and_relaxed_W1=0)])

    def test_eta_62_exclusion_even_with_no_excitation_equation(self):
        top = self.report["mass_gap_62"]
        self.assertEqual(top["upper_x"], [27, 38, 53, 53])
        self.assertEqual(top["excluded_m_gap"], [163387, 164836])
        self.assertEqual(max(m+x[2] for x, m, _ in self.zones if x[0] <= 27), 163387)
        self.assertEqual(min(m for x, m, _ in self.zones if x[0] >= 28), 164836)
        self.assertEqual(self.by_order[62]["energy_candidates"][0]["weak"], 0)

    def test_half_and_full_unit_distance(self):
        for width, name in [(1, "half"), (2, "full")]:
            bounds = self.report["mass_gap_62"]["post_hoc_print_bounds"][name]
            self.assertEqual(bounds["possible_m"], [163536])
            tol, base_tol = F(width, 2000), F(width, 20000)
            short = F("1518.788")-tol-(F("548.8072")+base_tol)*163387/59093
            excess = (F("548.8072")-base_tol)*164836/59093-F("1518.788")-tol
            self.assertTrue(F("1.38") < short < excess)
            for value, key in [(short, "shortfall_MeV"), (excess, "excess_MeV")]:
                lo, hi = map(F, bounds[key])
                self.assertTrue(lo <= value <= hi)

    def test_no_promotion_of_boundary_or_empty_energy_set(self):
        self.assertEqual(self.by_order[813]["energy_candidates"], [])
        self.assertIsNone(self.by_order[317]["excluded_gap"])
        self.assertEqual(self.by_order[317]["energy_candidates"][0]["strict"], 0)
        self.assertEqual(len(self.main["not_excluded_joint_N"]), 20)
        self.assertEqual(len(self.profiles["equation_105"]["not_excluded_joint_N"]), 19)
        self.assertNotIn(317, self.profiles["equation_105"]["not_excluded_joint_N"])

    def test_gap_endpoints_remain_in_relaxation(self):
        for end in (16900, 17576):
            self.assertIsNone(audit.envelope(audit.I.point(end))["excluded_gap"])
        self.assertEqual(audit.envelope(audit.I(16901, 17575))["excluded_gap"], [16900, 17576])

    def test_archive_ordinary_branch_and_positive_epsilon(self):
        h = self.report["historical"]
        self.assertNotEqual(h["H015"]["W1"], h["H010"]["W1"])
        for r in h.values():
            self.assertEqual(r["x"], [25, 40, 46, 2])
            self.assertEqual(r["beta2"], -6515)
            self.assertFalse(r["W4_above_one"])
            self.assertTrue(F("0.369") < F(r["W4"][0]) < F(r["W4"][1]) < F("0.370"))
            self.assertEqual(r["excluded_gap"], [16900, 17576])

    def test_html_contains_only_verified_gaps(self):
        data = visual.payload()
        expected = data["summary"]["negative_bandwidth_N"]
        self.assertEqual(len(expected), 14)
        for profile in self.profiles.values():
            self.assertEqual(profile["excluded_W1_N"], expected)
        self.assertEqual(sorted(map(int, data["gaps"])), expected)
        self.assertEqual(data["massGap"], self.report["mass_gap_62"])
