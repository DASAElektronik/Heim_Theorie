"""Workbook formula and factor-of-ten checks for the four o states."""
import json
import unittest

from scripts import audit_delta_slope as slope


class DeltaSlope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = slope.calculate()
        cls.states = cls.data["states"]
        cls.delta = cls.states["DELTA_++"]

    def test_substitution(self):
        for state in self.states.values():
            self.assertAlmostEqual(state["b"]+state["C"], state["b_plus_C"], places=15)
        self.assertAlmostEqual(self.delta["a"], .1790838516048736, places=14)
        self.assertAlmostEqual(self.delta["C"], .0001352476323305, places=15)
        self.assertAlmostEqual(self.states["DELTA_+"]["b"], self.states["DELTA_-"]["b"])

    def test_factor_on_sum(self):
        lo, hi = self.data["delta_scale"]
        self.assertTrue(.0999989 < lo < hi < .1 < self.delta["scale_for_L"][0])
        self.assertAlmostEqual(self.data["b_if_tenth"]+self.delta["C"], self.delta["b_plus_C"]/10)
        self.assertAlmostEqual(self.data["distance_above_upper"], 16.59054, places=4)
        self.assertAlmostEqual(self.delta["L_if_tenth"], 35515.667575, places=5)
        for hits in self.data["hits_if_tenth"].values():
            self.assertEqual(hits, [44, 71])

    def test_other_charge_states(self):
        other = [r["scale_for_L"] for k, r in self.states.items() if k != "DELTA_++"]
        self.assertEqual(len(other), 3)
        lower, upper = zip(*other)
        self.assertTrue(1 < max(lower) < min(upper) < 1.001)
        self.assertIsNone(self.states["DELTA_0"]["L_if_tenth"])

    def test_saved_evidence(self):
        self.assertEqual(self.data, json.loads(slope.OUT.read_text("utf-8")))
