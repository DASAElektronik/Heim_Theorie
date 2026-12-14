from decimal import Decimal as D, localcontext
from fractions import Fraction
import json
import math
import unittest

from scripts import audit_eta_prime as audit


class EtaPrimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit.inputs()
        cls.report = audit.calculate()
        cls.editions = cls.report["editions"]

    def test_reproducibility(self):
        self.assertEqual(self.report, audit.calculate(90))
        self.assertEqual(self.report, json.loads(audit.OUTPUT.read_text(encoding="utf-8")))
        self.assertEqual(self.report["target_N"], 144)

    def test_letter_and_mathcad(self):
        for entry in self.editions.values():
            formula = entry["profiles"]["formula"]
            self.assertLess(abs(D(formula["parameters"]["N3"])-D(self.data["S010"]["N3_formula"])),
                            D("2e-15"))
            self.assertEqual(formula["ground"]["nmps"], [18, 22, 17, 1])
            self.assertTrue(entry["profiles"]["table_N3"]["ground_matches_table_I"])
        path = self.editions["H014"]["profiles"]["table_N3"]
        for key, printed in self.data["S011"].items():
            value = path["ground"]["MeV"] if key == "eta_MeV" else path["parameters"][key]
            self.assertEqual(D(value).quantize(D(printed)), D(printed))

    def test_forward_paths(self):
        for ed, expected in {
            "H013": [(14, 17, "957.133996868"), (3, 28, "956.839621218"), (3, 28, "956.838665398")],
            "H014": [(15, 16, "957.144272240"), (3, 28, "956.840609096"), (3, 28, "956.839871838")],
        }.items():
            for mode, (d, kb, mass) in zip(audit.MODES, expected, strict=True):
                path = self.editions[ed]["profiles"][mode]
                r = path["nearby"][-1]
                self.assertEqual(r["x"], [24, 33, 32 if mode == "formula" else 31, d])
                self.assertEqual(r["floor_K_B"], kb)
                self.assertEqual(D(r["MeV"]).quantize(D("1e-9")), D(mass))
                self.assertTrue(r["passes_9"])
                self.assertGreater(D(r["residual_11"]), 0)
                c = next(c for c in path["checks"] if c["N"] == 144)
                self.assertFalse(c["mass_match"])
                self.assertEqual(c["KB_match"], mode != "formula")

    def test_selection_and_unexpanded_mass(self):
        # Independent sign-change loops and separate G, S, F terms instead of shifted powers.
        for entry in self.editions.values():
            for path in entry["profiles"].values():
                par = path["parameters"]
                n3, w0, b = (float(par[key]) for key in ("N3", "W0", "b"))
                for r in path["checks"]:
                    rest = w0*(1+r["N"]*b)
                    u = v = w = d = 0
                    while (u+1)**3 <= rest:
                        u += 1
                    rest -= u**3
                    while (v+1)**2 <= rest:
                        v += 1
                    rest -= v**2
                    while (w+1)*n3/2 <= rest:
                        w += 1
                    rest -= n3*w/2
                    while math.exp(-(d+1)/3) >= rest:
                        d += 1
                    n, m, p, sig = u-3, v-3, w-2, d-1
                    self.assertAlmostEqual((n3*(p+2)-2)/2-sig, float(r["K_B"]), places=10)
                    G = 144+3*(2*9+9+1)*2/3+6*n3+4
                    S = (n*(n+1))**2+m*(2*m*m+3*m+1)*2/3+p*(p+1)*n3+4*sig
                    F = 6*n*(1+3*(n+3+3*n)+2*(n*n+9))+12*m*(m+4)+4*p*n3
                    self.assertAlmostEqual((G+S+F)*float(par["unit_MeV"]), float(r["MeV"]), places=9)

    def test_table_and_emphasis(self):
        for entry in self.editions.values():
            path = entry["profiles"]["table_N3"]
            checks = path["checks"]
            self.assertEqual([c["N"] for c in checks if not c["KB_match"]], [170, 342])
            self.assertEqual([c["N"] for c in checks if c["below_peak"]], [144, 170, 253, 255])
            self.assertEqual(path["mark_matches"], dict(drops_previous=9, below_peak=10, below_peak_9=6))
            before, peak, eta = path["nearby"]
            self.assertEqual(D(peak["margins"]["9c"]), -867)
            self.assertLess(D(before["MeV"]), D(eta["MeV"]))
            self.assertLess(D(eta["MeV"]), D(peak["MeV"]))
            self.assertEqual(sum(map(D, eta["terms"])), 4*103028)

    def test_visual_trace(self):
        from scripts import build_eta_visual as visual
        panel = visual.prime_panel()
        for edition, entry in self.editions.items():
            for mode, source in entry["profiles"].items():
                trace = panel[edition][mode]
                self.assertEqual(trace["x"], source["nearby"][-1]["x"])
                self.assertEqual(trace["target"]["N"], 144)
                self.assertEqual(trace["target"]["peak_N"], 143)
                self.assertEqual(trace["target"]["peak_9_N"], 142)
                self.assertEqual([r["passes_9"] for r in trace["points"]], [True, False, True])
                self.assertLess(D(source["nearby"][1]["margins"]["9c"]), 0)

    def test_rounding_is_conditional(self):
        self.assertFalse(self.editions["H013"]["sensitivity"]["overlap"])
        self.assertTrue(self.editions["H014"]["sensitivity"]["overlap"])
        for entry in self.editions.values():
            lo, hi = map(D, entry["sensitivity"]["required_alpha_plus"])
            computed = D(entry["profiles"]["formula"]["parameters"]["alpha_plus"])
            self.assertFalse(lo <= computed <= hi)
            self.assertLess(D(self.data["alpha_plus"]), lo)

    def test_step_intersection(self):
        half, whole = self.report["step_half"], self.report["step_whole"]
        self.assertFalse(half["overlap"])
        self.assertTrue(whole["overlap"])
        self.assertEqual((half["lower_N"], half["upper_N"]), (323, 342))
        self.assertEqual(Fraction(half["lo_MeV"]), Fraction("1517.86015")/163436)
        self.assertEqual(Fraction(half["hi_MeV"]), Fraction("1664.01255")/179173)
        self.assertEqual(half["multiples"], whole["multiples"])

    def test_conditional_last_zone(self):
        diag = self.report["zone_diagnostic"]
        self.assertEqual((diag["lower_N"], diag["upper_N"]), (153, 170))
        with localcontext() as ctx:
            ctx.prec = 60
            par = audit.parameters(self.data, "H014", "table_N3")
            lo, hi = D(diag["lower_open"]), D(diag["upper_closed"])
            self.assertLess(lo, hi)
            self.assertLess(hi, par["b"])
            for r in diag["rows"]:
                self.assertEqual(r["required_d"]-r["d"], D(r["step_difference"]))
                check = audit.state(r["N"], dict(par, b=(lo+hi)/2), "H014")
                self.assertEqual(check["x"][-1], r["required_d"])


if __name__ == "__main__":
    unittest.main()
