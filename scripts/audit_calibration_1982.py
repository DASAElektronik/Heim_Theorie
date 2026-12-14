"""Etappe 56. Compare two source sheets and test the printed H004 profile only."""
import argparse
from datetime import date, timedelta
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from pathlib import Path

if __package__:
    from . import audit_alpha as coupling, audit_constants_anchor as anchor
    from . import audit_h015_electron as desy, audit_historical_constants as constants
else:
    import audit_alpha as coupling
    import audit_constants_anchor as anchor
    import audit_h015_electron as desy
    import audit_historical_constants as constants

OUTPUT = Path(__file__).resolve().parents[1] / "05_analysis/calibration_1982_results.json"
# Inverse couplings on sheet 2. H019 matches the printed H004 (105) values.
PAIRS = {"H018": ("137.03602725", "1.00001411"),
         "H019": ("137.03596147", "1.00001363")}
BOOK_MEV = {"charged": "0.5110034", "neutral": "0.5068833"}  # H004 p372
FIELD_KEV = "5.375675"  # H004 p376, assignment as in Etappe 53
JOBS = (("F15HDS99", 1286, 205, "15:00:40", 55),
        ("F15HDS06", 173, 223, "09:21:56", 83))
bounds = coupling.printing_interval
overlap = coupling.intervals_overlap


def dates():
    first = date(1982, 1, 1)
    reference = date(1982, 7, 26)
    return [dict(name=name, job=job, h017_page=page, start_time=time,
                 date_field=f"82.{day:03}", date=(first+timedelta(days=day-1)).isoformat(),
                 days_from_july26=day-1-(reference-first).days)
            for name, job, day, time, page in JOBS]


def sheet(source, pi):
    eta = coupling.eta_k_q(pi, k=0, q=1)
    theta = 5*eta + 2*eta.sqrt() + 1
    factors = []
    for k in (1, 2):
        z = coupling.eta_k_q(pi, k=k, q=1)
        ratio = (1-z.sqrt())/(1+z.sqrt())
        factors.append(ratio/z if source == "H018" else ratio*z.sqrt())
    rhs = 9*theta*(1-factors[0]*factors[1])/(2*pi)**5
    computed = [1/a for a in coupling.solve_branches(rhs)]
    pair = PAIRS[source]
    check = coupling.check_printed_pair(*pair, reciprocal=True)
    return dict(printed_inverses=pair, A=factors, calculated_inverses=computed,
                within_print=[lo <= x <= hi for x, (lo, hi) in zip(computed, map(bounds, pair))],
                squared_sum_range=check["squared_sum_rounding_interval"],
                complementary=check["compatible_with_complementary_branches"])


def book_terms(pi, inv_alpha, inv_beta):
    """H004 (97), (98b/c), (111), (112). k=P=Q=1, kappa=0, n_j=0, Y=1."""
    xi = (1+D(5).sqrt())/2
    eta = coupling.eta_k_q(pi, k=0, q=1)
    d = coupling.eta_k_q(pi, k=1, q=1)
    s = d.sqrt()
    alpha = 1/inv_alpha
    common = (1-D(2)/3*xi*eta**2*(1-eta.sqrt())) / eta**(D(1)/3)
    plus, minus = common/eta**2-1, common/eta-1
    r = minus/plus
    # q=0 gives eta_01=1, a1=a2=a3=1. The charged K decreases with alpha.
    a3 = 1-alpha*(1+s)*xi**3/(3*d**3)-2*xi*d*((1-s)/(1+s))**2/D(1).exp()
    K = 144*(1+s)/2 + 56/d + 12*a3 + 4
    Av = (1-r)*((pi/3)**2+(eta/d)**2*alpha/(3*xi))*inv_beta/pi
    Bv = alpha*(1-r)**2/xi**2
    spin = 4*Av*(3-alpha)*s + 2*Bv
    return dict(plus=plus, minus=minus, r=r, K=K, Av=Av, Bv=Bv,
                spin=spin, phi_e=spin+4*r, charged=plus*(K+spin+4*r),
                neutral=plus*(216+spin))


