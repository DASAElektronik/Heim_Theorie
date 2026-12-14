"""S012 post_1989_test, independent nearest mass and two conditional controls."""
import argparse
from functools import lru_cache
from math import factorial, log, log10
from random import Random

import numpy as np

if __package__:
    from . import heim_extended as eq
    from .wessel_grid import ROOT, NOMINAL, PASSED, grid, publish, read
else:
    import heim_extended as eq
    from wessel_grid import ROOT, NOMINAL, PASSED, grid, publish, read

LEVELS = (1, 3, 10)
LOW, HIGH = 100, 200000
STEP = 4*eq.UNIT


def sectors(q, P, Q):
    """First admissible label per distinct mass function, in source order."""
    seen = set()
    sign = (-1)**(Q*(P*(P-1)//2))
    for eps in (1, -1):
        for k in (1, 2):
            for h in (0, 1):
                C = 2*eps*sign*(P*(-1)**(Q*h)+Q*(-1)**(Q*Q*(k-1)))*(k+h-1)//(k*(1+h))
                for x in range(9):
                    charge2 = (P-2*x)*(1-Q*h*(2-k))+eps*(k-1-Q*(1+h)*(2-k))+C
                    if abs(charge2) == 2*q and k not in seen:
                        seen.add(k)
                        yield eps, k, h, x


def enlarged():
    """Exclude u >= cap only once the first term alone, plus shift, suffices."""
    cap = NOMINAL[0]
    for k in (1, 2):
        for q in range(3):
            offset = min(eq.shift(k, P, Q, q) for P in range(5) for Q in range(5))
            while eq.energy(eq.coefficients(k, q), cap, 0, 0, 0)+offset <= HIGH*1.10:
                cap += 1
    return (cap, *NOMINAL[1:])


@lru_cache(maxsize=6)
def sorted_prefixes(k, q, caps, local):
    grid_data = grid(k, q, caps, local)
    order = np.argsort(grid_data.base, kind="stable")
    return order, grid_data.base[order], float(np.max(grid_data.base+STEP*grid_data.hi))


def nearest(mass, label, caps, local=False):
    """Minimise over d by rounding and clipping within the interval of each prefix."""
    q, P, Q = label
    best, ceiling = None, None
    for eps, k, h, x in sectors(*label):
        u, v, w, lo, hi, base = grid(k, q, caps, local)
        if not len(base):
            continue
        shift = eq.shift(k, P, Q, q)
        order, energies, limit = sorted_prefixes(k, q, caps, local)
        upper = limit+shift
        ceiling = upper if ceiling is None else max(upper, ceiling)
        # The nearest base is at distance D. Its last zone can move by at
        # most L. Prefixes farther than D+2L cannot improve on it.
        y = mass-shift
        j = min(len(base)-1, int(energies.searchsorted(y)))
        span = abs(energies[j]-y)+STEP*caps[-1]*2
        a, b = energies.searchsorted([y-span, y+span])
        idx = np.sort(order[a:b])
        delta = y-base[idx]
        lo, hi = lo[idx], hi[idx]
        # The source skips prefixes with starting mass > 2*target.
        allowed = (delta+mass >= STEP*lo) & (delta-mass < STEP*hi)
        if not np.any(allowed):
            # The closest base may be outside the positive, target-limited range.
            idx = np.arange(len(base))
            delta = y-base
            lo, hi = grid(k, q, caps, local)[3:5]
            allowed = (delta+mass >= STEP*lo) & (delta-mass < STEP*hi)
            if not np.any(allowed):
                continue
        d = np.clip(np.ceil(delta/STEP-.5), lo, hi)
        dist = np.where(allowed, np.abs(delta-STEP*d), np.inf)
        rank = int(dist.argmin())
        i = idx[rank]
        z = (int(u[i]), int(v[i]), int(w[i]), int(d[rank]))
        value = float(base[i]+STEP*z[3]+shift)
        err = abs(value-mass)/mass*100
        if best is None or err < best["pct"]:
            nmps = [j-r for j, r in zip(z, eq.OFFSETS[k])]
            best = dict(MeV=value, pct=err, state=[eps, k, h, x, *nmps])
    return best, ceiling


def random_sample():
    rng = Random(20260516)
    for i in range(50):
        mass = 10**rng.uniform(log10(LOW), log10(HIGH))
        P, Q = rng.randint(0, 4), rng.randint(0, 4)
        yield f"rand_{i:02}", mass, (rng.choice([0, 0, 0, 1, 1, 2]), P, Q)


def permutation(matrix):
    """Exact counts for all assignments of distinct indices, including tied labels."""
    n = len(matrix)
    dp = [[1]] + [None]*((1 << n)-1)
    for mask in range(1, 1 << n):
        i = mask.bit_count()-1
        counts = [0]*(i+2)
        rest = mask
        while rest:
            bit = rest & -rest
            rest -= bit
            hit = int(matrix[i][bit.bit_length()-1])
            for j, ways in enumerate(dp[mask ^ bit]):
                counts[j+hit] += ways
        dp[mask] = counts
    histogram = dp[-1]
    observed = int(sum(matrix[i][i] for i in range(n)))
    ways = sum(histogram[observed:])
    return dict(observed=observed, histogram=histogram, total=factorial(n),
                at_least=ways, fraction=round(ways/factorial(n), 9),
                expected=round(sum(sum(row) for row in matrix)/n, 6))


def union_log(low, high):
    """Measure of an interval union under the reference log-uniform law."""
    order = np.argsort(low)
    left = np.maximum(LOW, low[order])
    right = np.minimum(HIGH, high[order])
    frontier = np.maximum.accumulate(right)
    left[1:] = np.maximum(left[1:], frontier[:-1])
    good = right > left
    return float(np.log(right[good]/left[good]).sum()/log(HIGH/LOW))


@lru_cache(maxsize=256)
def coverage(label, caps, local):
    """Exact up to floating point. Each prefix gives a single interval per level.

    Adjacent d masses are separated by 0.0093 MeV. The narrowest full
    hit window here is 2 MeV, so they overlap everywhere relevant.
    """
    q, P, Q = label
    starts, ends = [], []
    for _, k, _, _ in sectors(*label):
        g = grid(k, q, caps, local)
        offset = eq.shift(k, P, Q, q)
        starts.append(g.base+STEP*g.lo+offset)
        ends.append(g.base+STEP*g.hi+offset)
    if not starts:
        return (0.,)*len(LEVELS)
    first, last = np.concatenate(starts), np.concatenate(ends)
    return tuple(union_log(first/(1+t/100), last/(1-t/100)) for t in LEVELS)


def log_control(labels, hits, caps, local):
    """Independent log masses at fixed labels. Poisson-binomial tail including ties."""
    probabilities = [coverage(label, caps, local) for label in labels]
    out = []
    for column, observed in zip(zip(*probabilities), hits):
        dist = np.array([1.])
        for p in column:
            dist = np.convolve(dist, [1-p, p])
        out.append(dict(expected=round(sum(column), 6),
                        fraction=round(float(dist[observed:].sum()), 9)))
    return out


def evaluate(sample, caps, local=False, *, permute=True):
    rows, errors = [], []
    labels = [r[2] for r in sample]

    @lru_cache(maxsize=None)
    def lookup(m, label):
        return nearest(m, label, caps, local)

    for name, m, label in sample:
        best, ceiling = lookup(m, label)
        if best:
            best = dict(best, pct=round(best["pct"], 9), MeV=round(best["MeV"], 8))
        rows.append(dict(name=name, target_MeV=round(m, 8), q_P_Q=label, best=best,
                         max_MeV=None if ceiling is None else round(ceiling, 6)))
        errors.append([b["pct"] if b else float("inf") for b, _ in
                       (lookup(other, label) for _, other, _ in sample)] if permute
                      else [lookup(m, label)[0]["pct"] if best else float("inf")])
    summary = dict(n=len(sample), no_sector=[r["name"] for r in rows if r["max_MeV"] is None],
                   above_10pct=[r["name"] for r in rows if r["max_MeV"] is not None
                                and r["target_MeV"]*.9 > r["max_MeV"]])
    hits = [sum(row[i if permute else 0] <= t for i, row in enumerate(errors)) for t in LEVELS]
    out = dict(summary=dict(summary, cumulative=hits), rows=rows)
    if permute:
        out["permutation"] = [permutation([[x <= t for x in row] for row in errors]) for t in LEVELS]
        out["cross_percent"] = [[None if x == float("inf") else round(x, 6)
                                 for x in row] for row in errors]
        out["log_uniform"] = log_control(labels, hits, caps, local)
    return out


def calculate():
    refs = read("wessel_tests")
    real = [(name, mass, tuple(r[:3])) for _, name, mass, *r in refs["targets"]]
    random = list(random_sample())
    variants = {}
    for mode, caps in (("passed", PASSED), ("nominal", NOMINAL),
                       ("extended", enlarged()), ("local", enlarged())):
        local = mode == "local"
        variants[mode] = dict(caps=caps, local=local,
                              tier1=evaluate(real[:12], caps, local),
                              tier2=evaluate(real[12:], caps, local),
                              background=evaluate(random, caps, local, permute=False))
        sorted_prefixes.cache_clear()
        grid.cache_clear()
    r = variants["passed"]
    rows = r["tier1"]["rows"]+r["tier2"]["rows"]
    check = dict(random_counts=r["background"]["summary"]["cumulative"] == refs["random_cumulative"],
                 mass_mismatches=[], state_mismatches=[])
    for row, ref in zip(rows, refs["targets"], strict=True):
        if not row["best"] or format(row["best"]["MeV"], ".2f") != ref[6]:
            check["mass_mismatches"].append(row["name"])
        if not row["best"] or row["best"]["state"] != ref[7:]:
            check["state_mismatches"].append(row["name"])
            if row["best"]:
                def energy(state):
                    k = state[1]
                    x = [r+s for r, s in zip(state[4:], eq.OFFSETS[k])]
                    return eq.energy(eq.coefficients(k, ref[3]), *x)+eq.shift(k, ref[4], ref[5], ref[3])
                gap = energy(ref[7:])-energy(row["best"]["state"])
                row["state_gap_eV"] = round(gap*1e6, 8)
    return dict(levels_percent=LEVELS, verified=check, variants=variants)


def plot(block, write):
    """Accessible cross-matrix rendered directly from the saved test conditions."""
    names = ("τ", "J/ψ", "ψ′", "Υ", "D⁰", "D⁺", "Dₛ⁺", "B⁰", "B⁺", "W", "Z", "Λc⁺")
    navy, teal, dim, orange = "#123046", "#08776e", "#475e6a", "#f7b742"
    matrix = block["cross_percent"]
    stats = block["permutation"][0]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="772" '
           'viewBox="0 0 1040 772" role="img" aria-labelledby="title description">',
           '<title id="title">Welche Massen treffen welche Quantenzahlen?</title>',
           '<desc id="description">Elf Zeilen erreichen dieselben neun Massen. '
           'Nur die letzte Zeile erreicht sechs. Die Diagonale hat acht Treffer.</desc>',
           '<rect width="1040" height="772" rx="18" fill="#f5f8f7"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, s, size=17, color=navy, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

    def box(x, y, w, h, color, radius=5):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')

    label(38, 42, "MASSENSUCHE   /   GRUPPE 1                                      S012   ·   887848b", 15, teal, 700)
    label(38, 88, "Wie viel verraten die Quantenzahlen?", 34, navy, 700)
    label(38, 123, "Jede Zeile verwendet dieselben Quantenzahlen für alle zwölf Zielmassen.", 20, dim)
    label(40, 175, "Zuordnung", 16, dim, 700)
    label(149, 175, "|q| P Q", 16, dim, 700)
    for i, name in enumerate(names):
        label(235+i*37, 175, name, 16, dim, 700, "middle")
        y = 188+i*40
        label(40, y+23, name, 19, navy, 700)
        q, P, Q = block["rows"][i]["q_P_Q"]
        label(148, y+23, f"{q}  {P}  {Q}", 17, dim)
        for j, v in enumerate(matrix[i]):
            x = 219+j*37
            if i == j:
                box(x-2, y-2, 36, 36, orange, 6)
            hit = v is not None and v <= 1
            box(x, y, 32, 32, teal if hit else "#dce5e7")
            if hit:
                svg.append(f'<circle cx="{x+16}" cy="{y+16}" r="3" fill="white"/>')
    box(698, 155, 304, 504, navy, 14)
    label(722, 198, "Alle Zuordnungen", 20, "white", 700)
    label(722, 240, f'{stats["total"]:,}'.replace(",", "."), 33, "white", 700)
    label(722, 279, "Treffer je Zuordnung", 16, "#c8dae2")
    for j, n in enumerate((8, 9)):
        y = 317+76*j
        p = stats["histogram"][n]/stats["total"]
        label(722, y, f"{n} Treffer", 19, "white", 700)
        label(978, y, f"{100*p:.0f} %", 19, "white", 700, "end")
        box(722, y+13, 256, 14, "#3b586a")
        box(722, y+13, round(256*p), 14, orange if not j else "#6ad9c4")
    label(722, 479, "Originalzuordnung", 18, "#c8dae2")
    label(722, 520, f'{stats["observed"]} von 12', 30, orange, 700)
    for j, s in enumerate(("Nur die letzte Zeile", "ändert die Trefferzahl", "beim Vertauschen.")):
        label(722, 568+j*27, s, 18, "white")
    for i, (x, c, t) in enumerate(((40, teal, "≤ 1 % Abstand"), (253, "#dce5e7", "> 1 % Abstand"),
                                   (471, orange, "Rahmen um die ursprüngliche Zuordnung"))):
        box(x, 708, 23, 23, c)
        label(x+35, 726, t, 17)
    svg.extend(["</g>", "</svg>"])
    payload = "\n".join(svg)+"\n"
    path = ROOT / "07_outputs/figures/wessel_zuordnung.svg"
    if write:
        path.write_text(payload, encoding="utf-8", newline="\n")
    elif path.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored permutation plot differs")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = calculate()
    publish("wessel_slots", result, args.write)
    plot(result["variants"]["passed"]["tier1"], args.write)
    print(result["verified"])
    for key, block in result["variants"].items():
        print(key, block["caps"], [block[n]["summary"]["cumulative"]
                                   for n in ("tier1", "tier2", "background")])
