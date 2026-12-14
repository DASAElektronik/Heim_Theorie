"""Evaluate eq. (14) from J0033/J0032 without choosing occupations by mass."""
import argparse
import json
from math import comb, e, floor, pi, sqrt
from pathlib import Path

if __package__:
    from . import audit_resonance_selection as selection, heim_extended as eq
else:
    import audit_resonance_selection as selection
    import heim_extended as eq

base = selection.base
OUT = Path(__file__).resolve().parents[1] / "05_analysis/excitation_reading.json"
PRINT = json.loads((base.INPUT.parent / "eta_prime_inputs.json").read_text(encoding="utf-8"))
H013 = PRINT["editions"]["H013"]
CHANGES = ("omega", "theta", "eta", "signed", "scope")
ALL = frozenset(CHANGES)
VARIANTS = {"control": frozenset(), **{c: frozenset([c]) for c in CHANGES},
            "together": ALL, "minus": ALL | {"minus"}, "printed_scale": ALL | {"scale"}}


def coefficients(k, P, h, charge, changes=ALL):
    q = abs(charge)
    g = k-1
    j, l = comb(P, 2), comb(P, 3)
    _, B = eq.constants(k)
    t = eq.eta(q, k)
    alpha = 1/float(H013["inverse_alpha"]) if "scale" in changes else eq.ALPHA
    a2 = alpha**2
    sign = -1 if "minus" in changes else 1
    denom = eq.TH if "theta" in changes else 1
    T = 1.0
    if h:
        T += (4*alpha*(B+k+1)*(1+sign*5*a2)/((1-a2)*(1-5*a2))
              -2*(3*alpha/(4*pi))**2-q*(pi/2-1-a2*pi*e*(1+eq.R)/(2*denom*(1-6*a2))))
    omega = (1/k-.25) if "omega" in changes else (1-g*.25)/k
    a = (P**2*omega+g*(pi*l/4-eq.eta(1, 1)*j))/(T*t**2.5)
    numerator = eq.X if "eta" in changes else 1
    signed = charge if "signed" in changes else q
    first = 3/e + q*(8+t) + 4*pi*e/eq.R*(1-h)*(1-q*3*pi*numerator/(5*e*t))
    rest = (-2*g*j*(3-P)*(2*e*(eq.X+t)+pi*e*signed/(3*eq.R))
            +8*pi*e/eq.R*h*g*(e/eq.R-q/sqrt(e)))
    terms = P/k**3*(first+rest) if "scope" in changes else P/k**3*first+rest
    C = pi*(1-eq.R)**2*(1+sqrt(pi)*g+terms) + 2*e*h*q/eq.X**2*(2-k)*(1-eq.X)**2
    eta12 = eq.eta(1, 2)
    inner = ((1+eq.R)/2*(1+.75*eq.eta(1, 1)*eta12*l*g)
             +g*(eq.theta(eta12)/eq.TH-8*j/(P**2+1)))
    b = alpha*eq.TH*(P**2+1)*inner/(16*t**2.5)-C
    return a, b


def predict(k, P, charge, N, Q, h, changes=ALL):
    a, b = coefficients(k, P, h, charge, changes)
    W = eq.weight(k, P, Q, h, charge)
    T = W*(1+a*N/(N+1)+b*N)
    q = abs(charge)
    x, delta = eq.decompose(k, q, T)
    y = dict(a=a, b=b, T=T, x=x, residual=delta)
    if x is None:
        return y
    mass, kb = observables(k, P, charge, Q, x, changes)
    return dict(**y, mass=mass, kb=kb, failed=base.zone_checks(k, q, x)["failed"])


def observables(k, P, charge, Q, x, changes):
    q = abs(charge)
    c = eq.coefficients(k, q)
    mass = eq.energy(c, *x)+eq.shift(k, P, Q, charge)
    if "scale" in changes:
        mu = float(H013["mu_e31"])*float(H013["MeV_per_1e_minus31_kg"])
        plus = float(PRINT["alpha_plus"])
        minus = eq.X*(1+plus)-1
        mass = (mass-q*eq.CHARGE)/eq.UNIT*mu*plus+4*q*mu*minus
    return mass, c.n3*x[2]/2-x[3]


