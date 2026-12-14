"""Independent, cache-free cross-check of the two resonance searches at 887848b."""
import argparse
from dataclasses import dataclass
from functools import lru_cache
import json
from math import ceil, exp, sqrt
from pathlib import Path

import numpy as np

if __package__:
    from . import heim_extended as eq
else:
    import heim_extended as eq

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "04_reconstruction/alpha_audit/wessel_inputs.json"
OUTPUT = ROOT / "05_analysis/resonance_search_results.json"
LIMITS = {1: (32, 32, 48, 32), 2: (50, 70, 100, 50)}


@dataclass(frozen=True)
class Target:
    k: int
    name: str
    P: int
    charge: int
    N: int
    kb: int
    mass: float
    ref_Q: int
    ref_kappa: int
    ref_df: float
    ref_z0: bool


def inputs():
    return [Target(*r) for r in json.loads(INPUT.read_text(encoding="utf-8"))["resonances"]]


def _coefficients(k, q, n3):
    """Optional one-coefficient intervention for the Delta propagation test."""
    c = eq.coefficients(k, q)
    return c if n3 is None else c._replace(n3=n3)


@lru_cache(maxsize=12)
def grid(k, q, m_limit=None, p_limit=None, *, u_limit=None, n3=None):
    """Enumerate exactly the positive capacities for the first three indices."""
    c = _coefficients(k, q, n3)
    a, b, rho = c.weights
    indices = []
    for u in range(u_limit or LIMITS[k][0]):
        capacity = a*((u+1)**3-u**3)
        vmax = ceil(sqrt(capacity/b))
        for v in range(min(vmax, m_limit or vmax)):
            room = min(b*(2*v+1), capacity-b*v*v)
            wmax = ceil(room/rho)
            indices.extend((u, v, w) for w in range(min(wmax, p_limit or wmax))
                           if rho*w < room)
    u, v, w = np.asarray(indices, dtype=np.int64).T
    return u, v, w, eq.energy(c, u, v, w, 0), rho*w


def zone_checks(k, q, x, *, n3=None):
    """Existence of a nonempty interval in (16), plus separate tests (9b-d)."""
    u, v, w, d = x
    a, b, rho = _coefficients(k, q, n3).weights
    room = min(rho, a*(3*u*u+3*u+1)-b*v*v-rho*w, b*(2*v+1)-rho*w)
    checks = [b*v*(v+1)*(2*v+1) <= 6*a*u**3,
              rho*w*(w+1) <= 2*b*v*v, d <= rho*w]
    return dict(reachable=room > exp(-eq.beta(k)*(d+1)),
                failed=[code for code, ok in zip(("9b", "9c", "9d"), checks) if not ok])


def search(row, limits=(None, None), *, free_last=False, n3=None):
    """Target-guided search. The final index minimises a convex piecewise linear score.

    Only floor and ceil of rho*w - KB can win after clipping. Moving one step
    farther costs at least 50 and changes the mass term by at most 4*UNIT.
    """
    k, P, charge = row.k, row.P, row.charge
    q = abs(charge)
    u, v, w, mass0, bandwidth = grid(k, q, *limits, n3=n3)
    dmax = LIMITS[k][3]-1
    if free_last:
        # Post hoc diagnostic. For any u,v,w the score increases above this d.
        dmax = max(0, ceil(float(bandwidth.max())-row.kb))
    desired = (bandwidth-row.kb).clip(0, dmax)
    d = np.floor(desired)
    candidates = []
    for choice in (d, np.ceil(desired)) if np.any(desired != d) else (d,):
        unshifted = mass0+4*eq.UNIT*choice
        penalty = 100*np.maximum(0, np.abs(bandwidth-choice-row.kb)-.5)
        candidates.append((unshifted, penalty, choice))
    choices = []
    first_excluded = []
    for Q in range(k-1, k+8, 2):
        weights = [(h, eq.weight(k, P, Q, h, charge)) for h in (0, 1)]
        offset = eq.shift(k, P, Q, charge)
        best = None
        for unshifted, penalty, last in candidates:
            cost = np.abs(unshifted+offset-row.mass)+penalty
            i = int(cost.argmin())
            pick = (float(cost[i]), i, int(last[i]), float(unshifted[i]+offset))
            if best is None or pick < best:
                best = pick
        score, i, d0, mass = best
        x = tuple(map(int, (u[i], v[i], w[i], d0)))
        kb = float(bandwidth[i]-d0)
        # No omitted u can improve this Q if its first term alone exceeds
        # target plus best cost (after accounting for the constant offset).
        first = eq.energy(_coefficients(k, q, n3), LIMITS[k][0], 0, 0, 0)+offset
        first_excluded.append(first-row.mass-score)
        a, b, rho = _coefficients(k, q, n3).weights
        t = a*x[0]**3 + b*x[1]**2 + rho*x[2] + exp(-eq.beta(k)*(d0+.5))
        for h, W in weights:
            if not 0 < W <= 1e8:
                continue
            A, B = eq.excitation(k, P, h, charge)
            df = abs(t/W-1 - (A*row.N/(row.N+1)+B*row.N))
            choices.append(dict(Q=Q, kappa=h, x=x, kb=kb, mass=mass, score=score,
                                df=df, z0=df < .05))
    by_mass = min(choices, key=lambda a: a["score"])
    if k == 1:
        eligible = [r for r in choices if abs(r["mass"]-row.mass) <= 1 and abs(r["kb"]-row.kb) <= .6]
        selected = min(eligible, key=lambda r: r["df"]) if eligible else by_mass
    else:
        selected = min(choices, key=lambda r: r["score"]+50*r["df"])
    if free_last and min(first_excluded) <= 0:
        raise ArithmeticError("Need a larger first-index limit")
    return dict(**selected, **zone_checks(k, q, selected["x"], n3=n3),
                mass_only_dM=by_mass["mass"]-row.mass, mass_only_dKB=by_mass["kb"]-row.kb)


