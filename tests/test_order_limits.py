"""Bounds from ground data, inverse intervals and a separate Delta hypothesis."""
from decimal import Decimal as D, localcontext
import json
from math import floor, prod
import unittest

from scripts import audit_alpha as old
from scripts import audit_extended_lifetimes as life
from scripts import audit_order_limit as order
from scripts import audit_slope_intervals as inv
from scripts import audit_eta_product as product


class OrderLimit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = order.calculate()
        cls.rows = {r["name"]: r for r in cls.data["rows"]}

    def test_ground_input(self):
        self.assertEqual(len(self.data["rows"]), 21)
        self.assertEqual(set(self.rows), set(inv.sel.GROUND) | {"e_0", "e_-"})
        for r in self.rows.values():
            allowed = {life.family(r["k"], r["P"], r["Q"], r["kappa"], x)[1]
                       for x in range(r["P"]+1)}
            self.assertIn(r["charge"], allowed)

    def test_saturated_bounds_and_largest_integers(self):
        for r in self.rows.values():
            n1, n2, n3 = inv.N123[r["k"], abs(r["charge"])]
            for case in ("print_real", "print_integer"):
                u, v, w, d = r[case]["x"]
                for f, x, limit in [
                    (lambda i: 2*order.UNIT*n1*i**3, u, (r["P"]+1)*r["mass"]),
                    (lambda i: n2*i*(i+1)*(2*i+1), v, 4*n1*u**3),
                    (lambda i: n3*i*(i+1), w, 6*n2*v**2),
                    (float, d, n3*w/2),
                ]:
                    if case == "print_real":
                        self.assertAlmostEqual(f(x)/limit, 1, places=13)
                    else:
                        self.assertEqual(x, floor(x))
                        self.assertTrue(f(x) <= limit < f(x+1))

    def test_substitute_all_solutions(self):
        for r in self.rows.values():
            for case in ("print_real", "print_integer", "port_N_real", "port_N_integer"):
                for key in order.PROFILES:
                    item = r[case][key]
                    L, a, b = item["solution"], item["a"], item["b"]
                    if L is None:
                        self.assertEqual(r["name"], "XI_0")
                        self.assertLess(b, 0)
                        self.assertGreater(r[case]["value"]/r["W"]-1, a)
                    else:
                        self.assertGreater(L, 0)
                        self.assertAlmostEqual(1+a*L/(L+1)+b*L, r[case]["value"]/r["W"], places=11)
        self.assertIsNone(self.rows["XI_0"]["print_real"]["port"]["solution"])
        with self.assertRaises(ArithmeticError):
            order.order(2, 1, 2, -.01)

    def test_accuracy_and_outlier(self):
        summary = self.data["summary"]["print_real"]
        self.assertEqual([summary[k]["within_percent"] for k in order.PROFILES], [6, 11, 16])
        self.assertEqual({k for k, r in self.rows.items()
                          if r["print_real"]["reading"]["floor"] == r["target"]}, {"OMEGA_-", "XI_0"})
        self.assertEqual(summary["reading"]["nearest"], 0)
        self.assertEqual(self.data["summary"]["print_integer"]["reading"]["floor"], 0)
        delta = self.rows["DELTA_++"]
        self.assertEqual(delta["target"], 35510)
        self.assertAlmostEqual(delta["print_real"]["reading"]["b_ratio"], 10.72223713)

    def test_ground_evidence(self):
        self.assertEqual(order.exc.base.rounded(self.data), json.loads(order.OUT.read_text("utf-8")))


