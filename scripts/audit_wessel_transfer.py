"""Two retrospective checks after S012 replication. See WESSEL_TESTPLAN.md."""
import argparse
from statistics import median
from decimal import Decimal as D, localcontext
from math import ceil, floor, exp

import numpy as np

if __package__:
    from . import audit_excitation_reading as exc, audit_resonance_scale as rs
    from . import audit_wessel_ground as ground, heim_extended as eq
    from .wessel_grid import grid, read, publish
else:
    import audit_excitation_reading as exc
    import audit_resonance_scale as rs
    import audit_wessel_ground as ground
    import heim_extended as eq
    from wessel_grid import grid, read, publish


def scale_interval(rows, tolerance_eV):
    """E includes the charge coefficient. Step = 4000 * mass in MeV / E."""
    points = {}
    for key, m, energy in rows:
        center = 4000*m/energy
        width = .004*tolerance_eV/energy
        points[key] = (center-width, center+width)
    low = max(points, key=lambda x: points[x][0])
    high = min(points, key=lambda x: points[x][1])
    lo, hi = points[low][0], points[high][1]
    return dict(interval_keV=[round(lo, 13), round(hi, 13)] if lo <= hi else None,
                lower_row=low, upper_row=high, bounds_keV=[round(lo, 13), round(hi, 13)])


def compare_scales(states, printed):
    table = ground.tables()
    w0 = {name: float(row[-2]) for name, *row in read("order_limit_inputs")["ground"]}
    ratio = (4*float(rs.MINUS)/float(exc.PRINT["alpha_plus"]) if printed
             else eq.CHARGE/eq.UNIT)

    def energy(k, P, Q, q, z):
        if printed:
            return float(rs.state(k, P, Q, q, z)["energy"])+q*ratio
        return (eq.energy(eq.coefficients(k, q), *z)+eq.shift(k, P, Q, q))/eq.UNIT

    mass_rows, resonances = [], []
    for g in states:
        if g.name.startswith("DELTA"):
            continue
        k, P, Q, h, q = g.args
        phi = ground.life.coupling(*g.args, g.z, w0[g.name] if printed else g.W)
        mass_rows.append((g.name, table[g.name][0], energy(k, P, Q, q, g.z)+phi))
    for r in rs.read("resonance_scale.json")["delta"]:
        if r["N"] != 302:
            resonances.append((str(r["N"]), float(r["target_MeV"]), energy(2, 3, 3, 2, r["x"])))
    if (len(mass_rows), len(resonances)) != (17, 11):
        raise ValueError("Check the two fixed selections")
    a, b = scale_interval(mass_rows, 2), scale_interval(resonances, 50)
    delta_median = median(4000*m/E for _, m, E in resonances)
    ground_median = median(4000*m/E for _, m, E in mass_rows)

    def transfer(rows, step):
        return {key: round((step*E/4000-m)*1e6, 5) for key, m, E in rows}

    return dict(ground17=a, delta11=b, combined_possible=(
        max(a["bounds_keV"][0], b["bounds_keV"][0]) <= min(a["bounds_keV"][1], b["bounds_keV"][1])),
        ground_median_keV=round(ground_median, 13), delta_median_keV=round(delta_median, 13),
        dE_ground_at_ground_eV=transfer(mass_rows, ground_median),
        dE_ground_at_delta_eV=transfer(mass_rows, delta_median),
        dE_delta_at_ground_eV=transfer(resonances, ground_median))


def generate(states, changes):
    """Construct the whole pool before requesting any target or its labels."""
    pools = {}
    failed = dict(no_zones=0, zone_9=0, passed=0)
    for g in states:
        k, P, Q, h, q = g.args
        row = pools.setdefault((q, P, Q), dict(names=[], values=[]))
        row["names"].append(g.name)
        for N in range(1, 26):
            trial = exc.predict(k, P, g.charge, N, Q, h, changes)
            if trial["x"] is None:
                failed["no_zones"] += 1
                continue
            u = trial["x"][0]
            tests = list(trial["failed"])
            if 2*eq.UNIT*eq.coefficients(k, q).n1*u**3 > (P+1)*g.mass:
                tests.append("9a")
            failed["zone_9" if tests else "passed"] += 1
            row["values"].append((g.name, N, trial["mass"], tests))
    return pools, failed


