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


def calculate():
    states = [ground.Ground(r) for r in read("wessel_inputs")["ground"]]
    return dict(mesons=mesons(), neutral={e: neutral(e) for e in ("H013", "H014")},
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
