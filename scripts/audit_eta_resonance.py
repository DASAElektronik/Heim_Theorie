"""Etappe 59. H004 (1996) eta only, from N to zones, then to energy."""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from math import isqrt

if __package__:
    from . import audit_neutral_spacing as spacing
else:
    import audit_neutral_spacing as spacing

field = spacing.field
book = field.book
OUTPUT = field.OUTPUT.with_name("eta_resonance_results.json")
LIMIT, MAX_MEV = 2488, "35354.49"  # H004 p.372, read 2026-12-14
OFFSET = book.offsets(1)


def parameters():
    pi = book.coupling.mathematical_pi()
    inv = field.prev.sheet("H019", pi)["calculated_inverses"]
    pairs = dict(printed_inverses=[1/D(x) for x in book.INVERSES],
                 printed_direct=list(map(D, field.DIRECT)), equation_105=[1/x for x in inv])
    xi = (1+D(5).sqrt())/2
    eta_ext = pi/(pi**4+4).sqrt().sqrt()  # (98), distinct from the meson
    for name, (alpha, beta) in pairs.items():
        # (108–110c), only the surviving terms with Y_i=1, k=1, BPQκ=0000, q=0
        A11 = (pi*D(1).exp()*xi**2)**2*(1-4*pi*alpha**2)/(2*eta_ext**2)
        W = (38+(-D(1)/3).exp())*(1+A11)
        a = beta*(xi*(2+(xi*alpha)**2)-2*beta)/(2*beta-alpha)
        b = alpha*(beta-alpha)*D("1.5").sqrt()
        yield name, dict(alpha=alpha, beta=beta, W=W, a=a, b=b)


def excitation(N, params):
    # At N=1 the principal sqrt(-1)=i cancels the last term of (110).
    f = params["a"]*N/(N+2) if N else D(0)
    if N >= 2:
        f += params["b"]*D(N*(N-2)).sqrt()
    return f


def select(N, params):
    if type(N) is not int or not 0 <= N <= LIMIT:
        raise ValueError("eta order outside H004 p.372")
    return select_real(N, params)


def select_real(N, params):
    """Decimal selection, also usable at the half orders of the H003 comparison."""
    f = excitation(N, params)
    total = params["W"]*(1+f)
    # pp.340–341. For unit weights the first three steps use exact integers.
    rest = int(total)
    u = 0
    while (u+1)**3 <= rest:
        u += 1
    rest -= u**3
    v = isqrt(rest)
    w = rest-v*v
    R = total-int(total)
    raw = -3*R.ln() if R else None
    capped = raw is None or raw > w
    z = w if capped else int(raw)
    x = [u, v, w, z]
    return dict(N=N, f=f, W1=total, R=R, W5=raw, capped=capped,
                residual_108=(-D(z)/3).exp()-R, **structure(x))


def structure(x):
    u, v, w, z = x
    G = [(u*(u+1)//2)**2, v*(v+1)*(2*v+1)//6, w*(w+1)//2, z]
    return dict(x=x, n=[i-j for i, j in zip(x, OFFSET, strict=True)], G=G, m=sum(G),
                beta_107a=[u**3-G[1], v*v-G[2], w-z])


def inputs():
    rows = json.loads(spacing.INPUT.read_text(encoding="utf-8"))["eta"]
    ground = next(r for r in book.load_table()["rows"] if r[0] == "eta")
    scale = json.loads(book.OUTPUT.read_text(encoding="utf-8"))["scale"]["profiles"]
    scales = dict(book=F(scale["book"]["center_MeV"]), eta_ground=F(ground[-1])/236372)
    return [[0, ground[-1], ""], *rows], scales


def boundary(params, ground, token, scales):
    """Post hoc diagnostic (113–113c). Sequential floor is an assumption."""
    u = v = w = 0
    while (u+1)**3 <= 4*ground["m"]:
        u += 1
    while (v+1)*(v+2)*(2*v+3) <= 6*u**3:
        v += 1
    while (w+1)*(w+2) <= 2*v*v:
        w += 1
    top = structure([u, v, w, w])
    target = u**3+v*v+w+(-D(w)/3).exp()
    N = 2
    while params["W"]*(1+excitation(N+1, params)) <= target:
        N += 1
    last = select(LIMIT, params)
    return dict(assumption="(113) and (113a) floored successively. Compare M_max and M_L separately.",
                target=target, N_floor=N, next_W1=params["W"]*(1+excitation(N+1, params)),
                last=last, top=top, m_gap=top["m"]-last["m"],
                maximum_check=compare(dict(N=LIMIT, **top), MAX_MEV, "limit", token, scales))


def compare(state, token, mark, ground, scales):
    m = state["m"]
    result = dict(N=state["N"], printed_MeV=token, mark=mark, m=m)
    for name, width in (("half", 1), ("full", 2)):
        energy = field.box(token, width=width)
        scale = field.box(ground, F(1, 236372), width)
        possible = spacing.indices(energy, (F(0), F(0)), scale)
        result[name] = dict(possible_m=possible, compatible=m in possible,
                            S_eV=field.dec([v*10**6/(4*m) for v in energy]))
    for name, S in scales.items():
        E = 4*m*S
        lo, hi = field.box(token)
        result[name] = dict(E_MeV=book.anchor.decimal_fraction(E),
                            difference_eV=book.anchor.decimal_fraction((E-F(token))*10**6),
                            in_half_unit=lo <= E <= hi)
    return result


def calculate(precision=60):
    with localcontext() as ctx:
        ctx.prec = precision
        tokens, scales = inputs()
        result = dict(scope="H004 pp.372–373. eta at fixed N. Unit Y, ordinary TRC, no reassignment.",
                      S_MeV={k: book.anchor.decimal_fraction(v) for k, v in scales.items()}, profiles={})
        for name, params in parameters():
            states = [select(N, params) for N, _, _ in tokens]
            checks = [compare(row, t, mark, tokens[0][1], scales)
                      for row, (_, t, mark) in zip(states, tokens, strict=True)]
            resonance = checks[1:]
            signs = {r["N"]: min(r["beta_107a"]) for r in states[1:]}
            summary = dict(positions=len(resonance), unique_N=len(set(r["N"] for r in resonance)),
                           **{key: sum(r[key]["compatible"] for r in resonance) for key in ("half", "full")},
                           **{key: sum(r[key]["in_half_unit"] for r in resonance) for key in scales},
                           negative_bandwidth_N=sorted(n for n, value in signs.items() if value < 0),
                           zero_minimum_N=sorted(n for n, value in signs.items() if value == 0))
            limit = boundary(params, states[0], tokens[0][1], scales)
            result["profiles"][name] = dict(params=params, summary=summary, states=states,
                                            checks=checks, limit=limit)
        return field.prev.display(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if result != calculate(90):
        raise SystemExit("60/90 digit results differ")
    if args.check:
        if result != json.loads(OUTPUT.read_text(encoding="utf-8")):
            raise SystemExit("Stored diagnostic differs")
        print("OK: eta ground, 35 printed resonance entries and separate limit in three profiles")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