def forward(states, changes):
    pools, counts = generate(states, changes)
    rows = []
    for line, name, m, q, P, Q, *_ in read("wessel_tests")["targets"]:
        group = pools.get((q, P, Q), dict(names=[], values=[]))
        row = dict(name=name, tier=1 if line <= 36 else 2, source_states=group["names"])
        for key in ("all", "strict"):
            sample = [(abs(x-m)/m*100, symbol, N, x) for symbol, N, x, failures in group["values"]
                      if not failures or key == "all"]
            if not sample:
                row[key] = None
                continue
            pct, symbol, N, mass = min(sample)
            row[key] = dict(trials=len(sample), closest_MeV=round(mass, 7), N=N,
                            source=symbol, error_pct=round(pct, 7),
                            maximum_MeV=round(max(t[-1] for t in sample), 7))
        rows.append(row)
    summary = {}
    for tier in (1, 2):
        subset = [r for r in rows if r["tier"] == tier]
        summary[str(tier)] = dict(n=len(subset), missing=[r["name"] for r in subset if not r["source_states"]])
        for key in ("all", "strict"):
            cases = [r[key]["error_pct"] for r in subset if r[key]]
            summary[str(tier)][key] = dict(available=len(cases), closest_pct=min(cases, default=None),
                                           cumulative=[sum(v <= t for v in cases) for t in (1, 3, 10)])
    return dict(generation=counts, summary=summary, rows=rows)


def neutral(edition, precision=55):
    """Eliminate the common unit by the ground energy. No resonant tuple needed."""
    with localcontext() as ctx:
        ctx.prec = precision
        data = rs.ep.inputs()
        ground_state = rs.ep.state(0, rs.ep.parameters(data, edition, "printed"), edition)
        m = D(data["editions"][edition]["eta_MeV"])
        amplitude = sum(ground_state["terms"])+ground_state["phi"]
        step = 4*m/amplitude
        spread = 4*D("0.000002")/amplitude
        rows = []
        for _, N, _, printed, _ in data["table_IV_P0"]:
            target = D(printed)
            multiple = round(target/step)
            err = (multiple*step-target)*10**6
            # Integer j may be arbitrary, not just the nearest one.
            allowed = []
            for tolerance in (50, 100):
                t = D(tolerance)*D("1e-6")
                allowed.append([ceil((target-t)/(step+spread)), floor((target+t)/(step-spread))])
            rows.append(dict(N=N, nearest=multiple, error_eV=round(float(err), 5),
                             spans=allowed, min_ground_change_eV=round(float(
                                 max(D(0), abs(err)-50)*amplitude/(4*multiple)), 5)))
        counts = [sum(r["spans"][i][0] <= r["spans"][i][1] for r in rows) for i in range(2)]
        return dict(step_keV=format(step*1000, ".15g"), accessible=counts, rows=rows)


