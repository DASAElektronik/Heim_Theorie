"""Recompute S012 ground masses, sensitivity and tuple counts independently."""
import argparse
from itertools import combinations
from math import exp
from statistics import median

import numpy as np

if __package__:
    from . import audit_extended_lifetimes as life, heim_extended as eq
    from .wessel_grid import NOMINAL, grid, publish, read
else:
    import audit_extended_lifetimes as life
    import heim_extended as eq
    from wessel_grid import NOMINAL, grid, publish, read

# constants.py 59-74, common light speed. Terms in the bracket are dimensionless.
SCALE = ((6.6260755e-34/eq.PLANCK)**(5/6) * (eq.GRAVITY/6.6732e-11)**(1/6)
         / (1.78266270e-30*eq.MEV_KG))
WINDOWS = (2, 100, 1000, 10000, 100000, 1000000, 10000000)


def tables():
    rows = {r[0]: (r[1], r[4]) for r in read("resonance_sources")["H013"]}
    for name, value in read("order_limit_inputs")["additional_MeV"].items():
        rows[name] = (float(value), None)
    return rows


class Ground:
    def __init__(self, row):
        name, eps, k, P, Q, h, x, self.empirical, _ = row
        if eps != 1:
            raise ValueError("Unsupported ground state")
        self.name, self.k = name, k
        _, charge = life.family(k, P, Q, h, x)
        self.charge, self.q = charge, abs(charge)
        self.args = (k, P, Q, h, self.q)
        self.W = eq.weight(k, P, Q, h, charge)
        self.z, _ = eq.decompose(k, self.q, self.W, port_ground=True)
        self.shift = eq.shift(k, P, Q, charge)
        self.base = eq.energy(eq.coefficients(k, self.q), *self.z)+self.shift
        self.mass = self.base + self.extra(self.z)
        self.legacy = self.mass + self.q*eq.CHARGE*(eq.PLUS-1)
        self.nmps = [x-y for x, y in zip(self.z, eq.OFFSETS[k])]

    def extra(self, zones, factors=(1, 1, 1)):
        return eq.UNIT*life.coupling(*self.args, zones, self.W, factors=factors)


def appendix(states, refs):
    """Count absolute and relative tolerances separately, then apply S012's OR."""
    original = read("order_limit_inputs")

    def assess(values, tol):
        rows = {}
        for label, (actual, value) in values.items():
            error = abs(actual-value)
            rel = error/abs(value)
            status = "match" if min(error, rel) < tol else (
                "near" if error < 100*tol or rel < 1e-4 else "miss")
            rows[label] = dict(difference=round(actual-value, 12), status=status,
                               absolute=error < tol, relative=rel < tol)
        return dict(n=len(rows), tolerance=tol, absolute=sum(r["absolute"] for r in rows.values()),
                    counts={s: sum(r["status"] == s for r in rows.values())
                            for s in ("match", "near", "miss")}, rows=rows)

    values = {}
    for q, k in ((1, 0), (1, 1), (1, 2), (2, 2)):
        suffix = f"_{q},{k}" if k else ""
        for letter, v in (("η", eq.eta(q, k)), ("θ", eq.theta(eq.eta(q, k)))):
            label = letter+suffix
            values[label] = v, refs["symbols"][label]
    for label, v in (("α_+", eq.PLUS), ("α_-", eq.MINUS)):
        values[label] = v, refs["symbols"][label]
    for k, row in enumerate(refs["Q_B_H_A"], 1):
        H, B = eq.constants(k)
        i, j, l, _ = eq.OFFSETS[k]
        factor = i**3+j*j+l*exp(k-1)/k+exp((1-2*k)/3)-(k-1)*H
        params = (*eq.OFFSETS[k], B, H, 8*H*factor/(2-k+8*H*(k-1)))
        for key, x, y in zip(("n", "m", "p", "sigma", "B", "H", "A"), params, row, strict=True):
            values[f"{key}({k})"] = x, y
    ni = {}
    for k, q, n4 in refs["k_q_N4"]:
        numbers = next(r[2:] for r in original["coeff"] if r[:2] == [k, q])
        mass = next(r[2:] for r in original["mass_coeff"] if r[:2] == [k, q])
        for i, (x, y) in enumerate(zip(eq.coefficients(k, q), [*numbers, n4, *mass], strict=True), 1):
            ni[f"N{i}({k},{q})"] = x, float(y)
    w = {r[0]: float(r[-2]) for r in original["ground"]}
    return dict(constants=assess(values, 1e-6), coefficients=assess(ni, 1e-6),
                W0=assess({g.name: (g.W, w[g.name]) for g in states}, 1e-4))


