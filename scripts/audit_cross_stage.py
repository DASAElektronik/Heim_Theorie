"""Cross-check stages 56-80 using the saved rows. No imports from the old solvers."""
import argparse
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from math import floor
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "05_analysis"
SRC = ROOT / "04_reconstruction/alpha_audit"
REPORT = OUT / "cross_stage.json"


def load(name, folder=OUT):
    return json.loads((folder / (name+".json")).read_text("utf-8"), parse_float=D)


def check(ok, name):
    if not ok:
        raise ValueError(name)


def dec(v):
    return D(v.numerator)/v.denominator


def fmt(v):
    return format(dec(v) if isinstance(v, F) else v, ".17g")


def mass_omissions():
    """Conditional on the stage 58 coefficients, V fixed to the printed center."""
    linear = load("field_coefficient_results")["eliminated_Av"]
    v = F(linear["V_input_eV"])
    source = load("book_mass_scale_results")["rows"]
    lines = {}
    for raw, row in zip(source, linear["rows"], strict=True):
        name, token = row["id"], raw["printed_MeV"]
        check(name == raw["id"] and name not in lines, name)
        y = F(token)*10**6
        half = F(500000, 10**len(token.split(".")[1]))
        slope, offset = F(row["slope"]), v*F(row["t"])
        limits = [(y+s*half-offset)/slope for s in (-1, 1)]
        check(max(abs(x-F(b)) for x, b in zip(limits, row["S_eV"], strict=True)) < F("1e-10"), name)
        lines[name] = (*limits, slope, offset-y, half)
    records = []
    for name, (_, _, slope, offset, half) in lines.items():
        others = [r for key, r in lines.items() if key != name]
        lo, hi = max(r[0] for r in others), min(r[1] for r in others)
        check(lo <= hi, "empty scale for "+name)
        a, b = slope*lo+offset, slope*hi+offset
        outcome = ("all" if -half <= a and b <= half else
                   "none" if b < -half or a > half else "some")
        records.append(dict(id=name, scale_eV=[fmt(lo), fmt(hi)], half_eV=fmt(half),
                            error_eV=[fmt(a), fmt(b)], overlap=outcome))
    return dict(V_eV=fmt(v), counts=dict(Counter(r["overlap"] for r in records)), rows=records)


class Inputs:
    def __init__(self):
        main = load("order_limit_inputs", SRC)
        c = load("eta_prime_inputs", SRC)
        h = c["editions"]["H013"]
        self.plus, self.minus = F(c["alpha_plus"]), F(main["alpha_minus"])
        self.unit = F(h["mu_e31"])*F(h["MeV_per_1e_minus31_kg"])*self.plus
        self.coeff = {(k, q): tuple(map(F, terms)) for k, q, *terms in main["coeff"]}
        self.extra = {(k, q): tuple(map(F, terms)) for k, q, *terms in main["mass_coeff"]}
        self.kappa = {row[0]:row[4] for row in main["ground"]}
        self.states = {name: (k, p, Q, abs(charge), F(W), limit)
                       for name, k, p, Q, _, charge, W, limit in main["ground"]}
        self.ground = {name: F(m) for name, m, *_ in load("resonance_sources", SRC)["H013"]}
        self.ground.update({key: F(m) for key, m in main["additional_MeV"].items()})

    def constants(self, name, exact):
        k, _, _, q, *_ = self.states[name]
        a, b, c = self.coeff[k, q]
        return a, F(2, 3) if exact and (k, q) == (1, 0) else b, c

    def failed(self, name, x, exact=False):
        _, p, *_ = self.states[name]
        a, b, c = self.constants(name, exact)
        u, v, w, d = x
        check(all(type(n) is int and n >= 0 for n in x), "occupation")
        # H013 PDF 17, (9a-d), in shifted indices, without approximate roots.
        ok = [2*self.unit*a*u**3 <= (p+1)*self.ground[name],
              b*v*(v+1)*(2*v+1) <= 4*a*u**3,
              c*w*(w+1) <= 6*b*v*v,
              2*d <= c*w]
        return ["9"+letter for letter, flag in zip("abcd", ok, strict=True) if not flag]

    def energy(self, name, x, exact):
        k, p, Q, q, *_ = self.states[name]
        a, b, c = self.constants(name, exact)
        n5, n6 = self.extra[k, q]
        u, v, w, d = x
        # (5a-d) regrouped as sums of cubes, squares, linear and constant terms.
        energy = (4*a*sum(i**3 for i in range(1, u+1)) + 6*b*sum(i*i for i in range(1, v+1))
                  + 2*c*sum(range(1, w+1)) + 4*d
                  + (-1)**(p+Q)*p*(p+Q)*n5 + Q*(p+1)*n6)
        return energy, c*w/2-d

    def per_step(self, name, energy):
        return energy/4 + self.states[name][3]*self.minus/self.plus

    def forward(self, name, group, n, exact):
        k, _, _, _, W, _ = self.states[name]
        check(k == 1 and W == F(group["W"]), "meson W")
        a, b, c = self.constants(name, exact)
        rest = W*(1+F(group["a"])*n/(n+1)+F(group["b"])*n)
        x = []
        for coef, power in [(a, 3), (3*b/2, 2), (c/2, 1)]:
            j = 0
            while coef*(j+1)**power <= rest:
                j += 1
            rest -= coef*j**power
            x.append(j)
        if not 0 < rest <= 1:
            return None
        d = floor(-3*dec(rest).ln())
        check((-D(d+1)/3).exp() < dec(rest) <= (-D(d)/3).exp(), "last zone")
        return [*x, d]