def mesons():
    """Neutral Table IV, priority K_B then mass. For q=0, K_B=w-d exactly."""
    spins = read("wessel_tests")["meson_Q"]
    # u <= 39 implies v^2 < 4681, then w < 2*v+1 <= 137.
    g = grid(1, 0, (40, 69, 137, 40))
    rows, families = [], {}
    for k, name, P, charge, N, kb, target, *_ in read("wessel_inputs")["resonances"]:
        if k != 1 or charge:
            continue
        Q = spins[name.removesuffix("⁰")]
        ds = g.w-kb
        valid = (ds >= g.lo) & (ds <= g.hi)
        if not np.any(valid):
            raise ArithmeticError("No exact bandwidth solution")
        # Work in integer units to keep all degeneracies visible.
        u, v, w, d = (item[valid] for item in (g.u, g.v, g.w, ds))
        E = (u*(u+1))**2+2*v*(v+1)*(2*v+1)//3+2*w*(w+1)+4*d
        mass = E*eq.UNIT+eq.shift(1, P, Q, 0)
        i = int(np.argmin(abs(mass-target)))
        best = [int(a[i]) for a in (u, v, w, d)]
        x, y, z, t = best
        inferred = x**3+y*y+z+exp(-eq.beta(1)*(t+.5))
        families.setdefault((P, Q), []).append((N, inferred))
        check = exc.base.zone_checks(1, 0, best)
        eligible = np.flatnonzero(abs(mass-target) < .2)
        legal = 0
        for j in eligible:
            test = exc.base.zone_checks(1, 0, tuple(int(a[j]) for a in (u, v, w, d)))
            legal += int(test["reachable"] and not test["failed"])
        rows.append(dict(name=name, N=N, P=P, Q=Q, KB=kb, zones=best, ties=int(np.sum(E == E[i])),
                         in_window=len(eligible), legal_in_window=legal,
                         dM_MeV=round(float(mass[i]-target), 9), **check))

    fits = []
    for (P, Q), points in families.items():
        n, T = np.array(sorted(points)).T
        basis = np.stack((n/(n+1), n), axis=1)
        rank = int(np.linalg.matrix_rank(basis))
        options = []
        for h in (0, 1):
            W = eq.weight(1, P, Q, h, 0)
            if W <= 0:
                continue
            y = T/W-1
            ab = np.linalg.lstsq(basis, y, rcond=None)[0]
            # A saturated design has zero theoretical residual. Tiny floating
            # residuals cannot be used to distinguish the two kappa choices.
            left_out = {}
            if len(points) > rank:
                for j, N in enumerate(n):
                    other = n != N
                    coeff = np.linalg.lstsq(basis[other], y[other], rcond=None)[0]
                    left_out[str(int(N))] = float(format(abs(y[j]-basis[j] @ coeff), ".7g"))
            options.append(dict(kappa=h, a=float(format(ab[0], ".8g")), b=float(format(ab[1], ".8g")),
                                leave_one_out_df=left_out,
                                max_df=float(format(max(abs(y-basis @ ab)), ".7g"))
                                if len(points) > rank else None))
        fits.append(dict(P=P, Q=Q, n=len(points), dof=len(points)-rank, choices=options))
    return dict(n=len(rows), hits=sum(abs(r["dM_MeV"]) < .2 for r in rows),
                max_abs_MeV=max(abs(r["dM_MeV"]) for r in rows),
                local=sum(r["reachable"] and not r["failed"] for r in rows),
                any_local=sum(r["legal_in_window"] > 0 for r in rows), rows=rows, fits=fits)


def curve_cover(boxes):
    """Eliminate b from l_i < a/(N_i+1)+b <= h_i for each subset."""
    from fractions import Fraction
    from itertools import combinations

    limits = {}
    for i, (n, lo, _) in enumerate(boxes):
        for j, (m, _, hi) in enumerate(boxes):
            if i != j:
                limits[i, j] = ((Fraction(lo)-Fraction(hi)) /
                                (Fraction(1, n+1)-Fraction(1, m+1)))
    for size in range(len(boxes), 1, -1):
        for group in combinations(range(len(boxes)), size):
            # Lower interval edges are open. Equal bounds cannot overlap.
            lower = max(limits[i, j] for i in group for j in group if boxes[i][0] < boxes[j][0])
            upper = min(limits[i, j] for i in group for j in group if boxes[i][0] > boxes[j][0])
            if lower < upper:
                a = (lower+upper)/2
                left = max(Fraction(boxes[i][1])-a/(boxes[i][0]+1) for i in group)
                right = min(Fraction(boxes[i][2])-a/(boxes[i][0]+1) for i in group)
                b = (left+right)/2
                return dict(count=size, a=float(a), b=float(b), orders=[boxes[i][0] for i in group])
    raise ArithmeticError("Need at least two nonempty intervals with distinct orders")


