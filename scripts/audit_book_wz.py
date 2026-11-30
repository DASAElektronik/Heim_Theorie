"""Recalculate the four fixed H004 W/Z resonance candidates and their ground states."""

from decimal import Decimal as D, localcontext
import json
from math import comb

from audit_alpha import mathematical_pi, solve_branches, stringify
from audit_book_pseudosinglet import eta, first_three, offsets, structure_diagnostics
from audit_constants_anchor import C, TOKENS, mass_scale, rational_print_interval
from audit_historical_constants import INPUT as H015_INPUT, initialize as initialize_h015


# H004 p. 372 and 376. The parenthesized entries on p. 376 supply N.
# All four candidates are interpreted in the scalar k=1 ground-state families.
CASES = (
    ('W alpha', 'K+', 1, 1, 1, 6815, '80810.27', '493.6675', (17, 26, 30, 18)),
    ('W beta', 'pi charged', 2, 0, 1, 6823, '80815.37', '139.5670', (12, 9, 2, 3)),
    ('Z alpha', 'K0', 1, 1, 0, 8091, '92901.85', '497.6736', (18, 5, 5, 2)),
    ('Z beta', 'pi0', 2, 0, 0, 11366, '92901.28', '134.9627', (12, 3, 6, 4)),
)
H013_STEP_KEV = D('9.28718')
BOOK_HALF_LAST_MEV = D('0.005')


def zone_shape(integers, coefficients):
    """4 sum(alpha_j G_j) from (98e) and the checked (112) identity."""
    structure = structure_diagnostics(integers, coefficients[2])
    weighted = sum(coef * g for coef, g in zip(coefficients, structure['G_unweighted'][:3], strict=True))
    return 4 * (weighted + integers[3]), structure