def fits(row, step):
    return abs(row["per_step"]*step-row["target"]) <= F(1, 20000) and abs(row["dk"]) <= F(1, 2)


def point(inputs, name, r, x, exact):
    energy, kb = inputs.energy(name, x, exact)
    return dict(N=r["N"], x=x, energy=energy, per_step=inputs.per_step(name, energy),
                target=F(r["target_MeV"]), dk=kb-F(r["target_kb"]), failed=inputs.failed(name, x, exact))


def scale(rows):
    lo = max((r["target"]-F(1, 20000))/r["per_step"] for r in rows)
    hi = min((r["target"]+F(1, 20000))/r["per_step"] for r in rows)
    check(lo <= hi, "inconsistent calibration subset")
    mid = median(r["target"]/r["per_step"] for r in rows)
    return mid, dict(orders=[r["N"] for r in rows], median_keV=fmt(1000*mid),
                     interval_keV=[fmt(lo*1000), fmt(hi*1000)], median_inside=lo <= mid <= hi)


def transfer(inputs):
    old = load("resonance_scale")
    delta = [point(inputs, "DELTA_++", r, r["x"], False) for r in old["delta"]]
    for a, b in zip(delta, old["delta"], strict=True):
        check(a["energy"] == F(b["energy"]), "Delta energy")
    all11 = [r for r in delta if r["N"] != 302]
    clean = [r for r in all11 if not r["failed"]]
    step, baseline = scale(all11)
    check(abs(1000*step-F(old["profiles"]["delta_11"]["step_keV"])) < F("1e-14"), "scale")
    alt, filtered = scale(clean)
    probes = {"previous": step, "filtered": alt}
    cases, totals = [], {}
    for exact in (True, False):
        for mode in ("fixed", "forward"):
            key = ("fraction_" if exact else "printed_")+mode
            rows = []
            for name, group in old["mesons"].items():
                for raw in group["rows"]:
                    n = raw["N"]
                    params = dict(group, b=group["inverse_b"]) if mode == "fixed" else group
                    x = inputs.forward(name, params, n, exact)
                    if exact:
                        check(x == raw[mode]["x"], f"changed {name} {n}")
                    row = dict(family=name, N=n, x=x)
                    if x is None:
                        rows.append(dict(**row, failed=["rest"], hit={k: False for k in probes}))
                        continue
                    case = point(inputs, name, raw, x, exact)
                    if exact:
                        check(case["energy"] == F(raw[mode]["energy"]), f"energy {name} {n}")
                    err = {k: fmt(10**6*(s*case["per_step"]-case["target"])) for k,s in probes.items()}
                    rows.append(dict(**row, failed=case["failed"], error_eV=err, dk=fmt(case["dk"]),
                                     hit={k: fits(case,s) for k,s in probes.items()}))
            totals[key] = {k: dict(window=sum(r["hit"][k] for r in rows),
                                  with_9=sum(r["hit"][k] and not r["failed"] for r in rows))
                           for k in probes}
            cases.append(dict(profile=key, rows=rows))
    exhaustive = [dict(family=f, N=r["N"], matches=all_tuples(inputs,f,r,step))
                  for f,g in old["mesons"].items() for r in g["rows"]]
    return dict(previous=baseline, filtered=filtered, totals=totals, cases=cases,
                exhaustive=exhaustive,
                delta=[dict(N=r["N"], failed=r["failed"], hit=fits(r, step),
                            filtered_error_eV=fmt(10**6*(r["per_step"]*alt-r["target"]))) for r in delta])


