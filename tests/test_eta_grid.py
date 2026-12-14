"""Independent old half-order checks and finite tests of the zone ordering lemma."""
from decimal import Decimal as D, localcontext
import json
import unittest

from scripts import audit_eta_grid as grid


class TestEtaGrid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved = json.loads(grid.OUTPUT.read_text(encoding="utf-8"))
        cls.primary = cls.saved["profiles"][grid.PRIMARY]
        with localcontext() as ctx:
            ctx.prec = 70
            params = dict(grid.eta.parameters())[grid.PRIMARY]
            cls.states = [grid.eta.select_real(D(r)/2, params) for r in range(4, 4977)]

    def test_fixed_window(self):
        self.assertEqual(self.saved["old_window"], [2, 2488])
        self.assertEqual(self.saved["refined_window"], [4, 4976])
        self.assertEqual(len(self.states), 4973)
        for obj in self.saved["profiles"].values():
            self.assertEqual(obj["even"]["total"], 2487)
            self.assertEqual(obj["odd"]["total"], 2486)

    def test_zone_digest_via_decimal_half_steps(self):
        self.assertEqual(grid.digest([s["x"] for s in self.states]), self.primary["zones_sha256"])
        for i, s in enumerate(self.primary["first_three"]):
            self.assertEqual(self.states[i]["x"], s["x"])
            self.assertEqual(self.states[i]["m"], s["m"])
            self.assertEqual(self.states[i]["beta_107a"], s["beta"])

    def test_boundaries_not_merged(self):
        for parity, key in enumerate(("even", "odd")):
            minima = [min(s["beta_107a"]) for s in self.states[parity::2]]
            counts = dict(total=len(minima), positive=sum(x > 0 for x in minima),
                          zero=minima.count(0), negative=sum(x < 0 for x in minima))
            self.assertEqual(counts, self.primary[key])
        self.assertEqual(self.primary["odd"], dict(total=2486, positive=1113, zero=87, negative=1286))

    def test_local_comparison(self):
        centers = []
        for i in range(1, len(self.states)-1, 2):
            a, b, c = self.states[i-1:i+2]
            if min(a["beta_107a"] + b["beta_107a"] + c["beta_107a"]) > 0:
                centers.append(i+4)
                self.assertLess(a["m"], b["m"])
                self.assertLess(b["m"], c["m"])
        self.assertEqual(centers[0], 9)
        self.assertEqual(len(centers), 284)
        self.assertEqual(self.primary["local_triples"], dict(all_positive=284, strictly_rising=284, other=0))

    def test_linear_eta_function_cannot_match_refinement(self):
        for key, params in grid.eta.parameters():
            gap = grid.eta.excitation(4, params)-2*grid.eta.excitation(2, params)
            lo, hi = map(D, self.saved["profiles"][key]["f8_minus_twice_f4"])
            self.assertTrue(lo <= gap <= hi < 0)

    def test_successor_after_nonnegative_widths(self):
        count = 0
        for a, b in zip(self.states, self.states[1:]):
            self.assertGreater(b["W1"]-a["W1"], 43)
            self.assertLess(a["x"][:3], b["x"][:3])
            if min(a["beta_107a"]) >= 0:
                count += 1
                u, v, w, d = a["x"]
                _, g2, g3, _ = a["G"]
                self.assertLess(g2+g3+d, (u+1)**3)
                self.assertLess(g3+d, (v+1)**2)
                self.assertLess(d, w+1)
                self.assertLess(a["m"], b["m"])
        self.assertEqual(count, self.primary["order_check"]["nonnegative_predecessors"])

    def test_order_check_guards(self):
        I = grid.structure.I.point
        with self.assertRaises(ArithmeticError):
            grid.order_check((I(2), I(1), I(1)), [])
        first = self.primary["first_three"][0]
        with self.assertRaises(ArithmeticError):
            grid.order_check((I(3), I(1), I(1)), [first, first])
        # Counterexample when a negative width is allowed (r=6 to 7).
        a, b = self.states[2:4]
        self.assertLess(min(a["beta_107a"]), 0)
        self.assertGreater(a["m"], b["m"])

    def test_stars_share_same_grid(self):
        stars = json.loads(grid.stars.OUTPUT.read_text(encoding="utf-8"))
        for pair in stars["pairs"][:4]:
            mid = pair["grid"][grid.PRIMARY]["center"]
            state = self.states[mid["order"]-4]
            self.assertEqual(mid["x"], state["x"])
            self.assertEqual(mid["beta"], state["beta_107a"])