def book_envelopes(pi):
    """Outer numerical boxes. Bound positive products separately, even if correlated."""
    a, b = map(bounds, PAIRS["H019"])
    low = book_terms(pi, a[1], b[0])   # smallest alpha and 1/beta
    high = book_terms(pi, a[0], b[1])
    s = coupling.eta_k_q(pi, k=1, q=1).sqrt()
    spin_low = 4*low["Av"]*(3-1/a[0])*s + 2*low["Bv"]
    spin_high = 4*high["Av"]*(3-1/a[1])*s + 2*high["Bv"]
    r, plus = low["r"], low["plus"]
    return {"charged": (plus*(high["K"]+spin_low+4*r), plus*(low["K"]+spin_high+4*r)),
            "neutral": (plus*(216+spin_low), plus*(216+spin_high))}


def quotient(numer, denom):
    if not (0 < numer[0] <= numer[1] and 0 < denom[0] <= denom[1]):
        raise ValueError("Positive ordered intervals required")
    return numer[0]/denom[1], numer[1]/denom[0]


def energy(pi, factor, h, gamma, c, charge):
    mu = anchor.mass_scale(gamma, h/(2*pi), c, D(1), pi)
    return mu*factor*c**2/(D("1e6")*charge)


def required_gamma(pi, factor, h, c, charge, mev):
    mass = mev*D("1e6")*charge/c**2
    return anchor.gamma_from_anchor(mass, factor, h/(2*pi), c, D(1), pi)


def check_scale(pi, de, speeds, table):
    h, g, e = (bounds(anchor.TOKENS[key]) for key in ("h", "gamma", "e"))
    # Energy ~ D h^(5/6) gamma^(-1/6) c^(3/2) / e, all input domains positive.
    forward = tuple(energy(pi, de[i], h[i], g[1-i], speeds[i], e[1-i]) for i in (0, 1))
    inverse = tuple(required_gamma(pi, de[i], h[i], speeds[i], e[1-i], table[1-i])
                    for i in (0, 1))
    return dict(c_m_s=speeds, forward_MeV=forward, overlaps_printed_MeV=overlap(forward, table),
                required_gamma_SI=inverse, overlaps_printed_gamma=overlap(inverse, g))


def neutral_difference(pi, c, c_bounds, plus):
    """Follow-up: subtract the shared neutral phi term per (112), (118a)."""
    field = bounds(FIELD_KEV)
    neutral = bounds(BOOK_MEV["neutral"])
    difference = tuple(neutral[i]-field[1-i]/1000 for i in (0, 1))
    factor = 216*plus
    return dict(field_keV=FIELD_KEV, table_difference_MeV=difference, D_difference=factor,
                exact_separation=separation_certificate(),
                historical_c=check_scale(pi, (factor, factor), (c, c), difference),
                c_from_printed_eps_mu=check_scale(pi, (factor, factor), c_bounds, difference))


def atan_bounds(n):
    """Alternating series brackets for atan(1/n), n > 1."""
    lo = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(12))
    return lo, lo + F(1, 25*n**25)


def separation_certificate():
    """Rational lower bound for (E0 - E_field) under (97), no alpha/beta or F_S."""
    a, b = atan_bounds(5), atan_bounds(239)
    # Machin's identity, followed by eta^4 = pi^4 / (pi^4 + 4).
    pi_lo, pi_hi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    lo, hi = F("0.989989640819"), F("0.989989640820")
    root_lo, xi_hi = F("0.9949822314"), F("1.618033989")
    if not (lo**4 < pi_lo**4/(pi_lo**4+4) < pi_hi**4/(pi_hi**4+4) < hi**4
            and root_lo**2 < lo and (2*xi_hi-1)**2 > 5):
        raise ArithmeticError("Auxiliary root bounds failed")
    numerator = 1-F(2, 3)*xi_hi*hi**2*(1-root_lo)
    plus_lo = F("0.0183221150")
    if numerator**3 <= (1+plus_lo)**3*hi**7:
        raise ArithmeticError("Scale coefficient bound failed")
    box = {k: anchor.rational_print_interval(v) for k, v in anchor.TOKENS.items()}
    c_lo = 299792375
    if not (c_lo <= anchor.C and c_lo**2*box["epsilon0"][1]*box["mu0"][1] < 1):
        raise ArithmeticError("Speed bound failed")
    # Substitute hbar=h/(2*pi). Take the 12th power to remove all radicals.
    lower_power = ((216*plus_lo)**12 * box["h"][0]**10 * c_lo**18 /
                   (96**2 * box["gamma"][1]**2 * pi_hi**3 * (10**6*box["e"][1])**12))
    threshold = F("0.501520")
    table_hi = (anchor.rational_print_interval(BOOK_MEV["neutral"])[1]
                - anchor.rational_print_interval(FIELD_KEV)[0]/1000)
    if not (lower_power > threshold**12 > table_hi**12 and table_hi > 0):
        raise ArithmeticError("Separation could not be established")
    return dict(energy_strictly_above_MeV=str(threshold), table_max_MeV=str(table_hi),
                gap_strictly_above_eV=str((threshold-table_hi)*10**6))