def overlap(x, y):
    """All lower endpoints open. At equality the intersection is empty."""
    return max(x[0], y[0]) < min(x[1], y[1])


def track(inputs):
    search = load("resonance_search_results")["rows"]
    second = load("resonance_selection")["rows"]
    reading = load("excitation_reading")["rows"]
    series = load("slope_intervals")
    lookup = {}
    changed = []
    for a, b, c in zip(search, second, reading, strict=True):
        t = b.get("revised", b["port"])
        check(a["name"] == b["port"]["name"] and a["N"] == b["N"] == c["N"]
              and a["target_mass"] == b["target_MeV"] == c["target_MeV"]
              and a["target_kb"] == b["port"]["kb"] and a["charge"] == b["port"]["charge"]
              and t["name"] == c["name"] and t["charge"] == c["charge"]
              and t["kb"] == c["target_KB"], a["name"])
        if t["charge"] != a["charge"]:
            changed.append(t["name"])
        label = c["name"], c["N"]
        check(label not in lookup, "duplicate "+str(label))
        lookup[label] = c
    counts, records = Counter(), []
    for family, rows in series["groups"].items():
        summary = series["summary"][family]
        for row in rows:
            key = row["name"], row["order"]
            c = lookup.pop(key)
            k, p, q0, q, *_ = inputs.states[family]
            alt = (c["Q"], c["h"]) != (q0, inputs.kappa[family])
            if alt:
                check(family == "eta" and c["eta"] and (c["Q"],c["h"]) == (2,1), key)
                counts.update(eta_reassigned=1)
            check((c["k"], c["P"], abs(c["charge"]), c["target_MeV"], c["target_KB"])
                  == (k, p, q, row["target_MeV"], row["target_kb"]), key)
            trials = []
            for item in row["ranges"]:
                failed = inputs.failed(family, item["x"])
                energy, kb = inputs.energy(family, item["x"], False)
                err = 4*inputs.unit*inputs.per_step(family, energy)-F(row["target_MeV"])
                check(abs(err) <= F(1,10) and abs(kb-F(row["target_kb"])) <= F(1,2), key)
                trials.append(dict(x=item["x"], failed=failed,
                                   limit=overlap(item["interval"], summary["limit"])))
            valid = [t for t in trials if not t["failed"]]
            counts.update(rows=1, tuples=len(trials), tuples_9=len(valid),
                          found=int(bool(trials)), found_9=int(bool(valid)),
                          limit=int(any(t["limit"] for t in trials)),
                          limit_9=int(any(t["limit"] for t in valid)))
            records.append(dict(family=family, name=key[0], N=key[1], eta_reassigned=alt, candidates=trials))
    check(not lookup, "missing entries")
    return dict(charges_changed=len(changed), counts=dict(counts), records=records)


