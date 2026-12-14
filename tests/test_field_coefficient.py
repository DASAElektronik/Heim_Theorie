"""Independent identities, input roles and endpoint checks for Etappe 58."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
import unittest

from scripts import audit_field_coefficient as audit
from scripts import audit_neutral_spacing as spacing


class FieldCoefficientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit.calculate()
        cls.mass = cls.report["eliminated_Av"]

    def test_exact_ratio_identity(self):
        for delta in (F(1, 3), F(5, 7), F(-3, 5)):
            S, L, J = F(22, 7), F(5), F(3, 11)
            T = S*J*delta**2
            V = T+S*L*delta
            self.assertEqual((V-T)**2*J, S*L**2*T)

    def test_ratio_certificate_and_sensitivity(self):
        cases = self.report["cases"]
        narrow = cases["half_unit"]["free_r"]
        self.assertTrue(narrow["disjoint"])
        self.assertTrue(narrow["gap_above_00013_eV"])
        self.assertFalse(cases["full_unit"]["free_r"]["disjoint"])
        self.assertGreater(D(narrow["required_T_eV"][0]), D("4.006636"))

    def test_all_coupling_sources_fail_separately(self):
        for result in self.report["cases"].values():
            self.assertFalse(result["with_97"]["overlap"])
            self.assertGreater(D(result["with_97"]["needed"][0]), D("1.000033"))
            self.assertEqual(len(result["couplings"]), 3)
            for pair in result["couplings"].values():
                self.assertFalse(pair["overlap"])
                self.assertGreater(D(pair["minimum_shortfall_eV"]), D("0.037"))

    def test_two_electron_reductions_and_eta(self):
        rows = {r["id"]: r for r in self.mass["rows"]}
        self.assertEqual(D(rows["eta"]["t"]), 0)
        self.assertEqual(D(rows["eta"]["slope"]), 236372)
        self.assertEqual(D(rows["e0"]["slope"]), 216)
        for name in ("e0", "e-"):
            self.assertEqual(D(rows[name]["t"]), 1)
        self.assertEqual({name for name, row in rows.items()
                          if D(row["max_shift_in_half_units"]) > D(".034")}, {"e0", "e-"})

    def test_robust_rectangle_by_direct_reinsertion(self):
        with localcontext() as ctx:
            ctx.prec = 60
            data = audit.book.load_table()
            args = audit.book.coupling.mathematical_pi(), *map(D, audit.book.INVERSES)
            v = audit.prev.book_terms(*args)
            # Strictly interior points, avoiding stored endpoint display rounding.
            for S in (D("2321.794619"), D("2321.794671")):
                for V in (D("5375.6745"), D("5375.6755")):
                    factor = (V/S-2*v["Bv"])/(v["spin"]-2*v["Bv"])
                    for row in data["rows"]:
                        w = audit.book.evaluate(row, *args)
                        predicted = S*(w["polynomial"]+w["tail"]+(w["phi"]-w["tail"])*factor)
                        lo, hi = audit.box(row[-1], 10**6)
                        self.assertTrue(lo <= F(predicted) <= hi, row[0])
        self.assertEqual((self.mass["lower_by"], self.mass["upper_by"]), ("p", "eta"))
        self.assertEqual(self.mass["endpoint_checks"], 50)

    def test_controls_not_used_to_set_scale(self):
        results = self.mass["field_controls"]
        self.assertEqual({k for k, r in results.items() if not r["overlap"]}, {"P", "pi0_118b"})
        self.assertTrue(all(results[k]["contained"] for k in ("mu", "pi0", "beta", "R")))

    def test_precision_and_snapshot(self):
        self.assertEqual(self.report, audit.calculate(90))
        self.assertEqual(self.report, json.loads(audit.OUTPUT.read_text(encoding="utf-8")))


class NeutralSpacingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = spacing.calculate()
        cls.half = cls.result["half_unit"]
        cls.full = cls.result["full_unit"]

    def test_table_population_and_duplicates(self):
        fam = self.half["families"]
        self.assertEqual([len(fam[k]["rows"]) for k in spacing.FAMILIES], [35, 12, 11])
        self.assertEqual([r["mark"] for r in fam["eta"]["rows"] if r["N"] == 6], ["", "*"])
        self.assertEqual(self.full["unstarred_followup"]["count"], 44)
        self.assertTrue(all(fam[k]["Z"]["linked_to_ground"] for k in ("K0", "pi0")))

    def test_shared_ground_value_and_signs(self):
        # At S=1 both lines meet [0,2] separately but their implied origins differ.
        fixed = (F(1), F(1))
        base = ((F(0), F(2)), 0)
        a, b = ((F(4), F(4)), 1), ((F(10), F(10)), 2)
        for x, y in ((a, b), (b, a)):
            self.assertEqual(spacing.shared_base(fixed, *x, [base]), fixed)
            self.assertIsNone(spacing.shared_base(fixed, *x, [base, y]))
        self.assertIsNone(spacing.shared_base(fixed, a[0], b[1], [b]))
        self.assertEqual(spacing.indices((F(4), F(8)), (F(0), F(0)), fixed), [1, 2])

    def test_unstarred_eta_conflict_independent_of_field(self):
        anchor = (F(548807150, 236372), F(548807250, 236372))
        zero = (F(0), F(0))
        self.assertEqual(spacing.indices((F(956830150), F(956830250)), zero, anchor), [103027])
        self.assertEqual(spacing.indices((F(4414213500), F(4414214500)), zero, anchor), [475302])
        self.assertGreater(F(956830150, 4*103027), F(4414214500, 4*475302))
        self.assertEqual(self.half["unstarred_followup"]["shared_base"], [])

    def test_individual_and_joint_tests(self):
        self.assertEqual([self.half["families"][k]["missed_N"] for k in spacing.FAMILIES],
                         [[373, 813], [2], [598, 634]])
        self.assertTrue(all(not f["missed_N"] for f in self.full["families"].values()))
        self.assertEqual(len(self.full["main"]["shared_base"]), 1)
        self.assertFalse(self.full["main"]["linked_and_ground_eV"])
        self.assertTrue(self.full["unstarred_followup"]["linked_and_ground_eV"])

    def test_direct_full_unit_bound(self):
        follow = self.full["starred_pair_followup"]
        low_eta = F(9452463000, 4*1017797)
        gap = 4*447653*low_eta+F("1441.792")-F(4157435000)
        self.assertGreater(gap, 15)
        self.assertEqual(gap, F(follow["exact_gap_eV"]))

    def test_precision_and_snapshot(self):
        self.assertEqual(self.result, spacing.calculate(90))
        self.assertEqual(self.result, json.loads(spacing.OUTPUT.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