def sensitivity(states):
    """The mass is affine in these three multipliers at fixed W, zones and q."""
    states = [g for g in states if g.empirical > 0]
    slopes = np.array([[(g.extra(g.z, 1+axis)-g.extra(g.z))/g.empirical
                        for axis in np.eye(3)] for g in states])
    offset = np.array([g.mass/g.empirical-1 for g in states])

    def loss(changes):
        return float(np.sum((offset + slopes @ changes)**2))

    sweeps = []
    for n, span, steps in ((1, .1, 201), (2, .05, 41)):
        for axes in combinations(range(3), n):
            x = np.zeros(3)
            values = np.linspace(-span, span, steps)
            best = (float("inf"), [])
            for cell in np.ndindex(*(steps,)*n):
                x[list(axes)] = values[list(cell)]
                best = min(best, (loss(x), (1+x).tolist()))
            sweeps.append(dict(axes=axes, loss=round(best[0], 14),
                               factors=[round(y, 6) for y in best[1]]))
    return dict(n=len(states), baseline=round(loss(np.zeros(3)), 14),
                order=["fourth_root_2", "pi_over_e_squared", "four_pi_over_root"],
                affected=[int(np.count_nonzero(s)) for s in slopes.T], sweeps=sweeps)


def mass_comparison(states, refs):
    table = tables()
    ratios = {g.name: table[g.name][0]/g.mass for g in states if not g.name.startswith("DELTA")}
    # full_reproduction.py uses all non-Delta targets to estimate this coefficient.
    fit = sum(ratios.values())/len(ratios)
    rows = []
    for g in states:
        m, reported = table[g.name]
        secondary = float(refs["secondary_delta_MeV"].get(g.name, m))
        loo = ((sum(ratios.values())-ratios[g.name])/(len(ratios)-1)
               if g.name in ratios else fit)
        values = dict(legacy_2006=g.legacy, corrected_2006=g.mass,
                      legacy_1989=g.legacy*SCALE, corrected_1989=g.mass*SCALE,
                      fit17=g.mass*fit, leave_one_out=g.mass*loo, proton_only=g.mass*ratios["p"])
        rows.append(dict(name=g.name, port_MeV=round(g.mass, 10), H013_MeV=m,
                         reference_match=format(g.mass, ".8f") == dict(refs["ground"])[g.name],
                         nmps=g.nmps, matches_table_I=g.nmps == reported if reported else None,
                         dE_eV={k: round((v-m)*1e6, 5) for k, v in values.items()},
                         dE_fit17_S012_eV=round((g.mass*fit-secondary)*1e6, 5)))

    def interval(tol):
        ends = [(name, (table[name][0]+sgn*tol*1e-6)/g.mass)
                for sgn in (-1, 1) for g in states if (name := g.name) in ratios]
        n = len(ratios)
        lower = max(ends[:n], key=lambda v: v[1])
        upper = min(ends[n:], key=lambda v: v[1])
        return dict(lower=lower, upper=upper, overlap=lower[1] <= upper[1])

    counts = {k: sum(abs(r["dE_eV"][k]) <= 2 for r in rows) for k in rows[0]["dE_eV"]}
    summary = dict(matches_port=sum(r["reference_match"] for r in rows),
                   H013_within_2eV=counts,
                   S012_fit_within_2eV=sum(abs(r["dE_fit17_S012_eV"]) <= 2 for r in rows))
    return dict(summary=summary, scale_1989=SCALE, scale_fit17=fit,
                scale_proton=ratios["p"], common_17_at_2eV=interval(2),
                common_17_at_half_digit=interval(.005), rows=rows)


