"""Etappe 61. Conditional tests of two spin substitutions and a charge change at fixed eta ground state."""
import argparse
from fractions import Fraction as F
import json
from math import ceil

if __package__:
    from . import audit_eta_structure as structure
else:
    import audit_eta_structure as structure

proof, eta, I = structure.proof, structure.eta, structure.I
limits = structure.limits
OUTPUT = eta.OUTPUT.with_name("eta_114_results.json")
WIDTHS = (("half", 1), ("full", 2))


def coefficients():
    """H004 (97), (98c), (111b). Fixed inverse pair, Y_i=1, k=1."""
    pi = 16*proof.atan_reciprocal_bounds(5)-4*proof.atan_reciprocal_bounds(239)
    e = proof.exp_positive_bounds(1)
    xi = (1+I.point(5).sqrt())/2
    alpha = I.point(1/F(eta.book.INVERSES[0]))
    h = pi/(pi**4+4).sqrt().sqrt()
    cube = I(eta.book.root(h.lo, 3)[0], eta.book.root(h.hi, 3)[1])
    common = (1-2*xi*h**2*(1-h.sqrt())/3)/cube
    r = (common/h-1)/(common/h**2-1)
    Bv = alpha*(1-r)**2/xi**2
    d11 = pi/(pi**4+5).sqrt().sqrt()
    weights = {}
    for q in range(4):
        z = pi/(pi**4+5*q**4).sqrt().sqrt() if q else I.point(1)
        t = z.sqrt()
        H = alpha*(1+t)*xi**3/(3*z**3)
        G = 2*xi*d11/e*((1-t)/(1+t))**2
        weights[q] = ((1+t)/2, 1/z, 1-q*(H+G))
    if min(r.lo, Bv.lo) <= 0 or any(v.lo <= 0 for row in weights.values() for v in row):
        raise ArithmeticError("Positive field and zone coefficients required")
    return r, Bv, weights


def spin_excitation(params, N, Q):
    """Own formal substitution in (110–110b) only. Q=2J, k=1, P=kappa=0."""
    if type(Q) is not int or Q < 0 or type(N) is not int or N < 2:
        raise ValueError("Integer Q>=0 and N>=2 required")
    _, a, b = params
    return (1-Q)*(a*N/(N+2)+b*I.point(N*(N-2)).sqrt()/(1+Q))


def field_only(S, E, Bv, gap):
    """Necessary lower bound on Q if only Phi changes, even ignoring (108)."""
    left, right = gap
    increment = S*Bv
    shortfall = E-4*S*left
    if min(shortfall.lo, increment.lo, (4*S*right-E).lo) <= 0:
        raise ArithmeticError("Cannot bound the field-only substitution")
    return dict(eV_per_Q=limits(increment*10**6), shortfall_MeV=limits(shortfall),
                necessary_Q_at_least=ceil(shortfall.lo/increment.hi))


def generator(params, N, weights):
    """Only g in (108) changes after reduction at k=1, P=Q=kappa=0."""
    a1, a2, a3 = weights
    tail = proof.exp_positive_bounds(F(1, 3)).reciprocal()
    return structure.total(params, N)*(27*a1+9*a2+2*a3+tail)/(38+tail)


def count_candidates(weights, W, mass):
    """Relax (108)'s exponential to [0,1] independently of the integer d.

    mass = E/(4 S) - q r. W counts triples. Energy and joint counts refer
    to quadruples. Use the existing exact interval grid for integer arithmetic.
    """
    scale = proof.SCALE

    def grid(box):
        return int(box.lo*scale), int(box.hi*scale)

    (a, A), (b, B), (c, C) = map(grid, weights)
    if min(a, b, c) <= 0:
        raise ValueError("Enumeration requires three positive weights")
    wl, wh = grid(W)
    ml, mh = grid(mass)
    w_count = energy = joint = 0
    below = above = None
    u = 0
    while True:
        u3 = u**3
        g1 = (u*(u+1)//2)**2
        for v, cap in structure.prefixes(u):
            g2 = structure.g2(v)
            w_lo, w_hi = a*u3+b*v*v, A*u3+B*v*v+scale
            m_lo, m_hi = a*g1+b*g2, A*g1+B*g2
            # All larger v,w also exceed both targets. Keep the next W edge.
            if w_lo > wh and m_lo > mh:
                above = w_lo if above is None else min(above, w_lo)
                break
            for w in range(cap+1):
                start, end = w_lo+c*w, w_hi+C*w
                possible = start <= wh and end >= wl
                if end < wl:
                    below = end if below is None else max(below, end)
                elif start > wh:
                    above = start if above is None else min(above, start)
                w_count += possible
                g3 = w*(w+1)//2
                # Intersect 0..w with the integer d for which the energy intervals overlap.
                first = max(0, -((m_hi+C*g3-ml)//scale))
                last = min(w, (mh-m_lo-c*g3)//scale)
                count = max(0, last-first+1)
                energy += count
                if possible:
                    joint += count
        if a*u3 > wh and a*g1 > mh:
            break
        u += 1
    gap = None
    if not w_count and below is not None and above is not None:
        # Round the open excluded gap inward.
        gap = [limits(I.point(F(below, scale)))[1], limits(I.point(F(above, scale)))[0]]
    return dict(W1_triples=w_count, energy_tuples=energy, joint_tuples=joint,
                open_W1_gap=gap, first_u_above_both=u)


def calculate():
    tokens = eta.inputs()[0]
    printed = {n: token for n, token, _ in tokens if n in (0, 21, 62)}
    params = dict(structure.profiles())["printed_inverses"]
    _, a, b = params
    if min(a.lo, b.lo) <= 0:
        raise ArithmeticError("Positive excitation coefficients required")
    r, Bv, weights = coefficients()
    gap = structure.mass_gap_62(tokens)["excluded_m_gap"]
    spin = dict(A41=limits(a), A54=limits(b), Bv=limits(Bv, 15), neutral_m_gap=gap,
                formal_f_62={str(Q): limits(spin_excitation(params, 62, Q)) for Q in range(3)},
                field_only_62={})
    result = dict(scope="H004 own substitutions, fixed neutral ground. Weak bandwidths, [0,1] for exp.",
                  inverses=list(eta.book.INVERSES), printed_MeV={str(k): v for k, v in printed.items()},
                  r=limits(r, 15), spin=spin, charge=[])
    energies = {key: {n: I(*eta.field.box(t, width=width)) for n, t in printed.items()}
                for key, width in WIDTHS}
    for key, E in energies.items():
        S = E[0]/236372
        spin["field_only_62"][key] = field_only(S, E[62], Bv, gap)
    for q, coeff in weights.items():
        row = dict(q=q, weights=[limits(x, 12) for x in coeff], orders=[])
        for N in (62, 21):
            W = generator(params, N, coeff)
            case = dict(N=N, W1=limits(W))
            for key, E in energies.items():
                S = E[0]/236372
                case[key] = count_candidates(coeff, W, E[N]/(4*S)-q*r)
            row["orders"].append(case)
        result["charge"].append(row)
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
            raise SystemExit("Stored (114) diagnostic differs")
        print("OK: eta (114) spin and charge diagnostics")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
