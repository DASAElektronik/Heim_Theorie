"""Forward and inverse searches with manuscript charges and competing zone cuts."""
import argparse
from dataclasses import replace
from functools import lru_cache
import json
from math import exp
from pathlib import Path

import numpy as np

if __package__:
    from . import audit_resonance_search as base, heim_extended as eq
else:
    import audit_resonance_search as base
    import heim_extended as eq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "05_analysis/resonance_selection.json"
SOURCE = ROOT / "04_reconstruction/alpha_audit/resonance_sources.json"
DATA = json.loads(SOURCE.read_text(encoding="utf-8"))
GROUND = {entry[0]: entry[1] for entry in DATA["H013"]}
U_LIMIT = {1: 48, 2: 50}
MASS_WINDOW = 0.1
KB_WINDOW = 0.5


def manuscript(r):
    """Retain the port row identity. N, P and the mass never change."""
    cfg = DATA["changes_relative_to_S012"]
    if r.name.startswith("Σ"):
        z = cfg["sigma_charge_order"][r.charge+1]
        kb = cfg["sigma_2620_first_KB"] if r.name == "Σ(2620)⁻" else r.kb
        return replace(r, charge=z, kb=kb, name=r.name[:-1]+("⁻", "⁰", "⁺")[z+1])
    if r.name.startswith("Ξ") and r.charge:
        return replace(r, charge=cfg["xi_partner_for_epsilon_plus"], name=r.name[:-1]+"⁻")
    if r.name.startswith("Δ"):
        return replace(r, charge=cfg["delta_charge"], name=r.name+"⁺⁺")
    return r


def ground_name(r):
    """Ground partner under the family hypothesis of stage 67 (matter convention)."""
    if r.k == 1:
        if r.P == 0:
            return "eta" if base.family(r) == (0, 0) else None
        return {1: ("KAPPA_0", "KAPPA_+"), 2: ("pi_0", "pi_+-")}[r.P][abs(r.charge)]
    if r.name.startswith("Ξ"):
        return "XI_0" if not r.charge else "XI_-"
    if r.P == 0:
        return "LAMBDA"
    if r.P == 1:
        return "p" if r.charge else "n"
    if r.P == 2:
        return ("SIGMA_-", "SIGMA_0", "SIGMA_+")[r.charge+1]
    return "DELTA_++" if r.charge == 2 else "DELTA_0"


def check_9a(r, u):
    name = ground_name(r)
    if name is None:
        return None
    return 2*eq.UNIT*eq.coefficients(r.k, abs(r.charge)).n1*u**3 <= (r.P+1)*GROUND[name]


@lru_cache(maxsize=5)
def geometry(k, q):
    """Minimum d with exp(-beta*(d+1)) strictly below the available room."""
    u, v, w, E, bandwidth = base.grid(k, q, u_limit=U_LIMIT[k])
    a, b, rho = eq.coefficients(k, q).weights
    room = np.minimum(np.minimum(rho, a*(3*u*u+3*u+1)-b*v*v-bandwidth),
                      b*(2*v+1)-bandwidth)
    beta = eq.beta(k)
    dmin = np.maximum(0, np.floor(-np.log(room)/beta)).astype(np.int64)
    if np.any(np.exp(-beta*(dmin+1)) >= room) or np.any((dmin > 0) & (np.exp(-beta*dmin) < room)):
        raise ArithmeticError("Ambiguous last index at a numerical boundary")
    dmax = np.floor(bandwidth).astype(np.int64)
    allowed = ((b*v*(v+1)*(2*v+1) <= 6*a*u**3) & (rho*w*(w+1) <= 2*b*v*v)
               & (dmin <= dmax))
    return u, v, w, E, bandwidth, room, dmin, dmax, allowed


def states(r):
    for Q in range(r.k-1, r.k+8, 2):
        for h in (0, 1):
            W = eq.weight(r.k, r.P, Q, h, r.charge)
            if 0 < W <= 1e8:
                a, b = eq.excitation(r.k, r.P, h, r.charge)
                yield Q, h, W, W*(1+a*r.N/(r.N+1)+b*r.N)


def interval(k, q, x):
    """The lower end is open. The upper end is closed only if no earlier step clips it."""
    u, v, w, d = x
    a, b, rho = eq.coefficients(k, q).weights
    room = min(rho, a*(3*u*u+3*u+1)-b*v*v-rho*w, b*(2*v+1)-rho*w)
    low, high = exp(-eq.beta(k)*(d+1)), exp(-eq.beta(k)*d)
    return a*u**3+b*v*v+rho*w, low, high, room


