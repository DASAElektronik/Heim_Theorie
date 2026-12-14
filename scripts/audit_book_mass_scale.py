"""Etappe 57. H004 (1996), p372. Given labels and zones, no state selection or fit."""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction
import json
from math import comb
from pathlib import Path

if __package__:
    from . import audit_calibration_1982 as prev
else:
    import audit_calibration_1982 as prev

anchor, coupling, constants = prev.anchor, prev.coupling, prev.constants
ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "04_reconstruction/alpha_audit/book_mass_inputs.json"
OUTPUT = ROOT / "05_analysis/book_mass_scale_results.json"
INVERSES = prev.PAIRS["H019"]  # H004 p302 printed values, not the roots of (105)
bounds, overlap = prev.bounds, prev.overlap
ENDS = (0, 1)


def load_table():
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    rows = data["rows"]
    if len(set(r[0] for r in rows)) != len(rows) or len(rows) != 25 or sum(len(r[2]) for r in rows) != 26:
        raise ValueError("Expected 25 unique printed masses and 26 components")
    return data


def offsets(k):
    s = k*k+1
    return (3*2**(s-2), 2**s-1, 2**s+2*(-1)**k, 2**(s-1)-1)


def structure(x, coeff):
    """H004 (98e) times four, using (112b) coefficients."""
    a, b, c, d = x
    A, B, C = coeff
    return A*(a*(a+1))**2 + B*b*(2*b*b+3*b+1) + C*c*(c+1) + 4*d


def split(n, base, coeff):
    """Separate K,F,H as printed in (112a), to check the direct polynomial."""
    u, v, w, _ = n
    a, b, c, _ = base
    A, B, C = coeff
    mixed = (2*u*a*(1+3*(u+a+u*a)+2*(u*u+a*a))*A
             + 6*v*b*(1+v+b)*B + 2*w*c*C)
    return structure(base, coeff), structure(n, coeff), mixed


def evaluate(row, pi, inv_a, inv_b):
    """W depends only on the integer labels, zones and couplings, never on E."""
    name, code, charges, n, _ = row
    baryon, P, Q, kap = map(int, code)
    k, q = baryon+1, abs(charges[0])
    if {abs(v) for v in charges} != {q} or k not in (1, 2) or q > 2:
        raise ValueError(name)
    base = offsets(k)
    x = tuple(u+v for u, v in zip(n, base, strict=True))
    if min(x) < 0:
        raise ValueError("Nonnegative occupations required for the outer bounds")
    xi = (1+D(5).sqrt())/2
    eta = coupling.eta_k_q(pi, k=0, q=1)
    d11 = coupling.eta_k_q(pi, k=1, q=1)
    z = coupling.eta_k_q(pi, k=k, q=q)
    a, t = 1/inv_a, z.sqrt()
    # (98c). Letters H,G here are local to the zone coefficient.
    H = a*(1+t)*(xi/z**2)**(2*k+1)*z**3/3
    G = d11*(2*xi*z)**k*((1-t)/(1+t))**2/(D(1).exp()*z)
    coeff = ((1+t)/2, 2/(3*z), 2*(D(k-1).exp()/k-q*(H+G)))
    polynomial = structure(x, coeff)
    pieces = split(n, base, coeff)
    if abs(sum(pieces)-polynomial) > D("1e-45"):
        raise ArithmeticError("Mismatch with (112a)")
    # (111a,b), Y41 to Y44 = 1. Keep signed factors outside the positive product.
    values = prev.book_terms(pi, inv_a, inv_b)
    F1 = P*(P+Q)*(-1)**(P+Q)*(2-k+eta**3*(k-1))
    F2 = 1+4*xi/k*comb(P, 2)*(xi/6)**q
    Fq = (3-a+pi/2*(k-1)*D(3)**(2-D(q)/2))*(2*(d11*z).sqrt()+q*eta**2*(k-1))/t
    Fkap = 1+2*k*kap*xi/(3*eta**2)*(1+pi*xi**2*(P-Q)*(pi-5*D(q)/4))
    signed = F1*Fkap/F2
    tail = values["Bv"]*(P+Q)+4*q*values["r"]
    phi = signed*values["Av"]*Fq+tail
    return dict(k=k, q=q, x=x, K_F_H=pieces, polynomial=polynomial, phi=phi,
                signed=signed, Av=values["Av"], Fq=Fq, tail=tail, W=polynomial+phi)


