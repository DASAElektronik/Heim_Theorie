"""Source separation, independent reduction and numerical checks for Etappe 56."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
import math
import unittest

from scripts import audit_calibration_1982 as audit


class Calibration1982Tests(unittest.TestCase):
    def test_job_dates_are_not_the_greeting(self):
        self.assertEqual([(r["job"], r["date"], r["days_from_july26"]) for r in audit.dates()],
                         [(1286, "1982-07-24", -2), (173, "1982-08-11", 16)])

    def test_pair_roles_and_complementarity(self):
        report = audit.calculate()
        a, b = report["sheets"]["H018"], report["sheets"]["H019"]
        self.assertEqual(a["printed_inverses"], ["137.03602725", "1.00001411"])
        self.assertEqual(b["printed_inverses"], ["137.03596147", "1.00001363"])
        for row in (a, b):
            self.assertFalse(row["complementary"])
            self.assertGreater(D(row["squared_sum_range"][0]), 1)
            self.assertEqual(row["within_print"], [False, False])
        for k, (original, changed) in enumerate(zip(a["A"], b["A"]), 1):
            z = math.pi/(math.pi**4+4+k)**0.25
            self.assertAlmostEqual(float(original)/float(changed), z**(-1.5), places=13)
        self.assertTrue(report["desy_control"]["h018_pair_matches_ginit"])
        self.assertTrue(report["desy_control"]["charged_matches"])

    def test_direct_unreduced_equations(self):
        # Binary64: use (98e) rather than the reduced K, and (111a) before cancellation.
        pi, xi = math.pi, (1+math.sqrt(5))/2
        eta = (1+4/pi**4)**(-.25)
        d11 = (1+5/pi**4)**(-.25)
        alpha, beta = 1/137.03596147, 1/1.00001363
        t = 1-2*xi*eta**2*(1-math.sqrt(eta))/3
        plus, minus = [t/eta**(i+1/3)-1 for i in (2, 1)]
        r = minus/plus
        av = (1-r)*(pi**2/9+eta**2*alpha/(d11**2*3*xi))/(beta*pi)
        bv = alpha*(1-r)**2/xi**2
        summary = audit.calculate()["book"]
        for q, key in enumerate(("neutral", "charged")):
            d = (1+5*q**4/pi**4)**(-.25)
            s = math.sqrt(d)
            h = alpha/3*(1+s)*(xi/d**2)**3*d**3
            g = d11/(math.e*d)*(2*xi*d)*((1-s)/(1+s))**2
            coeff = ((1+s)/2, 1/d, 1-q*(h+g), 1)
            n = (3, 3, 2, 1)
            zones = (sum(range(n[0]+1))**2, sum(i*i for i in range(n[1]+1)),
                     sum(range(n[2]+1)), n[3])
            fq = (3-alpha)*2*math.sqrt(d11*d)/s
            phi = av*2*fq + 2*bv + 4*q*r
            factor = plus*(4*sum(x*y for x, y in zip(coeff, zones))+phi)
            self.assertAlmostEqual(factor, float(summary["terms"][key]), places=12)
            if q:
                mass6 = pi**3.5*(6.626173e-34/(2*pi))**5/(3*6.672131e-11*299792458**3)
                mev = factor*mass6**(1/6)*299792458**2/(1.602188e-19*1e6)
                self.assertAlmostEqual(mev, float(summary["central_charged_MeV"]), places=12)

    def test_bounds_and_ratio_witness(self):
        with localcontext() as ctx:
            ctx.prec = 70
            pi = audit.coupling.mathematical_pi()
            envelopes = audit.book_envelopes(pi)
            for pair in product(*map(audit.bounds, audit.PAIRS["H019"])):
                terms = audit.book_terms(pi, *pair)
                for key, (lo, hi) in envelopes.items():
                    self.assertLessEqual(lo, terms[key])
                    self.assertLessEqual(terms[key], hi)
            book = audit.book(pi)
            lo, hi = book["table_ranges_MeV"]["neutral"]
            self.assertTrue(book["ratio_overlap"])
            self.assertTrue(lo < book["neutral_from_central_charged_MeV"] < hi)

    def test_gamma_round_trip_and_direction(self):
        with localcontext() as ctx:
            ctx.prec = 70
            pi = audit.coupling.mathematical_pi()
            profile = audit.book(pi)
            factor = profile["terms"]["charged"]
            h, g, e = (D(audit.anchor.TOKENS[k]) for k in ("h", "gamma", "e"))
            c = D(299792458)
            back = audit.required_gamma(pi, factor, h, c, e, profile["central_charged_MeV"])
            self.assertLess(abs(back/g-1), D("1e-60"))
            for check in (profile, profile["post_hoc"]["neutral_minus_field"]):
                for key in ("historical_c", "c_from_printed_eps_mu"):
                    case = check[key]
                    self.assertFalse(case["overlaps_printed_MeV"])
                    self.assertFalse(case["overlaps_printed_gamma"])
                    self.assertGreater(case["required_gamma_SI"][0], profile["printed_gamma_range_SI"][1])
            self.assertTrue(profile["post_hoc"]["in_charged_required_range"])

    def test_neutral_cancellation_and_exact_gap(self):
        with localcontext() as ctx:
            ctx.prec = 70
            pi = audit.coupling.mathematical_pi()
            for a, b in (("137.03596147", "1.00001363"), ("140", "1.1")):
                terms = audit.book_terms(pi, D(a), D(b))
                difference = terms["neutral"] - terms["plus"]*terms["spin"]
                self.assertLess(abs(difference - 216*terms["plus"]), D("1e-65"))
            proof = audit.separation_certificate()
            table_hi = F("0.50688335")-F("5.3756745")/1000
            self.assertEqual(F(proof["table_max_MeV"]), table_hi)
            self.assertEqual(F(proof["gap_strictly_above_eV"]), F("12.3245"))
            self.assertGreater(F(proof["energy_strictly_above_MeV"]), table_hi)

    def test_precision_and_domain(self):
        self.assertEqual(audit.calculate(60), audit.calculate(90))
        with self.assertRaises(ValueError):
            audit.quotient((1, 2), (0, 1))
