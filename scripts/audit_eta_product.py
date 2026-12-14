"""Data-derived eta product. Test all intervals, then eliminate b for the 12 Delta rows."""
import argparse
from dataclasses import replace
from itertools import product
import json
from math import comb, floor, log, prod, sqrt
from pathlib import Path

if __package__:
    from . import audit_slope_intervals as inv
else:
    import audit_slope_intervals as inv

eq = inv.eq
OUT = Path(__file__).resolve().parents[1] / "05_analysis/eta_product_results.json"
ETA_PRODUCT = eq.eta(1, 1)*eq.eta(1, 2)


def new_a(ground):
    k, P, q = ground["k"], ground["P"], abs(ground["charge"])
    a = ground["print_real"]["reading"]["a"]
    if k == 1 or P < 2:
        return a
    if ground["kappa"] != 0:
        raise ArithmeticError("This change assumes T=1")
    return a+(k-1)*comb(P, 2)*(eq.eta(1, 1)-ETA_PRODUCT)/eq.eta(q, k)**2.5


def translate(interval, shift):
    return [interval[0]-shift, interval[1]-shift, interval[2]]


def family(ground, series):
    A = new_a(ground)
    original = ground["print_real"]["reading"]
    shift = A-original["a"]
    cap = inv.required_by_limit(ground)
    cap[0] -= shift/(ground["target"]+2)
    cap[1] -= shift/(ground["target"]+1)
    groups = [[translate(t["interval"], shift/(v["order"]+1)) for t in v["ranges"]]
              for v in series]
    overlap = inv.common(groups)
    return dict(a=A, b=original["b"], limit=cap, intersection=overlap,
                with_limit=inv.common([overlap, [cap]]),
                compatible=sum(any(inv.intersection(cap, v) for v in g) for g in groups),
                predicted=sum(any(inv.contains(v, original["b"]) for v in g) for g in groups)), groups


def region(ground, series, selection, include_limit):
    """Eliminate b via all lower-vs-upper inequalities. All lower edges are open."""
    lows, highs = [], []
    for row, choice in zip(series, selection, strict=True):
        low, high, _ = row["ranges"][choice]["interval"]
        x = 1/(row["order"]+1)
        lows.append((low, x))
        highs.append((high, x))
    if include_limit:
        low, high, _ = inv.required_by_limit(ground)
        lows.append((low, 1/(ground["target"]+2)))
        highs.append((high, 1/(ground["target"]+1)))
    start, stop = -float("inf"), float("inf")
    for (lo, x), (hi, y) in product(lows, highs):
        if x == y:
            if lo >= hi:
                return None
        elif y > x:
            stop = min(stop, (hi-lo)/(y-x))
        else:
            start = max(start, (hi-lo)/(y-x))
        if start >= stop:
            return None
    a0 = ground["print_real"]["reading"]["a"]
    # Both envelopes decrease, so the infimum/supremum of b are at opposite edges.
    return dict(a_bounds=[a0+start, a0+stop],
                b_bounds=[max(b-x*stop for b, x in lows), min(b-x*start for b, x in highs)],
                candidate_indices=list(selection))


def regions(ground, series, include_limit=False):
    choices = [range(len(t["ranges"])) for t in series]
    return [r for pick in product(*choices) if (r := region(ground, series, pick, include_limit))]