def lambda_curve():
    """Compare the fit on known tuples to the actual forward map for P=q=0, Q=1."""
    refs = read("wessel_tests")["lambda_Q1_nmps"]
    W = eq.weight(2, 0, 1, 0, 0)
    a, b = eq.excitation(2, 0, 0, 0)
    rows, intervals, orders, values = [], [], [], []
    for r in exc.base.inputs():
        if r.k != 2 or r.P:
            continue
        chosen = exc.base.search(r, exc.base.LIMITS[2][1:3])
        z = chosen["x"]
        nmps = [x-y for x, y in zip(z, eq.OFFSETS[2])]
        T = W*(1+b*r.N)
        forward, _ = eq.decompose(2, 0, T)
        m = kb = None
        if forward:
            m = eq.energy(eq.coefficients(2, 0), *forward)+eq.shift(2, 0, 1, 0)
            kb = eq.coefficients(2, 0).n3*forward[2]/2-forward[3]
        row = dict(name=r.name, N=r.N, selected=chosen["z0"], nmps=nmps,
                   forward=forward, same_tuple=forward == z,
                   dM_MeV=round(m-r.mass, 7) if m is not None else None,
                   dKB=round(kb-r.kb, 7) if kb is not None else None)
        if r.name in refs:
            if (not chosen["z0"] or chosen["Q"] != 1 or chosen["kappa"] != 0
                    or refs[r.name] != nmps):
                raise ArithmeticError("Lambda membership or tuple differs")
            origin, low, high, room = exc.selection.interval(2, 0, z)
            values.append((origin+(low*high)**.5)/W-1)
            orders.append(r.N)
            # Necessary b interval at a=0, before (9). The lower end is open.
            bounds = [((origin+s)/W-1)/r.N for s in (low, min(high, room))]
            if low < min(high, room):
                intervals.append(bounds)
                row["b_bounds"] = [round(x, 14) for x in bounds]
        rows.append(row)
    if {r["name"] for r in rows if r["selected"]} != refs.keys():
        raise ArithmeticError("Unexpected Lambda subset")
    n, y = np.array(orders), np.array(values)
    basis = np.stack((n/(n+1), n), axis=1)
    fit = np.linalg.lstsq(basis, y, rcond=None)[0]
    # All lower bounds are open, so an upper endpoint alone cannot improve the maximum.
    edges = sorted({point for pair in intervals for point in pair})
    maximum = max(sum(l < (x+z)/2 < h for l, h in intervals) for x, z in zip(edges, edges[1:]))
    boxes = [(r["N"], *box) for r, box in zip(
        (r for r in rows if "b_bounds" in r), intervals, strict=True)]
    witness = curve_cover(boxes)
    # Sensitivity to endpoint rounding. This is a separate, deliberately looser bound.
    wider = curve_cover([(N, l-1e-10, h+1e-10) for N, l, h in boxes])
    for r in rows:
        if r["N"] in witness["orders"]:
            N = r["N"]
            T = W*(1+witness["a"]*N/(N+1)+witness["b"]*N)
            x, _ = eq.decompose(2, 0, T)
            if not x or [v-i for v, i in zip(x, eq.OFFSETS[2])] != r["nmps"]:
                raise ArithmeticError("Witness failed direct reconstruction")
    return dict(free_fit_witness=witness, widened_count=wider['count'], n=len(n), a=a, b=round(b, 13), fit_a=round(float(fit[0]), 13),
                fit_b=round(float(fit[1]), 13), fixed_a_fit_b=round(float(n@y/(n@n)), 13),
                max_df=round(float(max(abs(basis @ fit-y))), 11),
                max_same_tuples_at_any_b=maximum,
                same_tuples=sum(r["selected"] and r["same_tuple"] for r in rows),
                rows=rows)