def evaluate(pi, e, xi, alpha, beta, p, kappa, q, order, scale, ratio):
    """H004 (98c–e), (108–111) reduced at k=1 and Q(0)=0, with Y_i=1."""
    neutral_eta = eta(1, 0, pi)
    eta11 = eta(1, 1, pi)
    eta_q1 = eta(q, 1, pi)
    root = eta_q1.sqrt()
    theta = 5 * neutral_eta + 2 * neutral_eta.sqrt() + 1
    eta_ratio = (1 - neutral_eta.sqrt()) / (1 + neutral_eta.sqrt())
    pairs = comb(p, 2)

    # p. 278, (98c). Offsets Q_j are unrelated to the spin label Q(0)=0.
    h_term = alpha * (1 + root) * xi**3 / (3 * eta_q1**3)
    g_term = 2 * xi * eta11 / e * ((1 - root) / (1 + root))**2
    zone_coefficients = ((1 + root) / 2, 1 / eta_q1, 1 - q * (h_term + g_term))
    offset = offsets(1)
    baseline = sum(coef * x**power for coef, x, power in zip(zone_coefficients, offset[:3], (3, 2, 1), strict=True))
    baseline += (-D(1) / 3).exp()

    # p. 334–335, (109a,b). Only the active k=1 terms are used.
    a11 = (pi * e * xi**2)**2 * (1 - 4 * pi * alpha**2) / (2 * neutral_eta**2)
    a12 = 2 * pi * e * xi**2 * (theta / 8 - pi * e * neutral_eta * alpha**2 / 3) / 3
    a13 = 3 * (4 + neutral_eta * alpha) * (1 - neutral_eta**2 * eta_ratio**2 / 5)
    a14 = (1 + 3 * neutral_eta / (4 * xi) * (2 * neutral_eta * alpha - e**2 * xi * eta_ratio**2)) / alpha
    a15 = e**2 * (1 - 2 * e * alpha**2 / neutral_eta) / 3
    structure_power = 1 + a11 - p * (a12 + kappa * q * a13 / eta_q1) - pairs * (a14 - q * a15 / eta_q1)

    # p. 338–340, (110a–c). The multiplier of S1+S2 is Euler's e on p. 338.
    a41 = beta * (xi * (2 + (xi * alpha)**2) - 2 * beta) / (2 * beta - alpha)
    a42 = pi * xi**2 * neutral_eta * (beta - 3 * alpha) / 2
    a43 = xi / 2
    a44 = 2 * (neutral_eta / xi)**2
    a52 = 6 * alpha / neutral_eta**2
    a53 = (xi / neutral_eta)**3
    a54 = alpha * (beta - alpha) * D('1.5').sqrt()
    a56 = (xi / neutral_eta)**4
    a61 = pi * xi * (2 * beta - alpha) / (12 * beta)
    a63 = neutral_eta.sqrt() / 9
    a64 = pi / (3 * neutral_eta)
    a65 = pi / (3 * xi)
    a_neutral = p * a42 * (1 - kappa * a43 * (1 - a44 * alpha))
    a_charge = 1 - q * a52 * (1 - 2 * kappa * a53)
    resonance_base = a41 * (1 + a_neutral * a_charge)
    resonance_step = a54 * (1 + p * a56 * (1 - kappa * a61) * (1 + q * a63 * (1 + kappa * a64)))
    resonance_step *= (1 - a65 * q * pairs) / ((1 + p + kappa * neutral_eta**(2 - q)) * (1 + e * pairs * (1 - q)))
    excitation = resonance_base * order / (order + 2) + resonance_step * D(order * (order - 2)).sqrt()

    # The fixed cases use ordinary truncation on p. 340–341. Track the cap and the rest.
    total = baseline * structure_power * (1 + excitation)
    integers, rest, trace = first_three(zone_coefficients, total)
    if rest < 0 or rest > 1:
        raise ArithmeticError('Rest outside the H004 k=1 cases')
    cap = zone_coefficients[2] * integers[2]
    raw = -3 * rest.ln() if rest else None
    capped = raw is None or raw > cap
    integers.append(int(cap if capped else raw))
    occupations = [x - qj for x, qj in zip(integers, offset, strict=True)]

    # (111) and the equivalent 4 sum(alpha_j G_j) form of (112).
    a_nu = (1 - ratio) * ((pi / 3)**2 + (neutral_eta / eta11)**2 * alpha / (3 * xi)) / (beta * pi)
    b_nu = alpha * (1 - ratio)**2 / xi**2
    f1 = p**2 * (-1)**p
    f2 = 1 + 4 * xi * pairs * (xi / 6)**q
    f_q = 2 * (3 - alpha) * eta11.sqrt()
    f_kappa = 1 + 2 * kappa * xi / (3 * neutral_eta**2) * (1 + pi * xi**2 * p * (pi - D(5) * q / 4))
    phi = a_nu * f1 * f_q * f_kappa / f2 + b_nu * p + 4 * q * ratio
    shape, structure = zone_shape(integers, zone_coefficients)
    return dict(N=order, integers=integers, occupations=occupations, zone_coefficients=zone_coefficients,
                structure_power=structure_power,
                resonance_base=resonance_base, resonance_step=resonance_step, excitation=excitation,
                total=total, rest=rest, raw_fourth=raw, cap=cap, capped=capped,
                floor_margins=[step['next_integer_margin'] for step in trace],
                beta_107a=structure['beta_107a_unweighted'], sigma_107b=structure['beta4_107b_sigma'],
                phi=phi, shape=shape, mass_MeV=scale * (shape + phi))