def last_zone(r, Q, h, y, changes):
    """Inverse diagnostic only. Infer d from tabulated KB, never fit it to mass."""
    k, q = r.k, abs(r.charge)
    a, b, rho = eq.coefficients(k, q).weights
    T = y["T"]
    u = floor((T/a)**(1/3))
    v = floor(sqrt((T-a*u**3)/b))
    w = floor((T-a*u**3-b*v**2)/rho)
    if y["x"] is not None and (u, v, w) != y["x"][:3]:
        raise ArithmeticError("Prefix mismatch")
    d = floor(rho*w-r.kb+.5)
    x = (u, v, w, d)
    m, kb = observables(k, r.P, r.charge, Q, x, changes)
    if d < 0:
        # Post hoc arithmetic extrapolation only. Never count as a valid last zone.
        return dict(x=x, possible=False, close=False, extrapolated_dM=m-r.mass,
                    extrapolated_dKB=kb-r.kb)
    origin, lo, hi, room = selection.interval(k, q, x)
    possible = lo < room
    # Interval for the slope b in f(N), conditional on the prefix and intercept.
    W = eq.weight(k, r.P, Q, h, r.charge)
    lower = y["b"]+((origin+lo)-T)/(W*r.N)
    upper = y["b"]+((origin+min(hi, room))-T)/(W*r.N)
    return dict(x=x, dM=m-r.mass, dKB=kb-r.kb, possible=possible,
                close=possible and abs(m-r.mass) <= selection.MASS_WINDOW,
                inside=selection.contains(k, q, x, T),
                b_interval=[lower, upper] if possible else None)


def compare(r, Q, h, changes):
    y = predict(r.k, r.P, r.charge, r.N, Q, h, changes)
    if y["x"] is None:
        return y
    dm, dk = y["mass"]-r.mass, y["kb"]-r.kb
    return dict(**y, dM=dm, dKB=dk,
                hit=abs(dm) <= selection.MASS_WINDOW and abs(dk) <= selection.KB_WINDOW)


def count(values):
    cases = [v for v in values if v["x"] is not None]
    hits = [v for v in cases if v["hit"]]
    return dict(n=len(values), defined=len(cases), mass=sum(abs(v["dM"]) <= .1 for v in cases),
                kb=sum(abs(v["dKB"]) <= .5 for v in cases), joint=len(hits),
                valid_joint=sum(not v["failed"] for v in hits))


def calculate():
    rows = []
    for r in map(selection.manuscript, base.inputs()):
        Q, h = base.family(r)
        item = dict(name=r.name, k=r.k, P=r.P, charge=r.charge, Q=Q, h=h, N=r.N, target_MeV=r.mass,
                    target_KB=r.kb, profiles={p: compare(r, Q, h, changes) for p, changes in VARIANTS.items()})
        y = item["profiles"]["together"]
        if y["x"] is not None:
            y["bound_9a"] = selection.check_9a(r, y["x"][0])
        item["last_zone"] = {p: last_zone(r, Q, h, item["profiles"][p], VARIANTS[p])
                             for p in ("together", "printed_scale")}
        if r.k == 1 and r.P == 0:
            item["eta"] = compare(r, 0, 0, ALL)
        rows.append(item)
    summary = {key: {p: count([r["profiles"][p] for r in rows if r["k"] == k]) for p in VARIANTS}
               for key, k in [("mesons", 1), ("baryons", 2)]}
    for key, k in [("mesons", 1), ("baryons", 2)]:
        full = [r["profiles"]["together"] for r in rows if r["k"] == k]
        summary[key]["together"]["all_bounds"] = sum(
            bool(y.get("hit") and not y["failed"] and y["bound_9a"] is True) for y in full)
        for p in ("together", "printed_scale"):
            summary[key][p]["inverse_last"] = sum(r["last_zone"][p]["close"] for r in rows if r["k"] == k)
    summary["eta"] = count([r["eta"] for r in rows if "eta" in r])
    return dict(summary=summary, rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = base.rounded(calculate())
    payload = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored forward results differ")
    print(json.dumps(result["summary"], ensure_ascii=False))
