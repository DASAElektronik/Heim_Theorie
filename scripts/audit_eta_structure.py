"""Etappe 60. Necessary conditions for the H004 neutral eta series, not a state solver."""
import argparse
from fractions import Fraction as F
import json
from math import isqrt

if __package__:
    from . import audit_coupled_existence as proof, audit_eta_resonance as eta
else:
    import audit_coupled_existence as proof
    import audit_eta_resonance as eta

I = proof.Interval
OUTPUT = eta.OUTPUT.with_name("eta_structure_results.json")
PORT_INVERSES = ("137.03599976", "1.00001411")  # H010 C 622/625, Pascal 212/215


def limits(x, places=9):
    """Report a short, outward-rounded decimal enclosure without floats."""
    f = 10**places

    def show(n):
        return ("-" if n < 0 else "")+f"{abs(n)//f}.{abs(n)%f:0{places}d}"
    return [show((x.lo*f)//1), show(-((-x.hi*f)//1))]


def profiles():
    """Enclose (108–110) using the interval arithmetic from Etappe 32."""
    pi = 16*proof.atan_reciprocal_bounds(5)-4*proof.atan_reciprocal_bounds(239)
    e = proof.exp_positive_bounds(1)
    xi = (1+I.point(5).sqrt())/2
    g = 38+proof.exp_positive_bounds(F(1, 3)).reciprocal()
    ext = pi/(pi**4+4).sqrt().sqrt()
    # H004 (105). Both complementary roots use the same RHS.
    s, t = [(pi/(pi**4+4+k).sqrt().sqrt()).sqrt() for k in (1, 2)]
    theta = 5*ext+2*ext.sqrt()+1
    rhs = 9*theta*(1-s*(1-s)/(1+s)*t*(1-t)/(1+t))/(2*pi)**5
    split = (1-4*rhs**2).sqrt()

    def inverses(pair):
        return tuple(I.point(1/F(v)) for v in pair)
    cases = {
        "printed_inverses": inverses(eta.book.INVERSES),
        "printed_direct": tuple(I.point(F(v)) for v in eta.field.DIRECT),
        "equation_105": (((1-split)/2).sqrt(), ((1+split)/2).sqrt()),
        "H010": inverses(PORT_INVERSES),
    }
    inputs = json.loads(eta.book.constants.INPUT.read_text(encoding="utf-8"))["inputs"]

    def literal(key):
        return F(inputs[key].replace("Q", "E"))
    cases["H015"] = inverses([literal(key) for key in ("ALFA_inverse", "BETA_inverse")])
    for name, (alpha, beta) in cases.items():
        historical = name in ("H010", "H015")
        p, z = (I.point(literal("PI")), I.point(literal("XI"))) if name == "H015" else (pi, xi)
        external = p/(p**4+4).sqrt().sqrt()
        A11 = (p*e*z**2)**2*(1-4*p*alpha**2)/(2*external**2)
        A41 = (z*(2+(z*alpha)**2)-2*beta)/(2*beta-alpha)
        # H015 GINIT ISN0044 and the two H010 ports lack the book's leading beta.
        a = A41 if historical else beta*A41
        b = alpha*(beta-alpha)*I.point(F(3, 2)).sqrt()
        yield name, (g*(1+A11), a, b)


def total(params, N):
    if type(N) is not int or N < 0 or N == 1:
        raise ValueError("Only N=0 or integer N>=2 in this comparison")
    W, a, b = params
    return W*(1+a*N/(N+2)+b*I.point(N*(N-2)).sqrt())


def g2(y):
    return y*(y+1)*(2*y+1)//6


def triangular_root(n):
    return (isqrt(8*n+1)-1)//2


def prefixes(a):
    """All (a,b) with G2(b) <= a^3, and c_max with G3(c) <= b^2."""
    b = 0
    while g2(b) <= a**3:
        yield b, triangular_root(b*b)
        b += 1


def envelope(w):
    """Enlarge exp(-d/3) to [0,1] and permit every zero bandwidth.

    For each (a,b), the relaxed intervals for c=0..c_max touch at endpoints.
    Loop through the first a with a^3 > w.hi to include the next lower edge.
    """
    below, above, possible = None, None, []
    a = 0
    while True:
        for b, cap in prefixes(a):
            start = a**3+b*b
            stop = start+cap+1
            if stop < w.lo:
                below = stop if below is None else max(below, stop)
            elif start > w.hi:
                above = start if above is None else min(above, start)
                break
            else:
                possible.append([a, b])
        if a**3 > w.hi:
            break
        a += 1
    return dict(W1=limits(w), possible_prefixes=possible,
                excluded_gap=None if possible else [below, above])


def energy_counts(m, w):
    """Count weak structure candidates for m alone and with relaxed (108).

    With r=m-G1-G2, triangular(c) <= r <= triangular(c)+c.
    These disjoint integer intervals determine c and d uniquely for each prefix.
    """
    if type(m) is not int or m < 0:
        raise ValueError("Nonnegative integer index required")
    weak = strict = joint = 0
    a = 0
    while (base := (a*(a+1)//2)**2) <= m:
        for b, cap in prefixes(a):
            r = m-base-g2(b)
            if r < 0:
                break
            c = triangular_root(r)
            if c > cap:
                continue
            d = r-c*(c+1)//2
            weak += 1
            strict += int(g2(b) < a**3 and c*(c+1)//2 < b*b and d < c)
            t = a**3+b*b+c
            joint += int(w.lo <= t+1 and w.hi >= t)
        a += 1
    return dict(m=m, weak=weak, strict=strict, weak_and_relaxed_W1=joint)


def mass_gap_62(tokens):
    """Post hoc check of the gap between central occupations 27 and 28.

    Prefix bounds and all G_j are nondecreasing. Maximize d at c.
    The minimum above the gap ignores all positive outer contributions.
    """
    a = 27
    b, c = list(prefixes(a))[-1]
    left = (a*(a+1)//2)**2+g2(b)+c*(c+1)//2+c
    right = ((a+1)*(a+2)//2)**2
    token = next(t for n, t, _ in tokens if n == 62)
    bounds = {}
    for key, width in (("half", 1), ("full", 2)):
        ground = eta.field.box(tokens[0][1], width=width)
        target = eta.field.box(token, width=width)
        # One m unit has energy E(0)/59093 MeV. Treat both print intervals independently.
        lo = target[0]-ground[1]*left/59093
        hi = ground[0]*right/59093-target[1]
        bounds[key] = dict(possible_m=eta.spacing.indices(target, (F(0), F(0)),
                                                        tuple(g/236372 for g in ground)),
                           shortfall_MeV=limits(I.point(lo)), excess_MeV=limits(I.point(hi)))
    return dict(N=62, printed_MeV=token, upper_x=[a, b, c, c], excluded_m_gap=[left, right],
                post_hoc_print_bounds=bounds)


def historical_trace(w):
    """Certify the ordinary integer parts for the supplied total, even with 1e-7 added.

    H010 Pascal uses 1e-10, C 1e-7 on nonnegative arguments. The H015
    comparison assumes truncation. No source binary or compiler is emulated.
    """
    eps = F(1, 10**7)
    a = 0
    while (a+1)**3 <= w.lo:
        a += 1
    b = isqrt(int(w.lo-a**3))
    c = int(w.lo-a**3-b*b)
    R = w-a**3-b*b-c
    if not (w.hi < (a+1-eps)**3 and w.hi-a**3 < (b+1-eps)**2 and 0 < R.lo <= R.hi < 1-eps):
        raise ArithmeticError("First three integer parts or the ordinary W4 branch not certified")
    # d <= -3 ln(R) < d+1-eps follows by comparison with exp(-d/3).
    q = proof.exp_positive_bounds(F(1, 3)).reciprocal()
    d = 0
    while R.hi <= (q**(d+1)).lo:
        d += 1
    edge = q**(d+1)*proof.exp_positive_bounds(eps/3)
    if R.lo <= edge.hi:
        raise ArithmeticError("Fourth integer part not certified")
    return dict(W4=limits(R), x=[a, b, c, d], beta2=a**3-g2(b), W4_above_one=False)


def calculate():
    saved = json.loads(eta.OUTPUT.read_text(encoding="utf-8"))["profiles"]
    result = dict(scope="H004 fixed eta. Weak bandwidths, [0,1] for exp. Archive profiles conditional at N=21.",
                  profiles={}, historical={})
    for name, params in profiles():
        if name in ("H010", "H015"):
            w = total(params, 21)
            result["historical"][name] = dict(**envelope(w), **historical_trace(w))
            continue
        rows = []
        for state, check in zip(saved[name]["states"], saved[name]["checks"], strict=True):
            N = state["N"]
            w = total(params, N)
            if N != check["N"] or not F(limits(w)[0]) <= F(state["W1"]) <= F(limits(w)[1]):
                raise ArithmeticError("Recheck Etappe 59 and the independent enclosure")
            options = [energy_counts(m, w) for m in check["half"]["possible_m"]]
            rows.append(dict(N=N, mark=check["mark"], **envelope(w), energy_candidates=options))

        def orders(predicate):
            return sorted({r["N"] for r in rows[1:] if predicate(r)})
        excluded = orders(lambda r: r["excluded_gap"] is not None)
        joint = orders(lambda r: any(t["weak_and_relaxed_W1"] for t in r["energy_candidates"]))
        result["profiles"][name] = dict(rows=rows, excluded_W1_N=excluded, not_excluded_joint_N=joint)
    result["mass_gap_62"] = mass_gap_62(eta.inputs()[0])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if args.check:
        if result != json.loads(OUTPUT.read_text(encoding="utf-8")):
            raise SystemExit("Stored diagnostic differs")
        print("OK: relaxed eta structure bounds and two conditional archive profiles")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
