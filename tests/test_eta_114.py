"""Independent decimal comparison and brute force checks of the conditional eta tests."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
import unittest

from scripts import audit_eta_114 as audit, build_eta_visual as visual

book = audit.eta.book


def triples():
    """Successive sums, without using the integer roots in the diagnostic."""
    for u in range(31):
        g1 = sum(j**3 for j in range(1, u+1))
        v = g2 = 0
        while g2 <= u**3:
            w = g3 = 0
            while g3 <= v*v:
                yield u, v, w, g1, g2, g3
                w += 1
                g3 += w
            v += 1
            g2 += v*v


def decimal_weights(pi, q):
    """Use the unreduced H and G products of (98c)."""
    xi = (1+D(5).sqrt())/2
    z = book.coupling.eta_k_q(pi, k=1, q=q)
    d = book.coupling.eta_k_q(pi, k=1, q=1)
    H = (1+z.sqrt())*(xi/z**2)**3*z**3/(3*D(book.INVERSES[0]))
    G = d*(2*xi*z)*((1-z.sqrt())/(1+z.sqrt()))**2/(D(1).exp()*z)
    return (1+z.sqrt())/2, 1/z, 1-q*(H+G)


class Eta114Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit.calculate()
        cls.params = dict(audit.structure.profiles())["printed_inverses"]
        cls.r, cls.Bv, cls.weights = audit.coefficients()

    def test_snapshot_and_data(self):
        self.assertEqual(self.report, json.loads(audit.OUTPUT.read_text(encoding="utf-8")))
        self.assertEqual(self.report["printed_MeV"], {"0": "548.8072", "21": "1196.644", "62": "1518.788"})
        self.assertEqual([x["q"] for x in self.report["charge"]], [0, 1, 2, 3])
        self.assertEqual(visual.payload()["eta114"], self.report)

    def test_field_and_coefficients_via_decimal(self):
        with localcontext() as ctx:
            ctx.prec = 70
            pi = book.coupling.mathematical_pi()
            vals = book.prev.book_terms(pi, *map(D, book.INVERSES))
            for box, value in [(self.r, vals["r"]), (self.Bv, vals["Bv"])]:
                self.assertTrue(box.lo < F(value) < box.hi)
            for q, coeff in self.weights.items():
                for x, y in zip(coeff, decimal_weights(pi, q), strict=True):
                    self.assertTrue(0 < x.lo <= F(y) <= x.hi)

    def test_direct_spin_substitution(self):
        for N in (2, 21, 62, 2488):
            def f(Q):
                return audit.spin_excitation(self.params, N, Q)
            self.assertGreater(f(0).lo, 0)
            self.assertEqual(f(1), audit.I.point(0))
            for Q in (2, 3, 10, 690182):
                self.assertLess(f(Q).hi, 0)
        for N, Q in ((1, 1), (2, -1), (2, True), (2, F(1, 2))):
            with self.assertRaises(ValueError):
                audit.spin_excitation(self.params, N, Q)

    def test_field_lower_bound_crossing(self):
        for key, width, minimum in (("half", 1, 690501), ("full", 2, 690182)):
            Smax = (F("548.8072")+F(width, 20000))/236372
            Emin = F("1518.788")-F(width, 2000)
            needed = Emin/Smax-4*163387
            self.assertLess((minimum-1)*self.Bv.hi, needed)
            self.assertGreater(minimum*self.Bv.lo, needed)
            self.assertEqual(self.report["spin"]["field_only_62"][key]["necessary_Q_at_least"], minimum)

    def test_energy_against_general_mass_equation(self):
        with localcontext() as ctx:
            ctx.prec = 70
            pi = book.coupling.mathematical_pi()
            for q in (0, 1, 2):
                v = book.evaluate(("synthetic", "0000", [q], [24, 35, 51, 52], "0"),
                                  pi, *map(D, book.INVERSES))
                a, b, c = self.weights[q]
                energy = 4*(a*sum(j**3 for j in range(28))+b*sum(j**2 for j in range(39))
                            +c*sum(range(54))+53+q*self.r)
                self.assertTrue(energy.lo <= F(v["W"]) <= energy.hi)

    def test_count_every_fourth_zone_independently(self):
        with localcontext() as ctx:
            ctx.prec = 60
            pi = book.coupling.mathematical_pi()
            ratio = book.prev.book_terms(pi, *map(D, book.INVERSES))["r"]
            params = dict(audit.eta.parameters())["printed_inverses"]
            zones = list(triples())
            for row in self.report["charge"]:
                q = row["q"]
                a, b, c = decimal_weights(pi, q)
                g = 27*a+9*b+2*c+(-D(1)/3).exp()
                for case in row["orders"]:
                    N = case["N"]
                    W = g*params["W"]/(38+(-D(1)/3).exp())*(1+audit.eta.excitation(N, params))
                    self.assertTrue(D(case["W1"][0]) < W < D(case["W1"][1]))
                    target = D(self.report["printed_MeV"][str(N)])
                    # u >= 31 cannot contribute even at the smallest alpha_1.
                    self.assertGreater(a*31**3, W)
                    self.assertGreater(a*sum(j**3 for j in range(32))*D("548.8071")/59093, target+D(".001"))
                    for key, width in audit.WIDTHS:
                        ground = D("548.8072")
                        dt, dg = D(width)/2000, D(width)/20000
                        w_count = energy = joint = 0
                        for u, v, w, g1, g2, g3 in zones:
                            left = a*u**3+b*v*v+c*w
                            good = left <= W <= left+1
                            w_count += good
                            m = a*g1+b*g2+c*g3+q*ratio
                            if m*(ground-dg) > (target+dt)*59093 or (m+w)*(ground+dg) < (target-dt)*59093:
                                continue
                            for d in range(w+1):
                                if ((m+d)*(ground-dg) <= (target+dt)*59093 and
                                        (m+d)*(ground+dg) >= (target-dt)*59093):
                                    energy += 1
                                    joint += good
                        counts = case[key]
                        self.assertEqual((w_count, energy, joint),
                                         (counts["W1_triples"], counts["energy_tuples"], counts["joint_tuples"]))
                        self.assertEqual(joint, 0)
                        gap = counts["open_W1_gap"]
                        self.assertEqual(gap is None, bool(w_count))
                        if gap:
                            self.assertTrue(D(gap[0]) < W < D(gap[1]))

    def test_loose_energy_match_does_not_pass_both(self):
        case = self.report["charge"][2]["orders"][0]
        self.assertEqual(case["N"], 62)
        self.assertEqual(case["half"]["energy_tuples"], 0)
        self.assertEqual(case["full"]["energy_tuples"], 1)
        self.assertEqual(case["full"]["W1_triples"], 0)
        self.assertEqual(case["full"]["joint_tuples"], 0)

    def test_short_proof_of_q2_gap(self):
        a, b, c = self.weights[2]
        case = self.report["charge"][2]["orders"][0]
        self.assertEqual(list(audit.structure.prefixes(27))[-1], (38, 53))
        self.assertEqual(dict(audit.structure.prefixes(28))[14], 19)
        low = a*28**3+b*14**2+c*19+1
        high = a*28**3+b*15**2
        self.assertLess((a*27**3+b*38**2+c*53+1).hi, low.lo)
        self.assertGreater((a*29**3).lo, high.hi)
        self.assertLess(low.hi, F(case["W1"][0]))
        self.assertGreater(high.lo, F(case["W1"][1]))
        self.assertEqual([audit.limits(low)[1], audit.limits(high)[0]], case["full"]["open_W1_gap"])

    def test_closed_endpoints_and_positive_control(self):
        point = audit.I.point
        # (1,1,1,1) lies on all three bandwidth boundaries.
        for w in (3, 4):
            result = audit.count_candidates(self.weights[0], point(w), point(4))
            self.assertEqual(result["joint_tuples"], 1)
        with self.assertRaises(ValueError):
            audit.count_candidates([point(1), point(1), point(0)], point(4), point(4))
