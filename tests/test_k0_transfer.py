"""Tests for the independent excitation bound and inverse mass search."""
from fractions import Fraction as F
import json
from math import isqrt
import unittest

from scripts import audit_k0_transfer as k


class ZoneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = k.calculate()
        cls.rows = {(r["family"],r["N"]):r for r in cls.data["rows"]}
        cls.example = cls.rows[k.K0,98]
        cls.focus = cls.data["k0_98"]

    def test_artifact(self):
        self.assertEqual(self.data,json.loads(k.REPORT.read_text("utf-8")))
        self.assertEqual(len(self.rows),22)

    def test_open_left_closed_right(self):
        bands = [(0,1,[0,0,0]),(2,3,[1,0,0])]
        self.assertFalse(k.locate(bands,1)["gap"])
        self.assertTrue(k.locate(bands,F(3,2))["gap"])
        self.assertTrue(k.locate(bands,2)["gap"])
        self.assertFalse(k.locate(bands,F(201,100))["gap"])

    def test_structural_maxima(self):
        inputs = k.base.Inputs()
        for family in {name for name,_ in self.rows}:
            zones = k.Zones(inputs,family)
            # Check every (u,v) prefix at its last and first excluded w.
            for u,v,w in zones.bounds:
                self.assertFalse(inputs.failed(family,[u,v,w,0],True))
                self.assertEqual(inputs.failed(family,[u,v,w+1,0],True),["9c"])
            last = {u:v for u,v,w in zones.bounds}
            for u,v in last.items():
                self.assertEqual(inputs.failed(family,[u,v+1,0,0],True),["9b"])
            self.assertEqual(inputs.failed(family,[max(last)+1,0,0,0],True),["9a"])

    def test_threshold(self):
        for mode, margin in [("exact","1"),("printed","0.999912125")]:
            item = self.focus["boundary"][mode]
            self.assertEqual((item["v_max"],item["w_max"],item["reserve"]),(37,51,margin))
            self.assertTrue(item["forward"]["gap"])
        self.assertEqual(sum(j*j for j in range(1,38)),26**3-1)
        self.assertEqual(self.focus["boundary"]["exact"]["excess_next"],"1443")
        self.assertEqual(self.focus["edges"],["18997","19683"])
        self.assertTrue(self.focus["limit_in_gap"])
        self.assertLess(F(self.focus["after_increment"]),-144)

    def test_all_gaps(self):
        failed = {(k.K0,98),(k.K0,161),("pi_0",39),("pi_0",93),("pi_0",182),
                  ("pi_0",215),("pi_+-",21),("pi_+-",86)}
        for path in ("forward","fixed"):
            self.assertEqual({key for key,r in self.rows.items() if r[path]["gap"]},failed)
            for key in failed:
                item = self.rows[key][path]
                a,b = map(F,item["edges"])
                self.assertTrue(a < F(item["T"]) < b)
        self.assertEqual(self.rows["pi_0",215]["forward"]["edges"],["22719","22736"])

    def test_scale_sensitivity(self):
        self.assertTrue(all(not r["off_median"] for r in self.rows.values()))
        self.assertTrue(all(len(r["mass_only"]) <= 1 for r in self.rows.values()))
        self.assertEqual(self.data["counts"],dict(forward_gaps=8,fixed_gaps=8,mass=18,
                                                  throughout=16,some_scale=18,both=14))
        self.assertEqual({key for key,r in self.rows.items() if not r["mass_only"]},
                         {(k.K0,161),("pi_0",39),("pi_+-",21),("pi_+-",86)})
        self.assertEqual({key for key,r in self.rows.items()
                          if any(not t["throughout"] for t in r["mass_only"])},
                         {("pi_0",215),("pi_+-",165)})

    def test_independent_triangular_decomposition(self):
        # No excitation rule or solver. Consecutive triangular numbers
        # partition all nonnegative remainders into w+1 integers.
        hits = []
        for u in range(28):
            for v in range(39):
                cubes = sum(j**3 for j in range(1,u+1))
                squares = sum(j*j for j in range(1,v+1))
                t = 152923-cubes-squares
                if t < 0 or squares > u**3:
                    continue
                w = (isqrt(8*t+1)-1)//2
                d = t-w*(w+1)//2
                if w*(w+1) <= 2*v*v:
                    self.assertTrue(0 <= d <= w)
                    hits.append([u,v,w,d])
        self.assertGreater(sum(j**3 for j in range(1,29)),152923)
        self.assertGreater(sum(j*j for j in range(1,40)),27**3)
        self.assertEqual(hits,[[27,30,33,23]])
        self.assertEqual(hits,[t["x"] for t in self.example["mass_only"]])
        self.assertEqual(self.example["mass_only"][0]["kb"],"10")
        self.assertTrue(self.example["mass_only"][0]["throughout"])

    def test_minimum_mass_error_at_kb25(self):
        nearest = self.focus["mass"]["nearest_with_kb"]
        self.assertEqual(nearest["units"],152923-15)
        self.assertEqual(nearest["x"],[27,30,33,8])
        self.assertAlmostEqual(float(nearest["error_eV"]),-139302.77,places=2)
        self.assertEqual(self.focus["mass"]["error_range_eV"],
                         self.example["mass_only"][0]["error_range_eV"])