def density(g, target, scale=1, *, full=False, signed=False, local=False):
    """All positive masses, no uniqueness assumption. Count tuples, including ties.

    The additional diagnostic holds W fixed at W(0) for all trial tuples.
    Only the intended tuple comes from decomposing this particular W.
    """
    u, v, w, lo, hi, base = grid(g.k, g.q, NOMINAL, local, signed)
    base = base+g.shift
    # Tabulate the non-polynomial contribution as a function of w,d only.
    width, height = NOMINAL[2:]
    delta = np.empty((height, width))
    for d in range(height):
        zones = (0, 0, np.arange(width, dtype=float), d)
        delta[d] = 4*eq.UNIT*d + (g.extra(zones) if full else 0)
    # Restrict the large Cartesian product by a rigorous bound. If fewer
    # than two candidates remain close, fall back to the full grid.
    total = int(np.sum(hi-lo+1))
    low, high = delta.min(), delta.max()
    uncertain = base+low <= 0
    if np.any(uncertain):
        for d in range(height):
            idx = uncertain & (lo <= d) & (hi >= d)
            total -= int(np.count_nonzero(base[idx]+delta[d, w[idx]] <= 0))
    close = ((base+low)*scale <= target+10) & ((base+high)*scale >= target-10)

    def distances(mask):
        ds = np.arange(height)
        z = (base[mask, None]+delta[:, w[mask]].T)*scale
        return np.abs(z[(z > 0) & (lo[mask, None] <= ds) & (hi[mask, None] >= ds)]-target)

    dist = distances(close)
    if np.count_nonzero(dist <= 10) < 2:
        dist = distances(np.ones(len(base), dtype=bool))
    top = sorted(np.partition(dist, 1)[:2])
    counts = [int(np.count_nonzero(dist <= t*1e-6)) for t in WINDOWS]
    x, y, z, t = g.z
    inside = bool(np.any((u == x) & (v == y) & (w == z) & (lo <= t) & (hi >= t)))
    hit = inside and abs((g.mass if full else g.base)*scale-target) <= 2e-6
    return dict(target_MeV=round(target, 10), total=total,
                ranks_MeV=[round(float(r), 12) for r in top], counts=counts,
                intended_in_grid=inside, intended_at_2eV=hit, others_at_2eV=counts[0]-int(hit))


def lattice(states, refs, fit):
    expected = {r[0]: r[1:] for r in refs["density"]}
    table = tables()
    variants = {}
    for mode in ("published", "restore_phi", "negative_only", "include_negative", "H013_1989",
                 "H013_fit17", "H013_fit17_local"):
        rows = {}
        for g in states:
            if mode == "published" and g.name not in expected:
                continue
            target = table[g.name][0] if mode.startswith("H013") else g.mass
            scale = SCALE if mode == "H013_1989" else fit if "fit17" in mode else 1
            r = density(g, target, scale, full=mode not in ("published", "negative_only"),
                        signed=mode not in ("published", "restore_phi"), local=mode.endswith("local"))
            if mode == "published":
                m, a, b, total, counts = expected[g.name]
                r["verified"] = (format(target, ".7f") == m and r["total"] == total
                                 and r["counts"] == counts and
                                 [format(y, ".3e") for y in r["ranks_MeV"]] == [a, b])
            rows[g.name] = r

        def summarize(values):
            return dict(n=len(values), present=sum(r["intended_in_grid"] for r in values),
                        hit=sum(r["intended_at_2eV"] for r in values),
                        unique=sum(r["intended_at_2eV"] and r["others_at_2eV"] == 0 for r in values),
                        medians=[median(col) for col in zip(*(r["counts"] for r in values))])

        variants[mode] = dict(common18=summarize([rows[name] for name in expected]),
                              all_rows=summarize(list(rows.values())), rows=rows)
    return variants


def calculate():
    refs = read("wessel_tests")
    states = [Ground(r) for r in read("wessel_inputs")["ground"]]
    masses = mass_comparison(states, refs)
    return dict(masses=masses, appendix=appendix(states, refs["appendix"]),
                sensitivity=sensitivity(states), windows_eV=WINDOWS,
                density=lattice(states, refs, masses["scale_fit17"]))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = calculate()
    publish("wessel_ground", result, args.write)
    print(result["masses"]["summary"])
    print({k: v["common18"]["hit"] for k, v in result["density"].items()})