def lambda_alternatives():
    """Exhaust all nonnegative shifted occupations at fixed Q=1, kappa=q=P=0."""
    rows = [r for r in exc.base.inputs() if r.k == 2 and r.P == 0]
    group = read("wessel_tests")["lambda_Q1_nmps"]
    W = eq.weight(2, 0, 1, 0, 0)
    _, slope = eq.excitation(2, 0, 0, 0)
    offset = eq.shift(2, 0, 1, 0)
    c = eq.coefficients(2, 0)
    m0 = ground.Ground(next(r for r in read("wessel_inputs")["ground"] if r[0] == "LAMBDA")).mass
    limit = 1
    while eq.energy(c, limit, 0, 0, 0)+offset <= max(r.mass for r in rows)+2:
        limit += 1
    u, v, w, mass0, bandwidth = exc.base.grid(2, 0, u_limit=limit)
    # Strictly open lower endpoints imply that probing between edges suffices.
    result = []
    for r in rows:
        center = bandwidth-r.kb
        candidates = []
        # Include both d at a possible tie. The two sets are disjoint.
        for d in (np.floor(center), np.floor(center)+1):
            delta = mass0+4*eq.UNIT*d+offset-r.mass
            good = (abs(delta) < 2) & (d >= 0) & (abs(center-d) <= .5)
            for i in np.flatnonzero(good):
                z = tuple(int(a[i]) for a in (u, v, w, d))
                origin, low, high, room = exc.selection.interval(2, 0, z)
                if low >= min(high, room):
                    continue
                failed = exc.base.zone_checks(2, 0, z)["failed"]
                if 2*eq.UNIT*c.n1*z[0]**3 > m0:
                    failed.append("9a")
                left, right = [((origin+s)/W-1)/r.N for s in (low, min(high, room))]
                candidates.append(dict(z=z, left=left, right=right, failed=failed))
        result.append(dict(name=r.name, N=r.N, selected=r.name in group, candidates=candidates))

    def envelope(subset, strict):
        pools = {r["N"]: [s for s in r["candidates"] if not strict or not s["failed"]]
                 for r in subset}
        edges = sorted({s[k] for states in pools.values() for s in states for k in ("left", "right")})

        def hits(b):
            orders = []
            for n, states in pools.items():
                z, _ = eq.decompose(2, 0, W*(1+b*n))
                if any(cand["z"] == z for cand in states):
                    orders.append(n)
            return orders

        best = []
        witness = None
        for x, y in zip(edges, edges[1:]):
            b = (x+y)/2
            orders = [n for n, states in pools.items()
                      if any(s["left"] < b < s["right"] for s in states)]
            if len(orders) > len(best):
                best, witness = orders, b
        if best and hits(witness) != best:
            raise ArithmeticError("Forward verification of the extremum failed")
        return dict(n=len(subset), available=sum(bool(p) for p in pools.values()),
                    candidates=sum(map(len, pools.values())), formula_orders=hits(slope),
                    maximum=len(best), witness_b=round(witness, 15) if best else None, example_orders=best)

    outputs = {}
    for key, subset in (("twelve", [r for r in result if r["selected"]]), ("sixteen", result)):
        outputs[key] = dict(open=envelope(subset, False), restricted=envelope(subset, True))
    for r in result:
        for cand in r["candidates"]:
            for key in ("left", "right"):
                cand[key] = round(cand[key], 15)
    return dict(first_excluded_u=limit, summary=outputs, rows=result)


def calculate():
    states = [ground.Ground(r) for r in read("wessel_inputs")["ground"]]
    return dict(lambda_curve=lambda_curve(), lambda_alternatives=lambda_alternatives(),
                mesons=mesons(), neutral={e: neutral(e) for e in ("H013", "H014")},
                scales={p: compare_scales(states, p == "H013") for p in ("S012", "H013")},
                order25=dict(port=forward(states, frozenset()), reading=forward(states, exc.ALL)))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = calculate()
    publish("wessel_transfer", result, args.write)
    for k, v in result["scales"].items():
        print(k, v["ground17"], v["delta11"])
    for k, v in result["order25"].items():
        print(k, v["generation"], v["summary"])
