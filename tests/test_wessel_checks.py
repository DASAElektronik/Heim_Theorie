"""Independent invariants and regression checks for the Wessel comparison."""
import itertools
import json
import math
import unittest

import numpy as np

from scripts import audit_wessel_ground as ground, audit_wessel_slots as slots
from scripts import audit_wessel_transfer as transfer, heim_extended as eq
from scripts import wessel_grid as grid


def stored(name):
    file = grid.ROOT / "05_analysis" / f"wessel_{name}_results.json"
    return json.loads(file.read_text(encoding="utf-8"))


class GroundChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.states = [ground.Ground(r) for r in grid.read("wessel_inputs")["ground"]]
        cls.out = stored("ground")

    def test_appendix_thresholds(self):
        a = self.out["appendix"]
        self.assertEqual(a["constants"]["counts"]["match"], 24)
        self.assertEqual(a["coefficients"]["counts"], dict(match=24, near=4, miss=2))
        self.assertEqual((a["W0"]["counts"]["match"], a["W0"]["absolute"]), (20, 16))

    def test_scale_from_dimensionful_constants(self):
        hbar = 6.6260755e-34/(2*math.pi)
        G = 6.6732e-11
        mu = math.pi**.25*(3*math.pi*G*hbar)**(1/3)*math.sqrt(hbar/(3*eq.LIGHT*G))
        self.assertAlmostEqual(mu/1.78266270e-30*eq.PLUS, ground.SCALE*eq.UNIT, places=14)

    def test_snapshot_and_signed_charge(self):
        refs = dict(grid.read("wessel_tests")["ground"])
        self.assertEqual(len(refs), 21)
        for g in self.states:
            self.assertEqual(format(g.mass, ".8f"), refs[g.name])
            self.assertAlmostEqual(g.mass-g.legacy, g.q*eq.CHARGE*(1-eq.PLUS), places=11)

    def test_calibration_and_holdout(self):
        rows = self.out["masses"]["rows"]
        ordinary = [r for r in rows if not r["name"].startswith("DELTA")]
        self.assertEqual(len(ordinary), 17)
        for mode, n in (("corrected_1989", 0), ("fit17", 19), ("leave_one_out", 19),
                        ("proton_only", 17)):
            self.assertEqual(sum(abs(r["dE_eV"][mode]) <= 2 for r in rows), n)
        self.assertTrue(self.out["masses"]["common_17_at_2eV"]["overlap"])
        self.assertFalse(self.out["masses"]["common_17_at_half_digit"]["overlap"])
        self.assertEqual([r["name"] for r in rows if r["matches_table_I"] is False],
                         ["DELTA_++", "DELTA_0"])

    def test_sensitivity_direct_recalculation(self):
        for sweep in self.out["sensitivity"]["sweeps"]:
            loss = sum(((g.base+g.extra(g.z, sweep["factors"]))/g.empirical-1)**2
                       for g in self.states if g.empirical)
            self.assertAlmostEqual(loss, sweep["loss"], places=13)

    def test_all_lattice_rows(self):
        d = self.out["density"]
        self.assertEqual(sum(r["verified"] for r in d["published"]["rows"].values()), 18)
        self.assertEqual(d["published"]["common18"]["medians"], [0, 0, 0, 1, 10, 93, 951])
        self.assertEqual([v["common18"]["hit"] for v in d.values()], [1, 8, 2, 18, 0, 18, 14])
        self.assertEqual(d["H013_fit17"]["all_rows"]["unique"], 18)
        self.assertEqual(d["H013_fit17"]["rows"]["e_0"]["others_at_2eV"], 5)

    def test_full_term_electron(self):
        g = self.states[1]
        r = ground.density(g, g.mass, full=True)
        self.assertTrue(r["intended_at_2eV"])
        self.assertEqual(r["ranks_MeV"][0], 0)
        self.assertEqual(r["others_at_2eV"], 0)


class SearchChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = stored("slots")

    def test_local_grid_against_scalar_inequalities(self):
        limits = (10, 14, 17, 12)
        for q in (0, 1):
            g = grid.grid(1, q, limits, True)
            expected = set()
            for z in itertools.product(*(range(a, b) for a, b in zip(eq.OFFSETS[1], limits))):
                res = transfer.exc.base.zone_checks(1, q, z)
                if res["reachable"] and not res["failed"]:
                    expected.add(z)
            actual = {(u, v, w, d) for u, v, w, lo, hi in zip(*g[:5]) for d in range(lo, hi+1)}
            self.assertTrue(actual)
            self.assertEqual(actual, expected)

    def test_nearest_against_exhaustive_search(self):
        caps = (20, 15, 17, 13)
        for label in ((0, 1, 0), (1, 1, 1)):
            for local in (True, False):
                g = grid.grid(1, label[0], caps, local)
                masses = [b+slots.STEP*d+eq.shift(1, *label[1:], label[0])
                          for b, lo, hi in zip(g.base, g.lo, g.hi) for d in range(lo, hi+1)]
                for m in (100, 225.123, 350, 200000):
                    best, ceiling = slots.nearest(m, label, caps, local)
                    self.assertAlmostEqual(ceiling, max(masses))
                    self.assertAlmostEqual(abs(best["MeV"]-m), min(abs(x-m) for x in masses))

    def test_random_draws_and_variants(self):
        self.assertEqual(len(list(slots.random_sample())), 50)
        self.assertEqual(slots.enlarged(), (100, 70, 70, 40))
        for mode, hits in zip(("passed", "nominal", "extended", "local"),
                              ((8, 5, 28), (10, 8, 38), (11, 9, 42), (10, 9, 41))):
            d = self.out["variants"][mode]
            self.assertEqual(tuple(d[g]["summary"]["cumulative"][0]
                                   for g in ("tier1", "tier2", "background")), hits)
        self.assertTrue(self.out["verified"]["random_counts"])

    def test_degenerate_d0(self):
        check = self.out["verified"]
        self.assertEqual(check["mass_mismatches"], [])
        self.assertEqual(check["state_mismatches"], ["D0"])
        row = self.out["variants"]["passed"]["tier1"]["rows"][4]
        self.assertEqual(row["state_gap_eV"], 0)

        def exact(z):
            u, v, w, d = (a+b for a, b in zip(z, eq.OFFSETS[1]))
            return (u*(u+1))**2+2*v*(v+1)*(2*v+1)//3+2*w*(w+1)+4*d

        self.assertEqual(exact(row["best"]["state"][4:]), exact((26, 28, 45, 34)))

    def test_permutation_against_brute_force(self):
        matrix = [[1, 0, 1, 0], [1, 0, 1, 0], [1, 1, 1, 0], [0, 0, 0, 1]]
        counts = [0]*5
        for perm in itertools.permutations(range(4)):
            counts[sum(matrix[i][j] for i, j in enumerate(perm))] += 1
        self.assertEqual(slots.permutation(matrix)["histogram"], counts)

    def test_label_controls(self):
        v = self.out["variants"]["passed"]
        a, b = [v[k]["permutation"][0] for k in ("tier1", "tier2")]
        self.assertEqual(a["histogram"][8:10], [119750400, 359251200])
        self.assertEqual(a["at_least"], math.factorial(12))
        self.assertEqual(b["at_least"]*6, math.factorial(10)*5)
        for key in ("tier1", "tier2"):
            matrix = v[key]["cross_percent"]
            for t, item in zip(slots.LEVELS, v[key]["permutation"]):
                self.assertEqual(sum(item["histogram"]), math.factorial(len(matrix)))
                self.assertEqual(sum(r[i] <= t for i, r in enumerate(matrix)), item["observed"])

    def test_union_overlaps_and_clipping(self):
        lo = np.array([400., 150., 1., 300000.])
        hi = np.array([800., 300., 200., 400000.])
        p = slots.union_log(lo, hi)
        self.assertAlmostEqual(p, math.log(6)/math.log(2000))

    def test_log_probability_against_explicit_intervals(self):
        caps = (17, 12, 12, 9)
        g = grid.grid(1, 0, caps)
        masses = np.array([b+d*slots.STEP for b, lo, hi in zip(g.base, g.lo, g.hi)
                           for d in range(lo, hi+1)])
        for t, p in zip(slots.LEVELS, slots.coverage((0, 0, 0), caps, False)):
            self.assertAlmostEqual(p, slots.union_log(masses/(1+t/100), masses/(1-t/100)))