def contains(k, q, x, T):
    origin, low, high, room = interval(k, q, x)
    return low < T-origin <= high and T-origin < room


def diagnostics(r, x, Q, h, W, T):
    k, q = r.k, abs(r.charge)
    _, _, low_w, d = x
    c = eq.coefficients(k, q)
    mass = eq.energy(c, *x)+eq.shift(k, r.P, Q, r.charge)
    dm, dk = mass-r.mass, c.n3*low_w/2-d-r.kb
    origin, _, _, room = interval(k, q, x)
    # This is deliberately the same untruncated midpoint as in the comparison.
    mid = exp(-eq.beta(k)*(d+.5))
    df = abs((origin+mid-T)/W)
    flags = base.zone_checks(k, q, x)
    return dict(x=x, Q=Q, h=h, dM=dm, dKB=dk, df=df, z0=df < .05,
                hit=abs(dm) <= MASS_WINDOW and abs(dk) <= KB_WINDOW,
                valid=flags["reachable"] and not flags["failed"],
                fixed=contains(k, q, x, T), midpoint_inside=mid < room,
                cost=abs(dm)+100*max(0, abs(dk)-.5))


def choose(r, candidates):
    if r.k == 1:
        good = [item for item in candidates if abs(item["dM"]) <= 1 and abs(item["dKB"]) <= .6]
        return min(good, key=lambda a: a["df"]) if good else min(candidates, key=lambda a: a["cost"])
    return min(candidates, key=lambda a: a["cost"]+50*a["df"])


def rank(r, strict):
    """Constrain d before finding one best occupation per Q, then rank as in S012."""
    k, q = r.k, abs(r.charge)
    u, v, w, E, bw, room, dmin, dmax, allowed = geometry(k, q)
    want = np.maximum(bw-r.kb, dmin)
    if strict:
        want = np.minimum(want, dmax)
    variants = []
    for d in (np.floor(want), np.ceil(want)):
        penalty = 100*np.maximum(0, np.abs(bw-d-r.kb)-.5)
        if strict:
            penalty[~allowed] = np.inf
        variants.append((E+4*eq.UNIT*d, penalty, d))
    winners = {}
    choices = []
    for Q, h, W, T in states(r):
        if Q not in winners:
            shift = eq.shift(k, r.P, Q, r.charge)
            opts = []
            for energy, penalty, d in variants:
                cost = np.abs(energy+shift-r.mass)+penalty
                i = int(cost.argmin())
                opts.append((float(cost[i]), i, int(d[i])))
            score, i, d0 = min(opts)
            bound = eq.energy(eq.coefficients(k, q), U_LIMIT[k], 0, 0, 0)+shift
            if bound <= r.mass+max(score, MASS_WINDOW):
                raise ArithmeticError(f"Increase first-index limit for {r.name} at Q={Q}, {bound=} {score=}")
            winners[Q] = (int(u[i]), int(v[i]), int(w[i]), d0)
        candidate = diagnostics(r, winners[Q], Q, h, W, T)
        if strict and not candidate["valid"]:
            raise ArithmeticError("Inconsistent admissibility at selected point")
        choices.append(candidate)
    return choose(r, choices)

def window(r):
    """Enumerate all d in the KB window, without pruning to one point per Q."""
    k, q = r.k, abs(r.charge)
    u, v, w, E, bw, room, dmin, dmax, allowed = geometry(k, q)
    low = np.maximum(dmin, np.ceil(bw-r.kb-KB_WINDOW)).astype(np.int64)
    high = np.floor(bw-r.kb+KB_WINDOW).astype(np.int64)
    # Include both d values even at an exact half-integer tie.
    energies = E+4*eq.UNIT*low
    offsets = {}
    matches = []
    for Q, h, W, T in states(r):
        if Q not in offsets:
            shift = eq.shift(k, r.P, Q, r.charge)
            offsets[Q] = []
            for extra in range(1+int(np.max(high-low))):
                delta = np.abs(energies+4*eq.UNIT*extra+shift-r.mass)
                keep = (low+extra <= high) & (delta <= MASS_WINDOW+1e-10)
                for i in np.flatnonzero(keep):
                    x = (int(u[i]), int(v[i]), int(w[i]), int(low[i])+extra)
                    offsets[Q].append(x)
        for x in offsets[Q]:
            case = diagnostics(r, x, Q, h, W, T)
            if case["hit"]:
                matches.append(case)
    return matches