def diagnose(row, pi):
    v = evaluate(row, pi, *map(D, INVERSES))
    a, b = map(bounds, INVERSES)
    lo = evaluate(row, pi, a[1], b[0])  # minimum alpha, minimum inverse beta
    hi = evaluate(row, pi, a[0], b[1])
    # Av and tail increase, Fq and polynomial decrease with alpha (weakly).
    # Forget correlations for an outer test. Signed multiplier can be negative.
    product = sorted((lo["signed"]*lo["Av"]*hi["Fq"], hi["signed"]*hi["Av"]*lo["Fq"]))
    W_bounds = (hi["polynomial"]+product[0]+lo["tail"], lo["polynomial"]+product[1]+hi["tail"])
    if not W_bounds[0] <= v["W"] <= W_bounds[1]:
        raise ArithmeticError(row[0])
    energy = bounds(row[-1])
    # Canonicalize exact zeros so their display exponent does not depend on precision.
    return dict(id=row[0], k=v["k"], q=v["q"], x=v["x"], printed_MeV=row[-1],
                K_F_H=tuple(z or D(0) for z in v["K_F_H"]), phi=v["phi"] or D(0),
                W=v["W"], W_bounds=W_bounds,
                S_central_W=prev.quotient(energy, (v["W"],)*2),
                S_outer=prev.quotient(energy, W_bounds))


def intersection(rows, key):
    left = max(rows, key=lambda r: r[key][0])
    right = min(rows, key=lambda r: r[key][1])
    lo, hi = left[key][0], right[key][1]
    return dict(max_lower_id=left["id"], max_lower=lo, min_upper_id=right["id"],
                min_upper=hi, common_MeV=(lo, hi) if lo <= hi else None)


def neutral_checks(data):
    """Exact integer sum at k=1, q=0. Conditional field assignments as in 53/56."""
    items = []
    for row in data["rows"]:
        name, code, charges, n, token = row
        if name not in ("eta", "e0", "pi0"):
            continue
        if code[0] != "0" or charges != [0] or (name == "eta" and code != "0000"):
            raise ValueError(name)
        x = tuple(u+v for u, v in zip(n, offsets(1), strict=True))
        integer = 4*sum(sum(j**power for j in range(1, count+1))
                        for count, power in zip(x, (3, 2, 1, 0)))
        e = anchor.rational_print_interval(token)
        field = data["assigned_field_keV"].get(name)
        sub = anchor.rational_print_interval(field) if field else (Fraction(0),)*2
        scale = tuple((e[i]-sub[1-i]/1000)/integer for i in ENDS)
        items.append(dict(id=name, integer=integer, subtracted_keV=field,
                          exact_MeV=list(map(str, scale)), S=tuple(map(anchor.decimal_fraction, scale))))
    lo = max(Fraction(r["exact_MeV"][0]) for r in items)
    hi = min(Fraction(r["exact_MeV"][1]) for r in items)
    return dict(rows=items, exact_common_MeV=[str(lo), str(hi)] if lo <= hi else None)


def scale_comparison(pi, rows, precision):
    """The first three profiles change only the explicitly named factors."""
    tokens = json.loads(constants.INPUT.read_text(encoding="utf-8"))["inputs"]
    ginit = constants.initialize(tokens, precision)
    gam_literal, u_literal = ginit["GAM"], ginit["FAKMEV"]
    plus = prev.book_terms(pi, *map(D, INVERSES))["plus"]
    raw = anchor.TOKENS
    h, g, e, eps, permeability = (bounds(raw[key]) for key in ("h", "gamma", "e", "epsilon0", "mu0"))
    c = anchor.decimal_fraction(anchor.C)
    cboxes = {"fixed_c": (c, c), "from_eps_mu": tuple(
        1/(eps[i]*permeability[i]).sqrt() for i in (1, 0))}

    def factor(hh, gg, cc):
        return plus*anchor.mass_scale(gg, hh/(2*pi), cc, D(1), pi)

    def scale(key, hh, gg, cc, ee):
        if key == "GINIT_product":
            return ginit["AMU"]*ginit["ALFP"]*u_literal
        mu_p = factor(hh, gam_literal if key == "gamma_only" else gg, cc)
        return mu_p*(u_literal if key == "U_only" else cc**2/(10**6*ee))

    profiles = {}
    groups = {"all": rows, "k1": [r for r in rows if r["k"] == 1],
              "k2": [r for r in rows if r["k"] == 2]}
    tests = {name: {key: intersection(group, key) for key in ("S_central_W", "S_outer")}
             for name, group in groups.items()}
    for key in ("book", "gamma_only", "U_only", "GINIT_product"):
        center = scale(key, D(raw["h"]), D(raw["gamma"]), c, D(raw["e"]))
        residuals = {r["id"]: (center*r["W"]-D(r["printed_MeV"]))*10**6 for r in rows}
        misses = [r["id"] for r in rows if not overlap((center, center), r["S_central_W"])]
        profile = dict(center_MeV=center, central_matches=len(rows)-len(misses),
                       central_misses=misses, calculated_minus_print_eV=residuals)
        for label, speeds in cboxes.items():
            # Fixed U reverses the monotonicity in c. Literal GINIT product is a point.
            interval = tuple(scale(key, h[i], g[1-i], speeds[1-i if key == "U_only" else i], e[1-i])
                             for i in ENDS)
            misses = [r["id"] for r in rows if not overlap(interval, r["S_outer"])]
            common = tests["all"]["S_outer"]["common_MeV"]
            profile[label] = dict(S_MeV=interval, separate_matches=len(rows)-len(misses),
                                  separate_misses=misses,
                                  common_overlap=common is not None and overlap(interval, common))
        profiles[key] = profile

    eta = next(r["S_outer"] for r in rows if r["id"] == "eta")
    inverse = {}
    for label, speeds in cboxes.items():
        gamma = tuple(prev.required_gamma(pi, plus, h[i], speeds[i], e[1-i], eta[1-i]) for i in ENDS)
        conversion = tuple(eta[i]/factor(h[1-i], g[i], speeds[i]) for i in ENDS)
        inverse[label] = dict(needed_gamma_SI=gamma, gamma_literal_in_range=gamma[0] <= gam_literal <= gamma[1],
                              needed_U_MeV_kg=conversion, U_literal_in_range=conversion[0] <= u_literal <= conversion[1])
    return dict(SI=raw, c_m_s=cboxes, gamma_literal_SI=gam_literal, U_literal_MeV_kg=u_literal,
                book_U_MeV_kg=c**2/(10**6*D(raw["e"])), profiles=profiles,
                intersections=tests, required_from_eta=inverse)