def limits(inputs):
    """Verify the integer part of each real upper order by forward bracketing."""
    rows = []
    for r in load("order_limit_results")["rows"]:
        rec = r["print_real"]
        c = rec["reading"]
        name = r["name"]
        k, p, Q, q, weight, target = inputs.states[name]
        a, b = map(F, (c["a"], c["b"]))
        n = c["floor"]
        n1, n2, n3 = inputs.constants(name, False)
        # Rebuild the limiting zone without taking a cube root.
        u3 = (p+1)*inputs.ground[name]/(2*inputs.unit*n1)
        low, high = D(0), D(10000)
        for _ in range(165):
            v = (low+high)/2
            if v*(v+1)*(2*v+1) <= dec(4*n1*u3/n2):
                low = v
            else:
                high = v
        v = (low+high)/2
        w = ((1+dec(24*n2/n3)*v*v).sqrt()-1)/2
        d = dec(n3/2)*w
        z = dec(n1*u3)+dec(3*n2/2)*v*v+d+(-D(2*k-1)*d/(3*(1 if k == 1 else 15))).exp()
        def delta(i):
            return dec(weight*(1+a*i/(i+1)+b*i))-z
        check(D(format(z, ".10g")) == rec["value"] and delta(n) <= 0 < delta(n+1), name)
        rows.append(dict(name=name, target=target, floor=n, nearest_margin=fmt(min(-delta(n), delta(n+1)))))
    return dict(matches=[r["name"] for r in rows if r["target"] == r["floor"]], rows=rows)


def times():
    entries = load("lifetime_sources")["rows"]
    source = {r[0]:r for r in load("resonance_sources", SRC)["H013"]}
    names = set()
    for r in entries:
        name, _, tau, power, _ = source[r["name"]]
        check(name not in names and abs(D(tau)*D(10)**(power-8)/r["H013"]-1) < D("1e-12"), name)
        names.add(name)
    results = {}
    for key, branch in load("extended_lifetime_results").items():
        check(names == {r["name"] for r in branch["rows"]} and len(names) == len(branch["rows"]), key)
        results[key] = sum(y <= 3*x and x <= 3*y for r in branch["rows"]
                           for x,y in [(r["seconds"], r["reference_s"])])
        check(results[key] == branch["counts"]["within_3"], key)
    return dict(rows=len(names), within_three=results)


def all_tuples(inputs, name, r, step, exact=True):
    """Post hoc exhaustive test using only (4-5), (9), K_B and fixed parameters.

    Invert the mass window once. For each admissible u and v, solve for
    the integer d from both printed intervals and the bound in (9d).
    This deliberately does not require the excitation law or a common b.
    """
    from math import ceil
    k, p, *_ = inputs.states[name]
    check(k == 1, "meson only")
    a,b,c = inputs.constants(name, exact)
    target, kb = F(r["target_MeV"]), F(r["target_kb"])
    zero = inputs.energy(name, [0]*4, exact)[0]
    offset = 4*inputs.per_step(name, zero)
    low, high = (4*(target+h)/step-offset for h in [-F(1,20000),F(1,20000)])
    matches, u = [], 0
    # Finite nested bounds. Use the same exact H013 ground test in both runs.
    while 2*inputs.unit*a*u**3 <= (p+1)*inputs.ground[name]:
        first = a*(u*(u+1))**2
        if first > high:
            break
        v = 0
        while b*v*(v+1)*(2*v+1) <= 4*a*u**3:
            partial = first+b*v*(v+1)*(2*v+1)
            if partial > high:
                break
            # E3+4d <= c*w*(w+3) from (9d), so skip impossible prefixes.
            # c*w*(w+1) <= 6*b*v² and w <= w*(w+1)/2.
            if partial+12*b*v*v >= low:
                w = 0
                while c*w*(w+1) <= 6*b*v*v:
                    e = partial+c*w*(w+1)
                    if e > high:
                        break
                    if e+2*c*w >= low:
                        first_d = max(0,ceil((low-e)/4),ceil(c*w/2-kb-F(1,2)))
                        last_d = min(floor(c*w/2),floor((high-e)/4),floor(c*w/2-kb+F(1,2)))
                        for d in range(first_d,last_d+1):
                            x = [u,v,w,d]
                            t = point(inputs,name,r,x,exact)
                            check(not t["failed"] and fits(t,step),"unexpected tuple")
                            matches.append(x)
                    w += 1
            v += 1
        u += 1
    return matches