def family(row):
    if row.k == 1:
        if row.name in ("ω(783)", "Φ(1019)", "ω(1675)"):
            return 2, 1  # alternative eta assignment separately reported
        return 0, int(row.P == 1)
    return (3 if row.P == 3 else 1), int(row.name.startswith("Ξ"))


def forward(k, P, charge, N, Q, h):
    """No target mass, target bandwidth or classified Q is available here."""
    W = eq.weight(k, P, Q, h, charge)
    a, b = eq.excitation(k, P, h, charge)
    t = W*(1+a*N/(N+1)+b*N)
    q = abs(charge)
    x, delta = eq.decompose(k, q, t)
    result = dict(Q=Q, kappa=h, x=x, delta=delta, T=t)
    if x is None:
        return result
    c = eq.coefficients(k, q)
    return dict(**result, kb=c.n3*x[2]/2-x[3], mass=eq.energy(c, *x)+eq.shift(k, P, Q, charge),
                **zone_checks(k, q, x))


def trace(row):
    small = search(row, LIMITS[row.k][1:3])
    wide = search(row)
    agrees = (small["Q"] == row.ref_Q and small["kappa"] == row.ref_kappa
              and small["z0"] == row.ref_z0 and abs(small["df"]-row.ref_df) <= .00005001)
    out = dict(name=row.name, k=row.k, N=row.N, P=row.P, charge=row.charge,
               target_mass=row.mass, target_kb=row.kb, baseline_verified=agrees,
               default=small, expanded=wide, free_last=search(row, free_last=True))
    profiles = {"family": family(row)}
    if row.k == 1 and row.P == 0:
        profiles["eta"] = (0, 0)
    for name, (Q, h) in profiles.items():
        f = forward(row.k, row.P, row.charge, row.N, Q, h)
        if f["x"] is not None:
            f.update(dM=f["mass"]-row.mass, dKB=f["kb"]-row.kb)
        out[name] = f
    return out


def summary(rows):
    counts = dict(total=len(rows), baseline_verified=sum(r["baseline_verified"] for r in rows))
    for mode in ("default", "expanded", "free_last"):
        entries = [r[mode] for r in rows]
        counts[mode] = dict(z0=sum(a["z0"] for a in entries),
                            reachable=sum(a["reachable"] for a in entries),
                            z0_reachable=sum(a["z0"] and a["reachable"] for a in entries),
                            z0_and_9bcd=sum(a["z0"] and a["reachable"] and not a["failed"] for a in entries),
                            kb_within_half=sum(abs(a["mass_only_dKB"]) <= .5 for a in entries),
                            mass_within_two=sum(abs(a["mass_only_dM"]) < 2 for a in entries))
    counts["changed_last"] = sum(r["expanded"]["x"] != r["free_last"]["x"] for r in rows)
    counts["gained"] = sum(r["expanded"]["z0"] and not r["default"]["z0"] for r in rows)
    counts["lost"] = sum(r["default"]["z0"] and not r["expanded"]["z0"] for r in rows)
    for profile in ("family", "eta"):
        selected = [r for r in rows if profile in r]
        if not selected:
            continue
        valid = [r[profile] for r in selected if r[profile]["x"] is not None]
        hits = [a for a in valid if abs(a["dM"]) <= .1 and abs(a["dKB"]) <= .5]
        counts[profile] = dict(total=len(selected), defined=len(valid), joint=len(hits),
                               kb=sum(abs(a["dKB"]) <= .5 for a in valid),
                               mass=sum(abs(a["dM"]) <= .1 for a in valid),
                               joint_and_9bcd=sum(not a["failed"] for a in hits),
                               same_zones=sum(r[profile]["x"] == r["expanded"]["x"] for r in selected))
    return counts


def calculate():
    rows = [trace(r) for r in inputs()]
    groups = {name: summary([r for r in rows if r["k"] == k])
              for k, name in [(1, "mesons"), (2, "baryons")]}
    return dict(summary=groups, rows=rows)


def rounded(item):
    if isinstance(item, dict):
        return {key: rounded(value) for key, value in item.items()}
    if isinstance(item, (list, tuple)):
        return [rounded(v) for v in item]
    if isinstance(item, float):
        return float(format(item, ".10g"))
    return item


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = cli.parse_args()
    result = rounded(calculate())
    payload = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUTPUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUTPUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored search results differ")
    print(json.dumps(result["summary"], ensure_ascii=False))