def direct(r):
    matches = []
    family = None
    for Q, h, W, T in states(r):
        y = base.forward(r.k, r.P, r.charge, r.N, Q, h)
        x = y["x"]
        if x is not None and abs(y["mass"]-r.mass) <= MASS_WINDOW and abs(y["kb"]-r.kb) <= KB_WINDOW:
            matches.append((Q, h, x))
        if (Q, h) == base.family(r):
            family = dict(x=x, Q=Q, h=h, ground=ground_name(r), residual=y["delta"])
            if x is not None:
                family.update(diagnostics(r, x, Q, h, W, T))
                family["bound_9a"] = check_9a(r, x[0])
    if family is None:
        raise ArithmeticError("Family choice is outside the tested states")
    return matches, family


def compress(case):
    if case is None:
        return None
    return {k: v for k, v in case.items() if k != "cost"}


def audit(r):
    free = base.search(r, free_last=True)
    ref = next(t for t in states(r) if t[:2] == (free["Q"], free["kappa"]))
    raw = diagnostics(r, free["x"], *ref)
    by_room = rank(r, False)
    by_limits = rank(r, True)
    matches = window(r)
    forward, family = direct(r)
    inside = [(c["Q"], c["h"], c["x"]) for c in matches if c["fixed"]]
    if sorted(inside) != sorted(forward):
        raise ArithmeticError(f"Forward and inverse disagree for {r.name}")
    result = dict(name=r.name, charge=r.charge, kb=r.kb, raw=compress(raw),
                  reachable=compress(by_room), strict=compress(by_limits), family=compress(family))
    for label, good in (("all", matches), ("allowed", [m for m in matches if m["valid"]])):
        result[label] = dict(count=len(good), z0=sum(c["z0"] for c in good),
                             fixed=sum(c["fixed"] for c in good),
                             closest=compress(min(good, key=lambda a: a["df"], default=None)),
                             exact=[compress(c) for c in good if c["fixed"]])
    return result


def summarize(rows):
    out = dict(n=len(rows), negative=sum(r["kb"] < 0 for r in rows))
    for label in ("raw", "reachable", "strict", "family"):
        entries = [r[label] for r in rows if r[label]["x"] is not None]
        out[label] = dict(
            defined=len(entries), z0=sum(t["z0"] for t in entries),
            z0_valid=sum(t["valid"] and t["z0"] for t in entries),
            hit=sum(t["hit"] for t in entries),
            hit_z0=sum(t["hit"] and t["z0"] for t in entries),
            hit_z0_valid=sum(t["hit"] and t["z0"] and t["valid"] for t in entries),
            hit_valid=sum(t["hit"] and t["valid"] for t in entries),
            clipped_midpoint=sum(not t["midpoint_inside"] for t in entries))
        if label == "family":
            out[label]["all_bounds"] = sum(t["hit"] and t["valid"] and t["bound_9a"] is True
                                          for t in entries)
    for label in ("all", "allowed"):
        out[label] = {key: sum(r[label][key] > 0 for r in rows) for key in ("count", "z0", "fixed")}
    out["lost_by_ranking"] = [r["name"] for r in rows if r["allowed"]["z0"]
                              and not (r["strict"]["hit"] and r["strict"]["z0"])]
    out["gained_by_filter"] = [r["name"] for r in rows if r["strict"]["hit"] and r["strict"]["z0"]
                               and not (r["raw"]["hit"] and r["raw"]["valid"] and r["raw"]["z0"])]
    return out


def calculate():
    reference = json.loads(base.OUTPUT.read_text(encoding="utf-8"))["rows"]
    rows = []
    for r, old in zip(base.inputs(), reference, strict=True):
        port = audit(r)
        raw, stored = port["raw"], old["free_last"]
        if (old["name"] != r.name or list(raw["x"]) != stored["x"] or raw["Q"] != stored["Q"]
                or raw["h"] != stored["kappa"] or raw["z0"] != stored["z0"]):
            raise ArithmeticError("Check control row "+r.name)
        source = manuscript(r)
        item = dict(k=r.k, N=r.N, target_MeV=r.mass, port=port)
        if source != r:
            item["revised"] = audit(source)
        rows.append(item)
    groups = {}
    for k, key in [(1, "mesons"), (2, "baryons")]:
        pool = [r for r in rows if r["k"] == k]
        groups[key] = dict(port=summarize([r["port"] for r in pool]),
                           source=summarize([r.get("revised", r["port"]) for r in pool]))
    return dict(summary=groups, rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = base.rounded(calculate())
    payload = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored selection results differ")
    print(json.dumps(result["summary"], ensure_ascii=False))
