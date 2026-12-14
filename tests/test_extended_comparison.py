"""Regression checks against published traces, plus independent interval and score checks."""
import json
import math
import unittest

from scripts import audit_extended_lifetimes as life, audit_resonance_search as res
from scripts import build_resonance_view as view, heim_extended as eq


class ResonanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = res.calculate()
        cls.rows = {r["name"]: r for r in cls.report["rows"]}

    def test_rebuild(self):
        self.assertEqual(res.rounded(self.report), json.loads(res.OUTPUT.read_text(encoding="utf-8")))
        self.assertEqual(view.OUT.read_text(encoding="utf-8"), view.render())

    def test_published_trace(self):
        self.assertEqual(len(self.rows), 181)
        for t in res.inputs():
            row = self.rows[t.name]["default"]
            self.assertEqual((row["Q"], row["kappa"], row["z0"]), (t.ref_Q, t.ref_kappa, t.ref_z0))
            self.assertAlmostEqual(row["df"], t.ref_df, delta=.00005001)

    def test_region_sizes(self):
        for k, q, size in [(1, 0, 32768), (1, 1, 33874), (2, 0, 93069), (2, 1, 96925)]:
            u, v, w, _, _ = res.grid(k, q)
            a, b, rho = eq.coefficients(k, q).weights
            self.assertEqual(len(u), size)
            self.assertTrue((b*v*v+rho*w < a*((u+1)**3-u**3)).all())
            self.assertTrue((rho*w < b*(2*v+1)).all())

    def test_changed_limits(self):
        m, b = (self.report["summary"][key] for key in ("mesons", "baryons"))
        self.assertEqual((m["gained"], m["lost"]), (8, 1))
        self.assertEqual((b["gained"], b["lost"]), (0, 0))
        for group, values in ((m, [5, 12, 11]), (b, [26, 26, 26])):
            self.assertEqual([group[mode]["z0"] for mode in ("default", "expanded", "free_last")], values)
        self.assertEqual(m["expanded"]["z0_and_9bcd"], 4)
        self.assertEqual(b["expanded"]["z0_and_9bcd"], 6)
        self.assertEqual(b["free_last"]["kb_within_half"], 145)
        self.assertEqual(b["free_last"]["mass_within_two"], 144)

    def test_eta_threshold(self):
        t = next(a for a in res.inputs() if a.k == 1 and a.N == 144)
        self.assertFalse(res.search(t, (33, 48))["z0"])
        wider = res.search(t, (34, 48))
        self.assertTrue(wider["z0"])
        self.assertEqual(wider["x"], (24, 33, 31, 3))
        self.assertEqual(wider["kb"], 28)
        self.assertAlmostEqual(t.mass-wider["mass"], .02974559, places=7)

    def test_last_index_and_nonphysical_hit(self):
        sigma = self.rows["Σ(3000)⁻"]
        self.assertEqual(sigma["default"]["kb"]-sigma["target_kb"], 36)
        self.assertEqual(sigma["free_last"]["x"], (33, 29, 9, 97))
        self.assertEqual(sigma["free_last"]["failed"], ["9d"])
        self.assertFalse(self.rows["δ(970)±"]["default"]["reachable"])

    def test_score_reduction_at_every_selected_prefix(self):
        for r in self.rows.values():
            for profile in ("default", "expanded", "free_last"):
                x = r[profile]
                u, v, w, d = x["x"]
                k, q = r["k"], abs(r["charge"])
                c = eq.coefficients(k, q)
                stop = res.LIMITS[k][3] if profile != "free_last" else max(200, d+3)
                for last in range(stop):
                    mass = eq.energy(c, u, v, w, last)+eq.shift(k, r["P"], x["Q"], r["charge"])
                    penalty = 100*max(0, abs(c.n3*w/2-last-r["target_kb"])-.5)
                    self.assertLessEqual(x["score"], penalty+abs(mass-r["target_mass"])+1e-8)

    def test_no_filtering_of_last_zone_gaps(self):
        gaps = [r for r in self.rows.values() if r["family"]["x"] is None]
        self.assertEqual(len(gaps), 42)
        for r in gaps:
            self.assertEqual(r["k"], 2)
            self.assertGreater(r["family"]["delta"], 1)
            self.assertNotIn("mass", r["family"])
        for r in self.rows.values():
            f = r["family"]
            if f["x"] is not None:
                d = f["x"][3]
                self.assertLess(math.exp(-eq.beta(r["k"])*(d+1)), f["delta"])
                self.assertLessEqual(f["delta"], math.exp(-eq.beta(r["k"])*d))

    def test_fixed_order(self):
        s = self.report["summary"]
        self.assertEqual((s["mesons"]["family"]["joint"], s["baryons"]["family"]["joint"]), (6, 2))
        failures = [r["N"] for r in self.rows.values() if "eta" in r and abs(r["eta"]["dKB"]) > .5]
        self.assertEqual(failures, [170, 342])


class LifetimeTest(unittest.TestCase):
    def test_ground_weights(self):
        # Published computed W0, anhang_b_verification.txt, ordered as particle.py.
        reference = [38.51308636, 38.70293897, 2830.263233, 9905.006025, 8857.957686,
                     9332.358211, 3514.462953, 3419.162181, 16827.97669, 23157.61439,
                     14792.56299, 14828.61092, 18990.08936, 18998.73467, 18124.03126,
                     18179.59729, 18183.30297, 18115.38381, 18467.56082, 18515.78762, 18448.51703]
        rows = json.loads(life.INPUT.read_text(encoding="utf-8"))["ground"]
        for entry, target in zip(rows, reference, strict=True):
            _, _, k, P, Q, h, x, _, _ = entry
            _, q = life.family(k, P, Q, h, x)
            self.assertEqual(float(format(eq.weight(k, P, Q, h, q), ".10g")), target)

    def test_charge_term_and_stability(self):
        self.assertAlmostEqual(eq.CHARGE, 4*eq.MU*eq.MEV_KG*eq.MINUS, places=15)
        self.assertEqual(eq.coefficients(1, 0).n3, 2)
        self.assertAlmostEqual(eq.coefficients(2, 2).n3, 2.016775711, places=9)
        self.assertLess(life.multiplier(2, 3, 3, 0, 0, -1), 0)

    def test_times(self):
        data = life.calculate()
        self.assertEqual(data, json.loads(life.OUTPUT.read_text(encoding="utf-8")))
        for key, count in (("0.75", 17), ("1.0", 16)):
            rows = data[key]["rows"]
            self.assertEqual(len(rows), 18)
            self.assertEqual(sum(1/3 <= r["ratio"] <= 3 for r in rows), count)
            self.assertEqual(sum(abs(r["ratio"]-1) <= .12 for r in rows), 13)
            self.assertEqual(sum(abs(r["ratio"]-1) <= .01 for r in rows), 7)
        self.assertEqual([r["name"] for r in data["0.75"]["rows"] if not r["within_3"]], ["SIGMA_0"])
        self.assertEqual([r["name"] for r in data["1.0"]["rows"] if not r["within_3"]],
                         ["OMEGA_-", "SIGMA_0"])


if __name__ == "__main__":
    unittest.main()