def root(x, n):
    """Enclose the positive nth root with integers only, x in (0, 6)."""
    unit = 10**20
    a, b = 0, 6*unit
    while b-a > 1:
        m = (a+b)//2
        if m**n*x.denominator <= x.numerator*unit**n:
            a = m
        else:
            b = m
    if not Fraction(a, unit)**n <= x < Fraction(b, unit)**n:
        raise ArithmeticError("Root enclosure failed")
    return Fraction(a, unit), Fraction(b, unit)


def field_coefficients():
    """Rational boundaries using (97) and (111b), independent of Decimal powers."""
    a, b = prev.atan_bounds(5), prev.atan_bounds(239)
    pi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    xi = tuple((1+v)/2 for v in root(Fraction(5), 2))
    eta = tuple(root(x**4/(x**4+4), 4)[i] for i, x in enumerate(pi))
    d = tuple(root(x**4/(x**4+5), 4)[i] for i, x in enumerate(pi))
    inv_alpha, inv_beta = map(anchor.rational_print_interval, INVERSES)
    alpha = 1/inv_alpha[1], 1/inv_alpha[0]
    # T of Etappe 56. Subtract the largest positive term for the lower bound.
    T = tuple((1-Fraction(2, 3)*xi[1-i]*eta[1-i]**2*(1-root(eta[i], 2)[i]))
              / root(eta[1-i], 3)[1-i] for i in ENDS)
    if not 0 < eta[0] <= eta[1] < 1 or T[0] <= eta[1]**2:
        raise ArithmeticError("Expected positive denominator in 1-r")
    # 1-r = T(1-eta)/(T-eta^2). Each product is positive.
    delta = tuple(T[i]*(1-eta[1-i])/(T[1-i]-eta[i]**2) for i in ENDS)
    Av = tuple(delta[i]*((pi[i]/3)**2+(eta[i]/d[1-i])**2*alpha[i]/(3*xi[1-i]))
               *inv_beta[i]/pi[1-i] for i in ENDS)
    Bv = tuple(alpha[i]*delta[i]**2/xi[1-i]**2 for i in ENDS)
    C = tuple(4*Av[i]*(3-alpha[1-i])*root(d[i], 2)[i] for i in ENDS)
    return dict(C=C, Bv=Bv, mu=tuple(1+2*xi[i]/(3*eta[1-i]**2) for i in ENDS),
                pi0=tuple(2/(1+4*xi[1-i]) for i in ENDS))