class InverseIntervals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = inv.calculate()
        cls.product = product.calculate()
        cls.delta = cls.product["delta"]
        cls.fit = cls.product["summary"]["DELTA_++"]

    def test_open_lower_and_clipped_upper(self):
        closed = [1., 2., True]
        self.assertFalse(inv.contains(closed, 1))
        self.assertTrue(inv.contains(closed, 2))
        self.assertIsNone(inv.intersection(closed, [2, 3, True]))
        self.assertEqual(inv.intersection(closed, [0, 2, False]), [1, 2, False])
        self.assertEqual(inv.common([[closed], [], [closed]]), [])

    def test_rows_and_limits(self):
        s = self.data["summary"]
        self.assertEqual([sum(t[k] for t in s.values())
                          for k in ("count", "nonempty", "compatible", "predicted")], [181, 150, 22, 20])
        self.assertEqual({k for k, t in s.items() if t["intersection"]},
                         {"pi_0", "pi_+-", "KAPPA_0", "eta"})
        self.assertFalse(any(t["intersection_with_limit"] for t in s.values()))
        self.assertEqual(s["eta"]["count"], 10)
        wide = self.data["sigma_wider"]
        self.assertTrue(all(t["nonempty"] == 21 and t["compatible"] == 0 for t in wide.values()))

    def test_inverse_reaches_every_midpoint(self):
        ground = {r["name"]: r for r in order.calculate()["rows"]}
        for name, series in self.data["groups"].items():
            r = ground[name]
            a = r["print_real"]["reading"]["a"]
            n1, n2, n3 = inv.N123[r["k"], abs(r["charge"])]
            for row in series:
                N = row["order"]
                for t in row["ranges"]:
                    b = sum(t["interval"][:2])/2
                    u, v, w, d = t["x"]
                    z = r["W"]*(1+a*N/(N+1)+b*N)
                    self.assertTrue(n1*u**3 <= z < n1*(u+1)**3)
                    z -= n1*u**3
                    self.assertTrue(1.5*n2*v*v <= z < 1.5*n2*(v+1)**2)
                    z -= 1.5*n2*v*v
                    self.assertTrue(n3*w/2 <= z < n3*(w+1)/2)
                    z -= n3*w/2
                    self.assertTrue(inv.exp(-inv.eq.beta(r["k"])*(d+1)) < z
                                    <= inv.exp(-inv.eq.beta(r["k"])*d))
                    self.assertLessEqual(abs(t["dKB"]), .5)
                    self.assertLessEqual(abs(t["dM"]), .1)

    def test_addendum(self):
        extra = self.data["addendum"]
        self.assertEqual(floor(extra["KAPPA_+"]["reverse"]["L"]), 3258)
        self.assertEqual(len(extra["KAPPA_+"]["reverse"]["matching"]), 1)
        self.assertFalse(any(floor(v["L"]) == 2340 for v in extra["miu_-"].values()))

    def test_elimination(self):
        series = self.data["groups"]["DELTA_++"]
        self.assertEqual(prod(len(t["ranges"]) for t in series), 84)
        region, = self.product["regions"]
        a0, a1 = region["a_bounds"]
        b0, b1 = region["b_bounds"]
        self.assertTrue(a0 < self.fit["a"] < a1)
        self.assertTrue(b0 < self.delta["b_midpoint"] < b1)
        self.assertLess(b1, self.fit["limit"][0])
        self.assertEqual(self.product["regions_with_limit"], [])
        self.assertEqual(self.fit["predicted"], 0)
        self.assertEqual(self.fit["with_limit"], [])
        self.assertAlmostEqual(self.delta["implied_L"], 35516.071743, places=5)
        for t, i, r in zip(series, region["candidate_indices"], self.delta["rows"], strict=True):
            self.assertEqual(t["ranges"][i]["x"], r["x"])

    def test_delta_boundaries_and_omissions(self):
        rows = self.delta["rows"]
        self.assertEqual(len(rows), 12)
        self.assertEqual(max(rows, key=lambda r: r["interval"][0])["N"], 572)
        self.assertEqual(min(rows, key=lambda r: r["interval"][1])["N"], 125)
        self.assertEqual([r["N"] for r in rows if not r["failed"]], [44, 48, 124, 211, 302])
        self.assertTrue(all(r["midpoint_hit"] for r in rows))
        self.assertEqual(sum(r["entire_interval"] for r in rows), 10)

    def test_2003_edition(self):
        pair = [r for r in self.delta["rows"] if r["N"] in (134, 137)]
        self.assertEqual([r["target_MeV"] for r in pair], [1949.2695, 1965.3571])
        self.assertTrue(all(r["failed"] == ["9b"] and abs(r["dM"]) > .08 for r in pair))
        self.assertEqual(self.delta["overlap_without_pair"], self.fit["intersection"])

    def test_manuscripts(self):
        other = self.product["manuscripts"]
        pair = [r for r in other["delta"]["rows"] if r["N"] in (134, 137)]
        self.assertEqual([r["target_MeV"] for r in pair], [1949.3571, 1965.2695])
        self.assertTrue(all(abs(r["dM"]) < .003 and r["failed"] == ["9b"] for r in pair))
        self.assertEqual((self.product["combinations"], other["combinations"]), (84, 168))
        self.assertEqual(other["summary"]["intersection"], self.fit["intersection"])
        self.assertFalse(other["regions_with_limit"])
        original, = self.product["regions"]
        alternate, = other["regions"]
        for axis in ("a_bounds", "b_bounds"):
            self.assertEqual(alternate[axis], original[axis])
        self.assertEqual([r["N"] for r in other["delta"]["rows"] if abs(r["dM"]) >= .005], [302])

    def test_sigma_transfer(self):
        s = self.product["sigma_wider"]
        self.assertEqual(sum(t["predicted"] for t in s.values()), 1)
        self.assertFalse(any(t["intersection"] for t in s.values()))
        self.assertFalse(any(self.product["summary"][k]["predicted"] for k in s))

    def test_decimal_crosscheck(self):
        # Independent decimal constants and direct inequalities from J0033.
        with localcontext() as ctx:
            ctx.prec = 50
            pi = old.mathematical_pi()
            eta11 = old.eta_k_q(pi, k=1, q=1)
            eta12 = old.eta_k_q(pi, k=2, q=1)
            eta22 = old.eta_k_q(pi, k=2, q=2)
            a = (D("2.25")+pi/4-3*eta11*eta12)/(eta22**2*eta22.sqrt())
            self.assertAlmostEqual(float(a), self.fit["a"], delta=1e-15)
            b = D(str(self.delta["b_midpoint"]))
            n1, n2, n3 = D("0.95891826"), D("0.79136728"), D("2.12190443")
            mu, W = D("2.25902134")*D("0.05609545"), D("18115.38391620")
            edges = []
            for row in self.delta["rows"]:
                N = row["N"]
                u, v, w, d = row["x"]
                t = W*(1+a*N/(N+1)+b*N)
                s, g, h = n1*u**3, 3*n2*v**2/2, n3*w/2
                self.assertTrue(s <= t < n1*(u+1)**3)
                self.assertTrue(g <= t-s < 3*n2*(v+1)**2/2)
                self.assertTrue(h <= t-s-g < n3*(w+1)/2)
                lo, hi = (-D(d+1)/15).exp(), (-D(d)/15).exp()
                self.assertTrue(lo < t-s-g-h <= hi)
                cap = min(n1*(u+1)**3, s+3*n2*(v+1)**2/2, s+g+n3*(w+1)/2)
                edges.append([((z/W-1)/N-a/(N+1)) for z in (s+g+h+lo, min(cap, s+g+h+hi))])
                energy = (n1*(u*(u+1))**2+n2*v*(v+1)*(2*v+1)+n3*w*(w+1)
                          +4*d+18*D("76.73214581")+12*D("0.15580107"))
                mass = mu*(D("0.01832211")*energy+8*D("0.00812835"))
                self.assertLessEqual(abs(mass-D(str(row["target_MeV"]))), D(".1"))
                self.assertLessEqual(abs(h-d-D(str(row["target_kb"]))), D(".5"))
                self.assertAlmostEqual(float(mass), row["mass"], delta=2e-12)
            lows, highs = zip(*edges)
            left, right, closed = self.fit["intersection"][0]
            self.assertTrue(closed)
            self.assertAlmostEqual(float(max(lows)), left, delta=1e-16)
            self.assertAlmostEqual(float(min(highs)), right, delta=1e-16)

    def test_saved_evidence(self):
        self.assertEqual(self.data, json.loads(inv.OUT.read_text("utf-8")))
        self.assertEqual(self.product, json.loads(product.OUT.read_text("utf-8")))


if __name__ == "__main__":
    unittest.main()