def calculate(precision):
    with localcontext() as context:
        context.prec = precision
        pi, e, xi = mathematical_pi(), D(1).exp(), (1 + D(5).sqrt()) / 2
        neutral_eta, eta11, eta12 = (eta(1, k, pi) for k in (0, 1, 2))
        theta = 5 * neutral_eta + 2 * neutral_eta.sqrt() + 1
        factors = [value.sqrt() * (1 - value.sqrt()) / (1 + value.sqrt()) for value in (eta11, eta12)]
        small, large = solve_branches(9 * theta * (1 - factors[0] * factors[1]) / (2 * pi)**5)
        speed = D(int(C))
        scale_kg = mass_scale(D(TOKENS['gamma']), D(TOKENS['h']) / (2 * pi), speed, D(1), pi)
        interaction = (1 - D(2) / 3 * xi * neutral_eta**2 * (1 - neutral_eta.sqrt())) / neutral_eta**(D(1) / 3)
        alpha_plus = interaction / neutral_eta**2 - 1
        alpha_minus = interaction / neutral_eta - 1
        conversion = alpha_plus * speed**2 / 10**6
        scale = scale_kg * conversion / D(TOKENS['e'])
        # Positive arguments with known monotonic directions in (97).
        bounds = {key: rational_print_interval(TOKENS[key]) for key in ('h', 'gamma', 'e')}
        h_bounds, gamma_bounds, charge_bounds = (
            tuple(D(x.numerator) / D(x.denominator) for x in bounds[key])
            for key in ('h', 'gamma', 'e')
        )
        lo = mass_scale(gamma_bounds[1], h_bounds[0] / (2 * pi), speed, D(1), pi) * conversion / charge_bounds[1]
        hi = mass_scale(gamma_bounds[0], h_bounds[1] / (2 * pi), speed, D(1), pi) * conversion / charge_bounds[0]
        archive_scale = H013_STEP_KEV / 4000
        h015 = initialize_h015(json.loads(H015_INPUT.read_text(encoding='utf-8'))['inputs'], precision)
        h015_step = 4000 * h015['AMU'] * h015['ALFP'] * h015['FAKMEV']
        profiles = (('printed_pair', D('0.007297354572'), D('0.99998637')), ('equation_105', small, large))
        results = {}
        for name, alpha, beta in profiles:
            rows = []
            for case, parent, p, kappa, q, order, printed, ground_print, expected_n in CASES:
                fixed = (pi, e, xi, alpha, beta, p, kappa, q)
                resonance = evaluate(*fixed, order, scale, alpha_minus / alpha_plus)
                ground = evaluate(*fixed, 0, scale, alpha_minus / alpha_plus)
                printed_ground = [x + shift for x, shift in zip(expected_n, offsets(1), strict=True)]
                printed_ground_shape, _ = zone_shape(printed_ground, ground['zone_coefficients'])
                resonance_factor = resonance['shape'] + resonance['phi']
                archive_mass = archive_scale * resonance_factor
                archive_ground = archive_scale * (printed_ground_shape + ground['phi'])
                needed_step = [(D(printed) + delta) * 4000 / resonance_factor
                               for delta in (-BOOK_HALF_LAST_MEV, BOOK_HALF_LAST_MEV)]
                rows.append(dict(case=case, parent=parent, P=p, kappa=kappa, q=q,
                                 printed_mass_MeV=printed, resonance=resonance,
                                 resonance_difference_MeV=resonance['mass_MeV'] - D(printed),
                                 archive_scale_mass_MeV=archive_mass,
                                 archive_scale_difference_MeV=archive_mass - D(printed),
                                 step_needed_with_fixed_occupations_keV=needed_step,
                                 printed_ground_mass_MeV=ground_print, ground=ground,
                                 ground_difference_MeV=ground['mass_MeV'] - D(ground_print),
                                 archive_scale_with_printed_ground_occupations_MeV=archive_ground,
                                 archive_scale_with_printed_ground_occupations_difference_MeV=archive_ground - D(ground_print),
                                 printed_ground_occupations=list(expected_n),
                                 ground_occupations_match=ground['occupations'] == list(expected_n)))
            common_lo = max(row['step_needed_with_fixed_occupations_keV'][0] for row in rows)
            common_hi = min(row['step_needed_with_fixed_occupations_keV'][1] for row in rows)
            results[name] = dict(alpha=alpha, beta=beta, rows=rows,
                                 common_step_interval_nonempty=common_lo <= common_hi)
        return stringify(dict(mu_kg=scale_kg, mu_alpha_plus_MeV=scale, alpha_plus=alpha_plus,
                              alpha_minus=alpha_minus, book_step_keV=4000 * scale,
                              book_step_print_bounds_keV=[4000 * lo, 4000 * hi],
                              archive_step_keV=H013_STEP_KEV, h015_step_keV=h015_step,
                              profiles=results))


if __name__ == '__main__':
    print(json.dumps(calculate(80), indent=2, ensure_ascii=False))
