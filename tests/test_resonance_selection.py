"""Checks on tabulated charges, early constraints, source scales and fixed-order predictions."""
import json
from math import exp, isclose
import unittest

from scripts import audit_resonance_selection as sel, audit_excitation_reading as exc
from scripts import audit_time_sources as times, heim_extended as eq


class SelectionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = sel.calculate()
        cls.inputs = sel.base.inputs()
        cls.entries = {e["port"]["name"]: e for e in cls.data["rows"]}

    def test_control_and_rebuild(self):
        self.assertEqual(len(self.entries), 181)
        self.assertEqual(sel.base.rounded(self.data), json.loads(sel.OUT.read_text(encoding="utf-8")))
        self.assertEqual(sum("revised" in r for r in self.entries.values()), 61)
        self.assertEqual(self.data["summary"]["baryons"]["port"]["negative"], 25)
        self.assertEqual(self.data["summary"]["baryons"]["source"]["negative"], 24)

    def test_sigma_column_sequence(self):
        sigma = self.inputs[-63:]
        for i in range(0, 63, 3):
            triple = list(map(sel.manuscript, sigma[i:i+3]))
            self.assertEqual([r.charge for r in triple], [1, 0, -1])
        self.assertEqual([sel.manuscript(r).kb for r in self.inputs[-6:]], [27, -12, 26, -85, 38, 12])
        self.assertEqual(self.entries["Σ(3000)⁻"]["revised"]["name"], "Σ(3000)⁺")

    def test_xi_delta_assignments(self):
        changed = list(map(sel.manuscript, self.inputs))
        self.assertEqual([r.charge for r in changed if r.name.startswith("Ξ")], [0, -1]*7)
        self.assertEqual([r.charge for r in changed if r.name.startswith("Δ")], [2]*12)
        for before, after in zip(self.inputs, changed):
            self.assertEqual((before.mass, before.P, before.N), (after.mass, after.P, after.N))

    def test_d_limits_are_sharp(self):
        for k, q in [(1, 0), (1, 1), (2, 0), (2, 1), (2, 2)]:
            u, v, w, _, bw, room, low, high, allowed = sel.geometry(k, q)
            for i in range(0, len(w), 353):
                prefix = (int(u[i]), int(v[i]), int(w[i]))
                d = int(low[i])
                self.assertGreater(room[i], exp(-eq.beta(k)*(d+1)))
                if d:
                    self.assertLessEqual(room[i], exp(-eq.beta(k)*d))
                self.assertLessEqual(high[i], bw[i])
                self.assertGreater(high[i]+1, bw[i])
                flags = sel.base.zone_checks(k, q, (*prefix, d))
                self.assertEqual(allowed[i], flags["reachable"] and not flags["failed"])

    def test_interval_boundaries(self):
        # At w=0 and rho=1 the earlier floor step excludes a residual of exactly one.
        self.assertFalse(sel.contains(1, 0, (0, 0, 0, 0), 1))
        self.assertFalse(sel.contains(1, 0, (0, 0, 0, 0), exp(-eq.beta(1))))
        self.assertTrue(sel.contains(1, 0, (0, 0, 0, 1), exp(-eq.beta(1))))

    def test_early_constraints_and_exhaustion(self):
        for label, numbers in [("mesons", (4, 6, 4)), ("baryons", (5, 11, 2))]:
            s = self.data["summary"][label]["source"]
            self.assertEqual((s["raw"]["hit_z0_valid"], s["strict"]["hit_z0"],
                              s["allowed"]["fixed"]), numbers)
            self.assertEqual(s["family"]["all_bounds"], numbers[-1])
            self.assertEqual(s["lost_by_ranking"], [])
            self.assertEqual(s["strict"]["hit_z0"], s["allowed"]["z0"])

    def test_negative_bandwidth(self):
        for r in self.entries.values():
            item = r.get("revised", r["port"])
            self.assertTrue(item["strict"]["valid"])
            self.assertEqual(item["raw"], item["reachable"])
            if item["kb"] < 0:
                self.assertEqual(item["allowed"]["count"], 0)
                self.assertFalse(item["strict"]["hit"])

    def test_f_1270_counterexample(self):
        r = self.entries["f(1270)"]["port"]
        self.assertLess(abs(r["raw"]["dM"]), abs(r["strict"]["dM"]))
        self.assertFalse(r["raw"]["valid"])
        self.assertEqual(r["strict"]["x"], (26, 34, 26, 0))
        self.assertEqual(r["strict"]["x"], r["family"]["x"])
        self.assertTrue(r["strict"]["fixed"])


class ExcitationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = exc.calculate()
        cls.rows = {r["name"]: r for r in cls.data["rows"]}

    def test_rebuild(self):
        self.assertEqual(sel.base.rounded(self.data), json.loads(exc.OUT.read_text(encoding="utf-8")))

    def test_control_unchanged(self):
        for r in map(sel.manuscript, sel.base.inputs()):
            Q, h = sel.base.family(r)
            old = sel.base.forward(r.k, r.P, r.charge, r.N, Q, h)
            y = self.rows[r.name]["profiles"]["control"]
            self.assertEqual(y["x"], old["x"])
            self.assertAlmostEqual(y["T"], old["T"], delta=1e-8)

    def test_unreduced_omega(self):
        # Directly evaluate the printed omega-k(omega-c) with c=3, omega=4.
        for k in (1, 2):
            c, omega = 3, 4
            a, _ = exc.coefficients(k, 1, 0, 0)
            self.assertEqual(a, (omega-k*(omega-c))/(k*omega))
        self.assertEqual(exc.coefficients(1, 2, 0, 0)[0], 3.0)
        self.assertEqual(eq.excitation(1, 2, 0, 0)[0], 4.0)

    def test_unchanged_neutral_sector(self):
        for k in (1, 2):
            self.assertEqual(exc.coefficients(k, 0, 0, 0), eq.excitation(k, 0, 0, 0))

    def test_charge_term_only_where_present(self):
        plus, minus = [exc.coefficients(2, 2, 0, q) for q in (1, -1)]
        self.assertEqual(plus[0], minus[0])
        self.assertGreater(plus[1], minus[1])
        for k, p, h in [(1, 1, 1), (1, 2, 0), (2, 1, 1), (2, 3, 0)]:
            self.assertEqual(exc.coefficients(k, p, h, 1), exc.coefficients(k, p, h, -1))

    def test_source_examples(self):
        for name, kb, x in [("K*(892)⁰", 29, (24, 25, 29, 0)), ("ρ(770)⁰", 30, (23, 26, 32, 2))]:
            p = self.rows[name]["profiles"]
            self.assertGreater(abs(p["control"]["dM"]), 90)
            self.assertEqual(p["omega"]["kb"], kb)
            self.assertEqual(p["together"]["x"], x)
            self.assertTrue(p["together"]["hit"])
            self.assertLess(abs(p["printed_scale"]["dM"]), .002)

    def test_hit_counts(self):
        for group, joint, masses in [("mesons", [6, 10, 12, 12], 26), ("baryons", [2, 3, 5, 6], 29)]:
            s = self.data["summary"][group]
            self.assertEqual([s[k]["joint"] for k in ("control", "omega", "together", "printed_scale")], joint)
            self.assertEqual(s["together"]["mass"], masses)
            self.assertEqual(s["together"]["all_bounds"], 9 if group == "mesons" else 4)

    def test_inversion_uses_no_mass_for_index(self):
        for r in self.rows.values():
            for profile, d in r["last_zone"].items():
                y = r["profiles"][profile]
                self.assertEqual(bool(y.get("hit")), d["close"] and d["inside"])
                if d["possible"]:
                    lo, hi = d["b_interval"]
                    self.assertEqual(d["inside"], lo < y["b"] <= hi)
                    self.assertLessEqual(abs(d["dKB"]), .5)
                if y["x"]:
                    self.assertEqual(y["x"][:3], d["x"][:3])

    def test_negative_last_stays_excluded(self):
        row = self.rows["N(1670)⁰"]
        inv = row["last_zone"]["printed_scale"]
        self.assertEqual(inv["x"], (28, 34, 2, -5))
        self.assertFalse(inv["possible"])
        self.assertIsNone(row["profiles"]["printed_scale"]["x"])
        self.assertLess(abs(inv["extrapolated_dM"]), .003)


class LifetimeSourcesTest(unittest.TestCase):
    def test_rebuild_and_counts(self):
        data = times.calculate()
        self.assertEqual(data, json.loads(times.OUT.read_text(encoding="utf-8")))
        for key in ("prediction", "legacy_charge"):
            s = data["summary"][key]
            self.assertEqual([s[m] for m in ("factor_3", "pct12", "pct01", "log05", "printed_log05")],
                             [17, 13, 7, 13, 13])
        self.assertEqual(data["summary"]["same_occupation"], 16)

    def test_column_exponents(self):
        rows = {r["name"]: r for r in times.calculate()["rows"]}
        self.assertEqual(rows["SIGMA_0"]["H013"], 4.290802646e-15)
        self.assertEqual(rows["SIGMA_0"]["S006"], 4.2908026e-19)
        self.assertEqual(rows["n"]["H013"], 917.33526856)
        for name, r in rows.items():
            if name.startswith("DELTA"):
                self.assertTrue(isclose(r["g_tables"]/r["H013"], 1e8))
            else:
                self.assertLess(abs(r["relative_to_H013"]), 6e-5)


if __name__ == "__main__":
    unittest.main()