def field_checks(data, neutral):
    """Post-hoc localization. Comparisons before formatting are all rational."""
    f = field_coefficients()
    C, B = f["C"], f["Bv"]
    unit = (Fraction(1),)*2
    ratios = dict(e0=unit, mu=f["mu"], pi0=f["pi0"])
    ratios["pi0_118b"] = tuple(x/2 for x in f["pi0"])
    eta = next(r for r in neutral["rows"] if r["id"] == "eta")
    S = tuple(Fraction(x)*10**6 for x in eta["exact_MeV"])
    table = {k: anchor.rational_print_interval(v) for k, v in data["other_field_eV"].items()}
    table.update({k: tuple(x*1000 for x in anchor.rational_print_interval(v))
                  for k, v in data["assigned_field_keV"].items()})
    table["pi0_118b"] = table["pi0"]
    beta = table["beta"]
    ve = table["e0"]
    e0 = next(row[-1] for row in data["rows"] if row[0] == "e0")
    e0_low = anchor.rational_print_interval(e0)[0]*10**6
    phi = tuple(C[i]+2*B[i] for i in ENDS)
    phi_limit = Fraction("2.31526328")
    upper = S[1]*(216+phi_limit)
    if not (phi[1] < phi_limit and e0_low-upper > Fraction("0.035")):
        raise ArithmeticError("eta / e0 separation not certified")

    def dec(pair):
        return tuple(map(anchor.decimal_fraction, pair))

    terms = {"R": B, "P": B, "beta": tuple(2*x for x in B)}
    terms.update({k: tuple(r[i]*C[i]+2*B[i] for i in ENDS) for k, r in ratios.items()})
    comparisons, needed = {}, {}
    for key, term in terms.items():
        absolute = tuple(S[i]*term[i] for i in ENDS)
        row = dict(table_eV=dec(table[key]), from_eta_eV=dec(absolute), overlap=overlap(table[key], absolute))
        if key in ratios:
            r = ratios[key]
            required = tuple((table[key][i]-beta[1-i])/r[1-i] for i in ENDS)
            row["needed_SC_eV"] = dec(required)
            if key != "pi0_118b":
                needed[key] = required
            if key != "e0":
                # beta + r*(nu_e-beta). Coefficient of beta is negative for mu.
                rel = tuple(r[i]*ve[i]+(1-r[i])*beta[1-i if r[i] > 1 else i] for i in ENDS)
                row.update(from_e_and_beta_eV=dec(rel), relative_overlap=overlap(table[key], rel))
        comparisons[key] = row
    common = max(x[0] for x in needed.values()), min(x[1] for x in needed.values())
    theory = tuple(S[i]*C[i] for i in ENDS)
    return dict(phi_e0=dec(phi), strict_phi_upper=str(phi_limit), strict_e0_upper_eV=str(upper),
                printed_e0_min_eV=str(e0_low), strict_gap_eV=str(e0_low-upper),
                fields=comparisons, SC_from_eta_eV=dec(theory),
                necessary_SC_from_111_eV=dec(common) if common[0] <= common[1] else None,
                SC_overlap=overlap(theory, common))


def sensitivity(data, rows, profiles):
    """Post-hoc: one full last unit either way for tables only, same constants."""
    def wide(token):
        x = Fraction(token)
        lo, hi = anchor.rational_print_interval(token)
        return x-(hi-lo), x+(hi-lo)

    intervals = []
    for row in rows:
        e = tuple(map(anchor.decimal_fraction, wide(row["printed_MeV"])))
        intervals.append(dict(id=row["id"], S=prev.quotient(e, (row["W"],)*2)))
    hits = {key: sum(r["S"][0] <= p["center_MeV"] <= r["S"][1] for r in intervals)
            for key, p in profiles.items()}
    # Necessary test using only eta, nu(e0) and nu_beta. Do not infer joint feasibility.
    eta = next(r["printed_MeV"] for r in rows if r["id"] == "eta")
    eta_int = next(r["integer"] for r in neutral_checks(data)["rows"] if r["id"] == "eta")
    predicted_hi = wide(eta)[1]*10**6/eta_int*field_coefficients()["C"][1]
    required_lo = (1000*wide(data["assigned_field_keV"]["e0"])[0]
                   - wide(data["other_field_eV"]["beta"])[1])
    return dict(central_matches=hits, central_W_intersection=intersection(intervals, "S"),
                SC_max_eV=anchor.decimal_fraction(predicted_hi),
                SC_required_min_eV=anchor.decimal_fraction(required_lo),
                SC_separated=predicted_hi < required_lo)


def calculate(precision=60):
    with localcontext() as ctx:
        ctx.prec = precision
        pi = coupling.mathematical_pi()
        data = load_table()
        rows = [diagnose(row, pi) for row in data["rows"]]
        neutral = neutral_checks(data)
        scale = scale_comparison(pi, rows, precision)
        return prev.display(dict(
            profile=data["profile"], input=INPUT.relative_to(ROOT).as_posix(),
            scope="Table consistency only. Fixed labels and occupations. No empirical prediction.",
            units="S in MeV unless specified. W dimensionless. Half last printed digit. Numerical outer ranges except rational checks.",
            inverse_couplings=INVERSES, rows=rows, scale=scale,
            neutral=neutral, rational_followup=field_checks(data, neutral),
            post_hoc_full_last_unit=sensitivity(data, rows, scale["profiles"])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if result != calculate(90):
        raise SystemExit("60/90 digit results differ")
    if args.check:
        if result != json.loads(OUTPUT.read_text(encoding="utf-8")):
            raise SystemExit("Stored diagnostic differs")
        print("OK: 25 H004 rows, four scale checks, rational eta / e0 and field comparisons")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