def forward_delta(ground, a, b, N):
    """Scalar sign changes. Neither target M nor target KB enters this calculation."""
    n1, n2, n3 = inv.N123[2, 2]
    n5, n6 = inv.N56[2, 2]
    t = ground["W"]*(1+a*N/(N+1)+b*N)
    u = floor((t/n1)**(1/3))
    v = floor(sqrt((t-n1*u**3)/(1.5*n2)))
    rest = t-n1*u**3-1.5*n2*v**2
    w = floor(rest/(n3/2))
    rest -= n3*w/2
    if not 0 < rest <= 1:
        return None
    d = floor(-log(rest)/eq.beta(2))
    energy = (n1*(u*(u+1))**2+n2*v*(v+1)*(2*v+1)+n3*w*(w+1)+4*d+18*n5+12*n6)
    rules = {"9a": 2*inv.order.UNIT*n1*u**3 <= 4*ground["mass"],
             "9b": n2*v*(v+1)*(2*v+1) <= 4*n1*u**3,
             "9c": n3*w*(w+1) <= 6*n2*v**2, "9d": d <= n3*w/2}
    return dict(x=[u, v, w, d], kb=n3*w/2-d, mass=inv.order.UNIT*energy+2*inv.CHARGE,
                failed=[code for code, ok in rules.items() if not ok])


def delta_checks(ground, series, groups, a):
    overlap, = inv.common(groups)
    b = sum(overlap[:2])/2
    evidence = []
    for i, t in enumerate(series):
        result = forward_delta(ground, a, b, t["order"])
        if result is None:
            raise ArithmeticError("No direct solution at the interior point")
        reduced, = inv.common(groups[:i]+groups[i+1:])
        test = forward_delta(ground, a, sum(reduced[:2])/2, t["order"])
        hit = (test is not None and abs(test["mass"]-t["target_MeV"]) <= .1
               and abs(test["kb"]-t["target_kb"]) <= .5)
        whole = any(inv.intersection(reduced, segment) == reduced for segment in groups[i])
        section, = [v for v in groups[i] if inv.contains(v, b)]
        evidence.append(dict(name=t["name"], N=t["order"], **result, interval=section,
                             target_MeV=t["target_MeV"], target_kb=t["target_kb"],
                             dM=result["mass"]-t["target_MeV"], dKB=result["kb"]-t["target_kb"],
                             remaining=reduced, midpoint_hit=hit, entire_interval=whole))
    omitted = inv.common([g for t, g in zip(series, groups, strict=True)
                          if t["order"] not in (134, 137)])
    return dict(b_midpoint=b, rows=evidence, overlap_without_pair=omitted,
                implied_L=inv.order.order(ground["print_real"]["value"], ground["W"], a, b))


def manuscript_table(ground, series):
    """Repeat the inverse search at both manuscript masses. Preserve the 2003 edition."""
    source = inv.DATA["delta_versions"]["manuscript_MeV_by_order"]
    rows = {r.N: r for r in map(inv.sel.manuscript, inv.sel.base.inputs())
            if inv.sel.ground_name(r) == ground["name"]}
    alternate = []
    for row in series:
        N = row["order"]
        if str(N) in source:
            r = replace(rows[N], mass=float(source[str(N)]))
            row = dict(row, target_MeV=r.mass, ranges=inv.intervals(r, ground, .1))
        alternate.append(row)
    result, groups = family(ground, alternate)
    return dict(series=alternate, summary=result,
                combinations=prod(len(t["ranges"]) for t in alternate),
                regions=regions(ground, alternate),
                regions_with_limit=regions(ground, alternate, True),
                delta=delta_checks(ground, alternate, groups, result["a"]))


def calculate():
    data = inv.calculate()
    ground = {r["name"]: r for r in inv.order.calculate()["rows"]}
    report = {name: family(ground[name], series)[0] for name, series in data["groups"].items()}
    wider = {name: family(ground[name], series)[0] for name, series in data["sigma_half"].items()}
    key = "DELTA_++"
    table, g = data["groups"][key], ground[key]
    info, groups = family(g, table)
    return dict(product=ETA_PRODUCT, summary=report, sigma_wider=wider,
                manuscripts=manuscript_table(g, table),
                combinations=prod(len(t["ranges"]) for t in table),
                regions=regions(g, table), regions_with_limit=regions(g, table, True),
                delta=delta_checks(g, table, groups, info["a"]))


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
        raise SystemExit("Stored eta-product results differ")
    print(result["regions"], result["regions_with_limit"], result["manuscripts"]["regions"])
