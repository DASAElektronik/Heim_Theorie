"""Etappe 62. One conditional H004 (107a) reset at fixed N and a separate exact (108) test."""
import argparse
from fractions import Fraction as F
import json
from math import ceil, floor, isqrt

if __package__:
    from . import audit_eta_structure as structure
else:
    import audit_eta_structure as structure

eta, proof, I, limits = structure.eta, structure.proof, structure.I, structure.limits
OUTPUT = eta.OUTPUT.with_name("eta_107a_results.json")
ORDERS = (9, 36, 130, 307, 317)
WIDTHS = (("half", 1), ("full", 2))
FACTOR = proof.exp_positive_bounds(F(1, 3)).reciprocal()


def bracket(W):
    """Separate the fractional part from all possible exp(-d/3), d a nonnegative integer."""
    base = W.lo//1
    R = W-base
    if not 0 < R.lo <= R.hi < 1:
        raise ArithmeticError("No certified noninteger fractional part")
    d = 0
    top = I.point(1)
    while True:
        bottom = top*FACTOR
        if bottom.hi < R.lo and R.hi < top.lo:
            return base, R, d, min(R.lo-bottom.hi, top.lo-R.hi)
        if bottom.lo <= R.hi:
            raise ArithmeticError("Exponential bracket unresolved")
        d += 1
        top = bottom


def selection(base, d):
    """The first three integer decisions and ordinary truncation with the printed cap."""
    u = 0
    while (u+1)**3 <= base:
        u += 1
    v = isqrt(base-u**3)
    w = base-u**3-v*v
    return [u, v, w, min(w, d)]


def reset(x):
    """Formal application only. A beta4=1 precursor need not exist for empty zones."""
    u, v, w, d = x
    if any(type(n) is not int or n < 0 for n in x) or d != w:
        raise ValueError("Nonnegative integer occupations with beta4=0 required")
    return [u, v, w+1, 0]


def joint(base, indices):
    """All candidates at fixed energy with the last term of (108) relaxed to [0,1].

    For noninteger W the integer part u^3+v^2+w must equal floor(W).
    Each m then fixes d. The weak set even allows w=d=0.
    """
    weak = strict = 0
    u = 0
    while u**3 <= base:
        g1 = (u*(u+1)//2)**2
        for v, cap in structure.prefixes(u):
            w = base-u**3-v*v
            if w < 0:
                break
            if w > cap:
                continue
            g2, g3 = structure.g2(v), w*(w+1)//2
            for m in indices:
                d = m-g1-g2-g3
                if 0 <= d <= w:
                    weak += 1
                    strict += int(g2 < u**3 and g3 < v*v and d < w)
        u += 1
    return dict(weak=weak, strict=strict)


def energy_indices(ground, token, width):
    target = eta.field.box(token, width=width)
    step = eta.field.box(ground, unit=F(1, 59093), width=width)
    return list(range(ceil(target[0]/step[1]), floor(target[1]/step[0])+1))


def diagnostics(x, W, ground, token, indices):
    u, v, w, d = x
    state = eta.structure(x)
    lhs = u**3+v*v+w+FACTOR**d
    m = state["m"]
    energy = F(ground)*m/59093
    return dict(x=x, beta=state["beta_107a"], m=m, lhs_108=limits(lhs), residual_108=limits(lhs-W),
                delta_ordered=u**3 >= v*v >= w >= 1, energy_MeV=limits(I.point(energy)),
                minus_print_keV=limits(I.point((energy-F(token))*1000)),
                compatible={key: m in candidates for key, candidates in indices.items()})


def analyze(params, tokens, prior):
    ground = tokens[0][1]
    reference = {state["N"]: state for state in prior["states"]}
    cases, exponents, margins = [], {}, {}
    admitted = {key: {"weak": [], "strict": []} for key, _ in WIDTHS}
    seen = {}
    for N, token, mark in tokens[1:]:
        if N in seen:
            if token != seen[N]:
                raise ValueError("Distinct energies at a repeated order")
            continue
        seen[N] = token
        W = structure.total(params, N)
        base, R, d, margins[N] = bracket(W)
        exponents[str(N)] = d
        x = selection(base, d)
        if x != reference[N]["x"]:
            raise ArithmeticError("Etappe 59 and the certified selection differ")
        indices = {key: energy_indices(ground, token, width) for key, width in WIDTHS}
        counts = {key: joint(base, candidates) for key, candidates in indices.items()}
        for key in counts:
            for kind, count in counts[key].items():
                if count:
                    admitted[key][kind].append(N)
        if N not in ORDERS:
            continue
        w, last = x[2:]
        row = dict(N=N, printed_MeV=token, mark=mark, W1=limits(W), R=limits(R),
                   floor_log=d, energy_indices=indices, joint=counts,
                   selected=diagnostics(x, W, ground, token, indices), reset=None)
        if last == w:
            if not (FACTOR**w).lo > R.hi:
                raise ArithmeticError("Strict cap not certified")
            after = diagnostics(reset(x), W, ground, token, indices)
            row["reset"] = dict(precursor_d=w-1 if w else None, after=after,
                                change_m=after["m"]-row["selected"]["m"],
                                change_lhs_108=limits(2-FACTOR**w))
        cases.append(row)
    if [r["N"] for r in cases] != list(ORDERS):
        raise ValueError("Check printed order list")
    closest = min(margins, key=margins.get)
    return dict(cases=cases, admitted_joint_N=admitted,
                exact_108=dict(bracket_d=exponents, smallest_bound_N=closest,
                               absolute_lower_bound=limits(I.point(margins[closest]), 12)[0]))


def calculate():
    prior = json.loads(eta.OUTPUT.read_text(encoding="utf-8"))["profiles"]
    tokens = eta.inputs()[0]
    params = dict(structure.profiles())
    ground = tokens[0][1]
    return dict(scope="H004 fixed eta. Single formal reset, relaxed joint counts and independent exact (108) test.",
                ground_MeV=ground, step_keV=limits(I.point(F(ground)*1000/59093), 12),
                step_full_keV=limits(I(*eta.field.box(ground, unit=F(1000, 59093), width=2)), 12),
                profiles={key: analyze(params[key], tokens, prior[key])
                          for key in ("printed_inverses", "printed_direct", "equation_105")})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if args.check:
        if result != json.loads(OUTPUT.read_text(encoding="utf-8")):
            raise SystemExit("Stored (107a) results differ")
        print("OK: five eta boundary cases and exact remainder brackets in three profiles")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
