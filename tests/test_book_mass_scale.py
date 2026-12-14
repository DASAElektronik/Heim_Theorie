"""Independent reductions and regression checks for the fixed 1996 book profile."""
import json
import unittest
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from xml.etree import ElementTree

from scripts import audit_book_mass_scale as audit, plot_book_mass_scale as plot


class BookMassScaleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit.load_table()
        cls.report = audit.calculate()
        cls.rows = {r["id"]: r for r in cls.report["rows"]}

    def test_population_and_offsets(self):
        self.assertEqual(len(self.rows), 25)
        self.assertEqual([r[0] for r in self.data["rows"] if len(r[2]) > 1], ["pi+-"])
        self.assertEqual(sum(r["k"] == 2 for r in self.rows.values()), 17)
        self.assertEqual(audit.offsets(1), (3, 3, 2, 1))
        self.assertEqual(audit.offsets(2), (24, 31, 34, 15))
        self.assertEqual(self.rows["Delta++"]["x"], [26, 32, 39, 16])
        self.assertEqual(self.rows["o--"]["q"], 2)

    def test_zone_sums_without_polynomial_expansion(self):
        # (98e) as four sums, testing all signs of the original n_j.
        for row in self.data["rows"]:
            x = self.rows[row[0]]["x"]
            sums = [sum(j**p for j in range(1, count+1)) for count, p in zip(x, (3, 2, 1, 0))]
            coeff = F(7, 5), F(11, 6), F(19, 3)
            pieces = audit.split(row[3], audit.offsets(self.rows[row[0]]["k"]), coeff)
            self.assertEqual(sum(pieces), coeff[0]*4*sums[0]+coeff[1]*6*sums[1]+coeff[2]*2*sums[2]+4*sums[3])

    def test_reductions_and_no_energy_input_to_W(self):
        with localcontext() as ctx:
            ctx.prec = 60
            pi = audit.coupling.mathematical_pi()
            args = pi, *map(D, audit.INVERSES)
            v = audit.prev.book_terms(*args)
            for row in self.data["rows"]:
                direct = audit.evaluate(row, *args)
                self.assertEqual(direct, audit.evaluate([*row[:-1], None], *args))
                if row[0] in ("e0", "e-"):
                    expected = v["neutral" if row[0] == "e0" else "charged"]
                    self.assertLess(abs(v["plus"]*direct["W"]-expected), D("1e-49"))
            self.assertEqual(D(self.rows["eta"]["phi"]), 0)
            self.assertEqual(D(self.rows["eta"]["W"]), 236372)

    def test_all_coupling_corners_within_outer_bounds(self):
        with localcontext() as ctx:
            ctx.prec = 60
            pi = audit.coupling.mathematical_pi()
            for row in self.data["rows"]:
                lo, hi = audit.diagnose(row, pi)["W_bounds"]
                for a, b in product(*map(audit.bounds, audit.INVERSES)):
                    w = audit.evaluate(row, pi, a, b)["W"]
                    self.assertTrue(lo <= w <= hi, row[0])

    def test_all_four_profiles_and_common_intersection(self):
        scale = self.report["scale"]
        profiles = scale["profiles"]
        self.assertEqual({k: p["central_matches"] for k, p in profiles.items()},
                         {"book": 0, "gamma_only": 22, "U_only": 0, "GINIT_product": 11})
        self.assertEqual(profiles["gamma_only"]["central_misses"], ["e0", "e-", "p"])
        for c in ("fixed_c", "from_eps_mu"):
            self.assertEqual(profiles["gamma_only"][c]["separate_matches"], 25)
            self.assertFalse(any(p[c]["common_overlap"] for p in profiles.values()))
            self.assertTrue(scale["required_from_eta"][c]["gamma_literal_in_range"])
            self.assertFalse(scale["required_from_eta"][c]["U_literal_in_range"])
        for mode in ("S_outer", "S_central_W"):
            by_group = scale["intersections"]
            self.assertIsNone(by_group["all"][mode]["common_MeV"])
            self.assertIsNone(by_group["k1"][mode]["common_MeV"])
            self.assertIsNotNone(by_group["k2"][mode]["common_MeV"])

    def test_scale_invariance_and_speed_dependence(self):
        with localcontext() as ctx:
            ctx.prec = 60
            pi = audit.coupling.mathematical_pi()
            g = D(audit.anchor.TOKENS["gamma"])
            hbar = D(audit.anchor.TOKENS["h"])/(2*pi)
            c = D(299792458)
            U = D("5.609545e29")
            def energy(gamma, speed, conversion):
                return audit.anchor.mass_scale(gamma, hbar, speed, D(1), pi)*conversion
            base = energy(g, c, U)
            self.assertLess(abs(energy(64*g, c, 2*U)/base-1), D("1e-50"))
            self.assertLess(abs(energy(g, 4*c, U)/base-D(".5")), D("1e-50"))
            self.assertLess(abs(energy(g, 4*c, 16*U)/base-8), D("1e-50"))

    def test_exact_field_free_intersection(self):
        result = self.report["neutral"]
        self.assertEqual([r["integer"] for r in result["rows"]], [236372, 216, 58128])
        lo, hi = map(F, result["exact_common_MeV"])
        self.assertEqual(lo, (F("0.50688325")-F("0.0053756755"))/216)
        self.assertEqual(hi, F("548.80725")/236372)
        self.assertLess(lo, hi)

    def test_rational_certificate_does_not_use_neutrino_table(self):
        result = self.report["rational_followup"]
        limit = F(result["strict_phi_upper"])
        upper = F("548.80725")*10**6/236372*(216+limit)
        gap = F("506883.25")-upper
        self.assertEqual(gap, F(result["strict_gap_eV"]))
        self.assertGreater(gap, F("0.035"))
        f = audit.field_coefficients()
        self.assertLess(f["C"][1]+2*f["Bv"][1], limit)
        self.assertTrue(f["C"][0]+2*f["Bv"][0] < F(self.rows["e0"]["phi"]) < limit)

    def test_relative_and_absolute_fields(self):
        result = self.report["rational_followup"]
        fields = result["fields"]
        self.assertEqual({k for k, v in fields.items() if v["overlap"]}, {"R", "beta"})
        self.assertTrue(fields["mu"]["relative_overlap"])
        self.assertTrue(fields["pi0"]["relative_overlap"])
        self.assertFalse(fields["pi0_118b"]["relative_overlap"])
        self.assertGreater(D(result["necessary_SC_from_111_eV"][0]), D(result["SC_from_eta_eV"][1]))

    def test_symmetric_full_digit_diagnostic_is_separate(self):
        wide = self.report["post_hoc_full_last_unit"]
        self.assertEqual(wide["central_matches"]["gamma_only"], 25)
        self.assertEqual(wide["central_matches"]["book"], 0)
        self.assertTrue(wide["SC_separated"])
        self.assertLess(D(wide["SC_max_eV"]), D(wide["SC_required_min_eV"]))
        self.assertEqual(self.report["scale"]["profiles"]["gamma_only"]["central_matches"], 22)

    def test_precision_and_artifacts(self):
        self.assertEqual(self.report, audit.calculate(90))
        self.assertEqual(self.report, json.loads(audit.OUTPUT.read_text(encoding="utf-8")))
        svg = plot.render(self.report)
        self.assertEqual(svg, plot.TARGET.read_text(encoding="utf-8"))
        self.assertEqual(len(ElementTree.fromstring(svg).findall(".//{*}circle")), 22)


if __name__ == "__main__":
    unittest.main()