def eta_decompose(t, exps):
    from math import isqrt
    total = int(t)
    u = 0
    while (u+1)**3 <= total:
        u += 1
    v = isqrt(total-u**3)
    w = total-u**3-v*v
    fraction = t-total
    # Compare exponentials rather than truncating a logarithm. The integer
    # part of the fourth coordinate cannot exceed w in this book profile.
    d = 0
    while d < w:
        if d not in exps:
            exps[d] = (-D(d+1)/3).exp()
        if exps[d] < fraction:
            break
        d += 1
    x = [u,v,w,d]
    g = [sum(i**power for i in range(1, n+1)) for n,power in zip(x,[3,2,1,0],strict=True)]
    return x, sum(g), min(u**3-g[1], v*v-g[2], w-d)


def eta_grids():
    import hashlib
    stored = load("eta_grid_results")
    results = {}
    exps = {0: (-D(1)/3).exp()}
    for name, old in load("eta_resonance_results")["profiles"].items():
        W, a, b = [D(old["params"][key]) for key in ("W","a","b")]
        rows = [eta_decompose(W*(1+a*r/(r+4)+b*D(r*(r-4)).sqrt()/2), exps) for r in range(4,4977)]
        signature = hashlib.sha256(json.dumps([r[0] for r in rows], separators=(",",":")).encode()).hexdigest()
        grid = stored["profiles"][name]
        check(signature == grid["zones_sha256"], "grid "+name)
        for state in old["states"]:
            x, m, margin = rows[2*state["N"]-4] if state["N"] else eta_decompose(W, exps)
            check((x,m,margin) == (state["x"],state["m"],min(state["beta_107a"])), name)
        positive = sum(row[2] > 0 for row in rows[1::2])
        triples = [rows[i-1:i+2] for i in range(1,len(rows)-1,2)
                   if min(t[2] for t in rows[i-1:i+2]) > 0]
        check(positive == grid["odd"]["positive"] and ("local_triples" not in grid or len(triples) == grid["local_triples"]["all_positive"])
              and all(l[1] < m[1] < r[1] for l,m,r in triples), name)
        results[name] = dict(points=len(rows), positive_odd=positive, positive_triples=len(triples),
                             zero_margin=sum(t[2] == 0 for t in rows), sha256=signature)
    for pair in load("meson_stars_results")["pairs"]:
        check(sum(map(F,pair["terms_MeV"]))/2 == F(pair["mean_MeV"]), pair["orders"])
    return results


def gap():
    # Exhaust all weak prefixes around the missing energy, independently
    # of W1 or any exponential prescription. u=28 alone exceeds 163536.
    # Rebuild the integer target from the two printed energies (MeV).
    lower = 59093*F("1518.7875")/F("548.80725")
    upper = 59093*F("1518.7885")/F("548.80715")
    target = floor(upper)
    check(target-1 < lower <= target, "non-unique integer target")
    above = (28*29//2)**2
    check(target < above, 'increase upper prefix')
    below = 0
    u = 0
    while (u*(u+1)//2)**2 < above:
        base = (u*(u+1)//2)**2
        v, squares = 0, 0
        while squares <= u**3:
            w = 0
            while w*(w+1)//2 <= v*v:
                low = base+squares+w*(w+1)//2
                high = low+w
                check(not low <= target <= high, "gap closed")
                if low > target:
                    above = min(above,low)
                else:
                    below = max(below,high)
                w += 1
            v += 1
            squares += v*v
        u += 1
    limits = [below+1,above-1]
    check([below, above] == load("eta_structure_results")["mass_gap_62"]["excluded_m_gap"], "gap")
    return dict(reachable_edges=[below, above], excluded_inclusive=limits, target=target)


def calculate():
    with localcontext() as ctx:
        ctx.prec = 60
        inputs = Inputs()
        return dict(masses=mass_omissions(), eta=eta_grids(), gap=gap(), order=limits(inputs),
                    lifetimes=times(), lineage=track(inputs), comparison=transfer(inputs))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    rendered = json.dumps(calculate(), ensure_ascii=False, indent=2)+"\n"
    if args.write:
        REPORT.write_text(rendered, encoding="utf-8", newline="\n")
    elif REPORT.read_text("utf-8") != rendered:
        raise SystemExit("Cross-stage output differs")
    print("OK", REPORT.name)