def book(pi):
    terms = book_terms(pi, *map(D, PAIRS["H019"]))
    envelopes = book_envelopes(pi)
    printed = {k: bounds(v) for k, v in BOOK_MEV.items()}
    ratios = quotient(envelopes["neutral"], envelopes["charged"])
    observed = quotient(printed["neutral"], printed["charged"])
    h, g, e, eps, mu = (anchor.TOKENS[k] for k in ("h", "gamma", "e", "epsilon0", "mu0"))
    c = anchor.decimal_fraction(anchor.C)
    c_bounds = tuple(1/(bounds(eps)[i]*bounds(mu)[i]).sqrt() for i in (1, 0))
    central = energy(pi, terms["charged"], D(h), D(g), c, D(e))
    fixed = check_scale(pi, envelopes["charged"], (c, c), printed["charged"])
    variable = check_scale(pi, envelopes["charged"], c_bounds, printed["charged"])
    diff = neutral_difference(pi, c, c_bounds, terms["plus"])
    desy_gamma = constants.number(json.loads(constants.INPUT.read_text(encoding="utf-8"))["inputs"]["GAM"])
    gamma_range = fixed["required_gamma_SI"]
    return dict(inverse_couplings_from="H004 p302, printed pair also on H019 p2",
                inputs_SI=anchor.TOKENS, table_MeV=BOOK_MEV, table_ranges_MeV=printed,
                terms=terms, D_ranges=envelopes, ratio_range=ratios, table_ratio_range=observed,
                ratio_overlap=overlap(ratios, observed),
                neutral_from_central_charged_MeV=D(BOOK_MEV["charged"])*terms["neutral"]/terms["charged"],
                neutral_from_charged_MeV=tuple(ratios[i]*printed["charged"][i] for i in (0, 1)),
                central_charged_MeV=central,
                central_minus_table_eV=(central-D(BOOK_MEV["charged"]))*D("1e6"),
                printed_gamma_range_SI=bounds(g),
                historical_c=fixed, c_from_printed_eps_mu=variable,
                post_hoc=dict(desy_gamma_SI=desy_gamma,
                              in_charged_required_range=gamma_range[0] <= desy_gamma <= gamma_range[1],
                              neutral_minus_field=diff))


def control(precision):
    # H017 p47, no source sheet or book coefficients substituted into the program.
    tokens = json.loads(constants.INPUT.read_text(encoding="utf-8"))["inputs"]
    charged = desy.evaluate(tokens, desy.STATE, precision)["mass_MeV"]
    lo, hi = bounds("0.51100326")
    return dict(h017_page=47, printed_charged_MeV="0.51100326", printed_neutral_MeV="0.50688314",
                h015_charged_MeV=charged, charged_matches=lo <= charged <= hi,
                h018_pair_matches_ginit=all(constants.number(tokens[k]) == D(t)
                    for k, t in zip(("ALFA_inverse", "BETA_inverse"), PAIRS["H018"])))


def display(obj):
    if isinstance(obj, D):
        return format(obj, ".15E")
    if isinstance(obj, dict):
        return {key: display(value) for key, value in obj.items()}
    if isinstance(obj, (tuple, list)):
        return [display(x) for x in obj]
    return obj


def calculate(precision=60):
    with localcontext() as ctx:
        ctx.prec = precision
        pi = coupling.mathematical_pi()
        return display(dict(
            scope="Conditional H004 printed-profile test only. No fit or historical input recovery.",
            intervals="Nearest last digit. Numerical outer estimates, 16 significant digits. Separate exact certificate in fractions.",
            jobs=dates(), sheets={key: sheet(key, pi) for key in PAIRS},
            desy_control=control(precision), book=book(pi)))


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
        print("OK: 1982 sheets, DESY control and H004 calibration diagnostic")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
