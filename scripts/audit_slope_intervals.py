"""Inverse intervals of b from J0033 with a fixed, no tuning of the forward model."""
import argparse
from collections import defaultdict
from functools import lru_cache
import json
from math import ceil, e, exp, floor, sqrt
from pathlib import Path

import numpy as np

if __package__:
    from . import audit_order_limit as order, heim_extended as eq
else:
    import audit_order_limit as order
    import heim_extended as eq

exc, sel = order.exc, order.exc.selection
OUT = Path(__file__).resolve().parents[1] / "05_analysis/slope_intervals.json"
DATA = json.loads(order.INPUT.read_text(encoding="utf-8"))
N123 = {(k, q): tuple(map(float, c)) for k, q, *c in DATA["coeff"]}
N56 = {(k, q): tuple(map(float, c)) for k, q, *c in DATA["mass_coeff"]}
CHARGE = order.UNIT*4*float(DATA["alpha_minus"])/float(exc.PRINT["alpha_plus"])
STOP = 48


def slope(target, W, a, N):
    return (target/W-1)/N-a/(N+1)


def required_by_limit(row):
    rec = row["print_real"]
    N, a = row["target"], rec["reading"]["a"]
    return [slope(rec["value"], row["W"], a, j) for j in (N+1, N)]+[True]


def contains(bounds, x):
    lo, hi, closed = bounds
    return lo < x < hi or (closed and lo < x == hi)


def intersection(a, b):
    """Lower ends are always open. Upper ends can be clipped by an earlier zone."""
    low, high = max(a[0], b[0]), min(a[1], b[1])
    if low >= high:
        return None
    return [low, high, contains(a, high) and contains(b, high)]


def common(groups):
    if not groups:
        return []
    active = groups[0]
    for group in groups[1:]:
        active = [v for a in active for b in group if (v := intersection(a, b)) is not None]
        if not active:
            break
    return active


@lru_cache(maxsize=5)
def prefixes(k, q):
    n1, n2, n3 = N123[k, q]
    b, rho = 1.5*n2, n3/2
    triples = []
    for u in range(STOP):
        cap = n1*((u+1)**3-u**3)
        for v in range(ceil(sqrt(cap/b))):
            available = min(cap-b*v*v, b*(2*v+1))
            for w in range(ceil(available/rho)):
                room = min(rho, available-rho*w)
                if room > 0:
                    triples.append((u, v, w, room))
    u, v, w, room = np.asarray(triples, dtype=float).T
    energy = order.UNIT*(n1*(u*(u+1))**2+n2*v*(v+1)*(2*v+1)+n3*w*(w+1))
    value = n1*u**3+b*v**2+rho*w
    return u, v, w, room, energy, value


def intervals(r, ground, width):
    k, P, q, Q = r.k, r.P, abs(r.charge), ground["Q"]
    n1, _, n3 = N123[k, q]
    n5, n6 = N56[k, q]
    shift = order.UNIT*(P*(-1)**(P+Q)*(P+Q)*n5+Q*(P+1)*n6)+q*CHARGE
    if order.UNIT*n1*(STOP*(STOP+1))**2+shift <= r.mass+width:
        raise ArithmeticError("Increase first index")
    u, v, w, room, E, value = prefixes(k, q)
    desired = n3*w/2-r.kb
    first = np.maximum(0, np.ceil(desired-.5))
    last = np.floor(desired+.5)
    ranges = []
    for d in (first, first+1):
        err = E+4*order.UNIT*d+shift-r.mass
        for i in np.flatnonzero((d <= last) & (np.abs(err) <= width)):
            x = [int(z[i]) for z in (u, v, w, d)]
            lo = exp(-eq.beta(k)*(x[3]+1))
            hi = exp(-eq.beta(k)*x[3])
            if lo >= room[i]:
                continue
            bounds = [slope(float(value[i]+end), ground["W"], ground["print_real"]["reading"]["a"], r.N)
                      for end in (lo, min(hi, room[i]))]
            if bounds[1] <= bounds[0]:
                raise ArithmeticError(f"Unresolved interval at {r.name} {x}")
            bounds.append(bool(hi < room[i]))
            ranges.append(dict(x=x, interval=bounds, dM=float(err[i]), dKB=float(desired[i]-d[i])))
    return ranges


def summarize(ground, series):
    cap = required_by_limit(ground)
    b = ground["print_real"]["reading"]["b"]
    items = [[v["interval"] for v in r["ranges"]] for r in series]
    present = [group for group in items if group]
    overlap = common(items)
    return dict(limit=cap, b=b, count=len(items), nonempty=len(present),
                compatible=sum(any(intersection(cap, v) for v in group) for group in items),
                predicted=sum(any(contains(v, b) for v in group) for group in items),
                intersection=overlap, intersection_if_nonempty=common(present),
                intersection_with_limit=common([overlap, [cap]]))


def addendum(ground, series):
    """Post hoc check restricted to the two charged k=1, kappa=1 entries."""
    rec = ground["print_real"]
    term = 2*e*(1-eq.X)**2/eq.X**2
    out = {}
    for j, name in enumerate(("as_read", "omit", "reverse")):
        b = rec["reading"]["b"]+j*term
        L = order.order(rec["value"], ground["W"], rec["reading"]["a"], b)
        matches = [r["name"] for r in series if any(contains(v["interval"], b) for v in r["ranges"])]
        out[name] = dict(b=b, L=L, matching=matches)
    return out


def calculate():
    ground = {r["name"]: r for r in order.calculate()["rows"]}
    groups = defaultdict(list)
    sigma_wide = defaultdict(list)
    for r in map(sel.manuscript, sel.base.inputs()):
        name = sel.ground_name(r) or "eta"
        g = ground[name]
        for width, out in ((.1, groups), (.5, sigma_wide)):
            if width == .5 and (r.k, r.P) != (2, 2):
                continue
            out[name].append(dict(name=r.name, order=r.N, target_MeV=r.mass, target_kb=r.kb,
                                  ranges=intervals(r, g, width)))
    summary = {k: summarize(ground[k], v) for k, v in groups.items()}
    wider = {k: summarize(ground[k], v) for k, v in sigma_wide.items()}
    extra = {k: addendum(ground[k], groups.get(k, [])) for k in ("KAPPA_+", "miu_-")}
    return dict(summary=summary, sigma_wider=wider, addendum=extra, groups=groups, sigma_half=sigma_wide)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = calculate()
    payload = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored slope intervals differ")
    print(json.dumps(result["summary"], ensure_ascii=False))