class TransferChecks(unittest.TestCase):
    def test_separate_neutral_search(self):
        d = stored("transfer")["mesons"]
        self.assertEqual((d["hits"], d["local"], d["any_local"]), (23, 7, 10))
        for r in d["rows"]:
            self.assertEqual(r["zones"][2]-r["zones"][3], r["KB"])
            self.assertGreaterEqual(r["in_window"], 1)
            self.assertEqual(r["ties"], 1)

    def test_degrees_of_freedom(self):
        fits = stored("transfer")["mesons"]["fits"]
        self.assertEqual(len(fits), 10)
        self.assertEqual(sum(f["dof"] == 0 for f in fits), 7)
        family = next(f for f in fits if f["P"] == f["Q"] == 0)
        self.assertEqual(family["dof"], 1)
        self.assertAlmostEqual(family["choices"][1]["max_df"], 6.5486e-5, places=9)

    def test_leave_one_out_curve_residuals(self):
        for fit in stored("transfer")["mesons"]["fits"]:
            for option in fit["choices"]:
                errors = option["leave_one_out_df"]
                self.assertEqual(len(errors), fit["n"] if fit["dof"] else 0)
                if errors:
                    self.assertGreaterEqual(max(errors.values()), option["max_df"])

    def test_disjoint_intervals(self):
        out = stored("transfer")["scales"]
        self.assertIsNone(out["S012"]["delta11"]["interval_keV"])
        h = out["H013"]
        self.assertLess(h["ground17"]["interval_keV"][1], h["delta11"]["interval_keV"][0])
        for x, y in zip(h["delta11"]["interval_keV"], transfer.rs.read("resonance_scale.json")["delta_step_keV"]):
            self.assertAlmostEqual(x, float(y), places=11)
        self.assertLess(max(abs(v) for v in h["dE_ground_at_ground_eV"].values()), .26)

    def test_neutral_all_multiples(self):
        for edition, expected in (("H013", [0, 0]), ("H014", [5, 9])):
            d = transfer.neutral(edition, 40)
            self.assertEqual(d, transfer.neutral(edition, 80))
            self.assertEqual(d["accessible"], expected)
            self.assertEqual(len(d["rows"]), 10)
            for r in d["rows"]:
                self.assertLess(abs(r["error_eV"]), 4644)

    def test_order_and_denominators(self):
        d = stored("transfer")["order25"]
        for key, hits in (("port", 1), ("reading", 0)):
            p = d[key]
            self.assertEqual(sum(p["generation"].values()), 21*25)
            self.assertEqual(len(p["rows"]), 22)
            self.assertEqual(sum(not r["source_states"] for r in p["rows"]), 10)
            self.assertEqual(p["summary"]["1"]["strict"]["cumulative"][0], hits)
            self.assertEqual(p["summary"]["2"]["strict"]["cumulative"][0], 0)


class PropagationChecks(unittest.TestCase):
    def test_only_two_source_masses_change(self):
        rows = stored("propagation")["rows"]
        self.assertEqual(len(rows), 12)
        self.assertTrue(all(r["port"]["q"] == 0 and r["charge"]["q"] == 2 for r in rows))
        changed = [r["N"] for r in rows if r["charge"]["target_MeV"] != r["manuscript_mass"]["target_MeV"]]
        self.assertEqual(changed, [134, 137])

    def test_direct_and_reselected_effect(self):
        d = stored("propagation")
        port = eq.coefficients(2, 2)
        alt = port._replace(n3=d["n3_print"])
        for r in d["rows"]:
            z = r["manuscript_mass"]["zones"]
            self.assertAlmostEqual(eq.energy(alt, *z)-eq.energy(port, *z),
                                   r["fixed_search"]["dM_MeV"], places=8)
        self.assertEqual(d["changes_after_new_search"]["zones"], 10)
        self.assertEqual(d["summary"]["fixed_stage77"]["over_50keV"], 10)
        self.assertEqual(d["summary"]["fixed_search"]["over_50keV"], 9)
        self.assertEqual(d["summary"]["replace_n3"]["joint"], 12)

    def test_unmodified_search_after_intervention(self):
        search = transfer.exc.base
        r = next(r for r in search.inputs() if r.N == 419 and r.P == 3)
        corrected = transfer.exc.selection.manuscript(r)
        a = search.search(corrected, (70, 100))
        b = search.search(corrected, (70, 100), n3=2.12190443)
        self.assertEqual(a["x"], (32, 44, 98, 36))
        self.assertEqual(b["x"], (32, 45, 69, 10))
        self.assertEqual(a, search.search(corrected, (70, 100)))


