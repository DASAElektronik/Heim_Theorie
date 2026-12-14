"""Independent witnesses for the early stages and comparisons with the older paths."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from math import pi
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_early_foundations as new
import audit_alpha as alpha
import audit_charge_averaging as charge
import audit_energy_kinematics as energy
import audit_exponential_context as radial
import audit_extended_lifetimes as life
import audit_lorentz_meaning as lorentz
import audit_wave_closure as wave


def saved(stem):
    return json.loads((new.OUT.parent / (stem+".json")).read_text("utf-8"))


class Enclosures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = new.calculate()

    def inside(self, value, bounds):
        lo, hi = map(F, bounds)
        self.assertLessEqual(lo, F(value))
        self.assertLessEqual(F(value), hi)

    def test_machin_pi_and_root_enclosure(self):
        value = new.pi_interval()
        with localcontext() as ctx:
            ctx.prec = 100
            self.inside(alpha.mathematical_pi(), (value.lo, value.hi))
        root = new.box(2).root()
        self.assertTrue(root.lo**2 < 2 < root.hi**2)
        self.assertLess(value.hi-value.lo, F(1, 10**65))
        with self.assertRaises(ZeroDivisionError):
            1/new.Box(F(-1), F(1))

    def test_bisection_branches(self):
        for r, x, y in [(F(12, 25), F(3, 5), F(4, 5)), (F(60, 169), F(5, 13), F(12, 13))]:
            for bound, exact in zip(new.branches(new.box(r)), [x, y], strict=True):
                self.inside(exact, (bound.lo, bound.hi))
        for root in new.branches(new.box("0.5")):
            self.assertTrue(root.lo**2 <= F(1, 2) <= root.hi**2)

    def test_all_eight_earlier_alpha_profiles(self):
        earlier = {(r["model"], r["pi_profile"]): r for r in saved("alpha_audit_results")["models"]}
        self.assertEqual(len(earlier), 8)
        for r in self.data["alpha"]["models"]:
            old = earlier.pop((r["model"], r["pi_profile"]))
            for key in ("inverse_plus", "inverse_minus"):
                self.inside(old[key], r[key])
            self.assertTrue(r["misses_printed"])
        self.assertFalse(earlier)

    def test_all_five_direct_print_comparisons(self):
        a = self.data["alpha"]
        intervals = list(a["square_sum_excess_ppm"].values()) + list(a["reciprocal_product_minus_one"].values())
        self.assertEqual(len(intervals), 5)
        for low, high in intervals:
            self.assertTrue(0 < F(low) < F(high))

    def test_29a_and_charge_mean(self):
        with localcontext() as ctx:
            ctx.prec = 80
            p = alpha.mathematical_pi()
            eta = alpha.eta_k_q(p, k=0, q=1)
            mean = charge.energy_mean_ratio(eta, D("0.5"))
            result = charge.inverse_alpha_prime(p, mean)
            self.inside(result, self.data["alpha"]["models"][0]["inverse_prime"])
            self.assertEqual(round(result, 3), D("137.038"))

    def test_bounds_agree_with_the_early_calculation(self):
        old = saved("configuration_selection_diagnostics")
        self.inside(old["asymptotic_u_D"], self.data["limit_D"])
        for row in old["bounds"]:
            now = self.data["selection"][row["q"]-1]
            for key in ("B", "D"):
                self.inside(row["u_"+key], now[key])
        self.assertEqual([r["max_B"] for r in self.data["selection"]], [2, 1, 1]+[0]*9)
        self.assertEqual(self.data["selection"][1]["max_D"], 8)
        self.assertTrue(F(self.data["selection"][1]["B"][1]) < 2)
        self.assertTrue(all(F(r["gap"][0]) > 0 for r in self.data["selection"]))

    def test_tail_certificates_and_distant_charges(self):
        certificate = self.data["tail"]
        self.assertLess(F(certificate["aB_upper"]), 1)
        self.assertGreater(F(certificate["aD_lower"])**4, F(9, 4))
        for q in (5, 100, 10000, 10**8):
            row = new.selection(new.pi_interval(), q)
            self.assertEqual(row["max_B"], 0)
            self.assertGreaterEqual(row["max_D"], 5)
        with self.assertRaises(ValueError):
            new.selection(new.pi_interval(), 0)

    def test_rounding_is_half_up_and_intervals_must_decide(self):
        self.assertEqual(new.round8(new.box("0.996278085")), "0.99627809")
        with self.assertRaises(ArithmeticError):
            new.round8(new.printed("1.234567890") + new.printed("0.00000"))

    def test_theta_from_eight_places_with_independent_decimal_roots(self):
        from decimal import ROUND_HALF_UP
        with localcontext() as ctx:
            ctx.prec = 70
            def r(x):
                return x.quantize(D("1e-8"), rounding=ROUND_HALF_UP)
            rows = self.data["rounding"]
            eta = {(row["q"], row["k"]): D(row["printed"]) for row in rows if row["quantity"] == "eta"}
            for row in rows:
                if row["quantity"] == "theta":
                    x = eta[row["q"], row["k"]]
                    self.assertEqual(1+5*x+2*r(x.sqrt()), D(row["printed"]))
                    self.assertNotEqual(row["printed"], row["final_only"])
                    self.assertEqual(row["printed"], row["eta_and_root"])
            a = next(row for row in rows if row["quantity"] == "inverse_alpha_prime")
            self.assertEqual(a["eta_and_root"], "137.03803013")
            self.assertEqual(a["final_only"], "137.03803001")
            self.assertEqual(a["eta_only"], "137.03803010")

    def test_transfer_includes_the_failed_mass_factor(self):
        rows = self.data["rounding"]
        self.assertEqual(len(rows), 17)
        self.assertEqual([sum(row[key] == row["printed"] for row in rows)
                          for key in ["final_only", "eta_only", "eta_and_root"]], [10, 12, 16])
        misses = [row for row in rows if row["eta_and_root"] != row["printed"]]
        self.assertEqual([m["quantity"] for m in misses], ["mass_alpha_plus"])
        self.assertEqual((misses[0]["printed"], misses[0]["eta_and_root"]),
                         ("0.01832211", "0.01832213"))

    def test_stored_data(self):
        self.assertEqual(self.data, saved("early_foundations"))


class BoundaryCases(unittest.TestCase):
    def test_literal_matrix_and_kinetic_energy(self):
        b = F(3, 5)
        matrix = lorentz.source_literal_block(b)
        for i, row in enumerate(matrix):
            for j, other in enumerate(matrix):
                self.assertEqual(sum(a*c for a, c in zip(row, other)), F(17, 8) if i == j else 0)
        ratios = energy.kinematic_ratios(D("0.6"))
        self.assertEqual(ratios["source_pc_over_m0c2"], D("0.75"))
        self.assertEqual(ratios["kinetic_T_over_m0c2"], D("0.25"))
        self.assertEqual(ratios["source_pc_over_kinetic_T"], D(3))

    def test_phase_speed_and_mode_are_separate_inputs(self):
        beta = D("0.6")
        self.assertEqual(wave.wave_ratios(beta, D(1), n=1)["K_pc"], D("0.48"))
        self.assertEqual(wave.wave_ratios(beta, D(1), n=2)["K_pc"], D("0.96"))
        self.assertEqual(wave.same_wave_pc_branch(D("0.8"), n=1)["beta"], beta)
        self.assertEqual(wave.correction_family(D(1), D("0.1"), D(2), D("0.5"))["K"],
                         wave.correction_family(D(1), D("0.1"), D(1), D(1))["K"])

    def test_radial_stationarity_without_decay(self):
        # Direct derivative of w*(w^2-2bw+1)^(-5/11) up to a positive factor.
        for w in (F(11, 5), F(5)):
            self.assertEqual(11*(w*w-2*F(3, 5)*w+1)-10*w*(w-F(3, 5)), 0)
            with localcontext() as ctx:
                ctx.prec = 60
                result = radial.profile(D(1), D(10)/11, D("0.6"), (D(w.numerator)/w.denominator).ln())
                self.assertLess(abs(result["logarithmic_slope"]), D("1e-57"))
                self.assertFalse(result["decays_at_infinity"])

    def test_eta22_changes_only_the_middle_charge_in_b55(self):
        # Evaluate an isolated coefficient by a unit change, never as a physical model.
        original = life.eq.eta
        H, B = life.eq.constants(2)
        def term(q):
            return life.b_terms(2, 3, 3, 0, 0, q, 0.75)[1]
        baseline = [term(q) for q in range(3)]
        with patch.object(life.eq, "eta", lambda q, k: original(q, k)+int((q, k) == (2, 2))):
            change = [term(q)-baseline[q] for q in range(3)]
        self.assertEqual(change[0], 0)
        self.assertAlmostEqual(change[1], -5*H**2*pi*B/6, places=9)
        self.assertEqual(change[2], 0)