class LambdaChecks(unittest.TestCase):
    def test_rounding_and_fitted_intercept(self):
        r = stored("transfer")["lambda_curve"]
        self.assertEqual(round(r["fit_b"], 6), round(r["b"], 6))
        self.assertNotEqual(round(r["fit_b"], 7), round(r["b"], 7))
        self.assertNotEqual(round(r["fixed_a_fit_b"], 6), round(r["b"], 6))
        self.assertAlmostEqual(r["max_df"], .001361, places=6)

    def test_forward_and_bounds(self):
        d = stored("transfer")["lambda_curve"]
        self.assertEqual(len(d["rows"]), 16)
        self.assertEqual(sum(r["selected"] for r in d["rows"]), 12)
        self.assertEqual([r["N"] for r in d["rows"] if r["same_tuple"]], [54])
        self.assertEqual(d["max_same_tuples_at_any_b"], 5)
        self.assertEqual(d["widened_count"], 5)
        self.assertEqual(d["free_fit_witness"]["count"], 5)

    def test_independent_forward_witness(self):
        data = stored("transfer")["lambda_curve"]
        proof = data["free_fit_witness"]
        attained = []
        for r in data["rows"]:
            if not r["selected"]:
                continue
            n = r["N"]
            val = proof["a"]/(n+1)+proof["b"]
            low, high = r["b_bounds"]
            if low < val < high:
                attained.append(n)
        self.assertEqual(attained, proof["orders"])

    def test_curve_inequalities(self):
        # A horizontal line hits 3. No line can also hit the fourth strip.
        boxes = [(1, 0, 1), (2, 0, 1), (3, 0, 1), (4, 5, 6)]
        self.assertEqual(transfer.curve_cover(boxes)["count"], 3)
        diagonal = [(i, 1/(i+1)-.0001, 1/(i+1)+.0001) for i in range(1, 7)]
        self.assertEqual(transfer.curve_cover(diagonal)["count"], 6)

    def test_alternative_counts(self):
        result = stored("transfer")["lambda_alternatives"]
        self.assertEqual(result["first_excluded_u"], 33)
        for group, n, maximum, legal in (("twelve", 361, 8, 116), ("sixteen", 441, 9, 132)):
            sample = result["summary"][group]
            self.assertEqual(sample["open"]["candidates"], n)
            self.assertEqual(sample["open"]["maximum"], maximum)
            self.assertEqual(sample["restricted"]["candidates"], legal)
            self.assertEqual(sample["restricted"]["maximum"], 4)
            self.assertEqual(sample["restricted"]["formula_orders"], [54, 94])

    def test_alternative_candidates_and_limit(self):
        result = stored("transfer")["lambda_alternatives"]
        rows = {r.name: r for r in transfer.exc.base.inputs() if r.k == 2 and r.P == 0}
        c = eq.coefficients(2, 0)
        shift = eq.shift(2, 0, 1, 0)
        self.assertGreater(eq.energy(c, result["first_excluded_u"], 0, 0, 0)+shift,
                           max(r.mass for r in rows.values())+2)
        for r in result["rows"]:
            target = rows[r["name"]]
            for s in r["candidates"]:
                z = s["z"]
                self.assertLess(abs(eq.energy(c, *z)+shift-target.mass), 2)
                self.assertLessEqual(abs(c.n3*z[2]/2-z[3]-target.kb), .5)
                self.assertLess(s["left"], s["right"])

    def test_alternative_envelope_independent_sweep(self):
        result = stored("transfer")["lambda_alternatives"]
        for key in ("open", "restricted"):
            # Sweep one endpoint at a time, closing intervals before opening
            # others. Count distinct orders, never the number of tuples.
            events = sorted((s[field], direction, r["N"]) for r in result["rows"]
                            for s in r["candidates"] if key == "open" or not s["failed"]
                            for field, direction in (("left", 1), ("right", -1)))
            active, highest = {}, 0
            for _, direction, n in events:
                active[n] = active.get(n, 0)+direction
                highest = max(highest, sum(x > 0 for x in active.values()))
            self.assertEqual(highest, result["summary"]["sixteen"][key]["maximum"])
