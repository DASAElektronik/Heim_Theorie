"""Etappe 58. Eliminate r or A_v separately in the H004 field equations."""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from pathlib import Path

if __package__:
    from . import audit_book_mass_scale as book
else:
    import audit_book_mass_scale as book

prev = book.prev
OUTPUT = Path(__file__).resolve().parents[1] / "05_analysis/field_coefficient_results.json"
DIRECT = ("0.007297354572", "0.99998637")  # H004 p302, alongside the inverses
ENDS = (0, 1)


def box(token, unit=1, width=1):
    """Exact print bounds. Width is the number of half-steps."""
    lo, hi = book.anchor.rational_print_interval(token)
    mid = F(token)
    return tuple(unit*(mid+width*(x-mid)) for x in (lo, hi))


def dec(pair):
    return tuple(map(book.anchor.decimal_fraction, pair))


def anchors(data, width):
    eta = next(row[-1] for row in data["rows"] if row[0] == "eta")
    S = box(eta, F(10**6, 236372), width)
    V = box(data["assigned_field_keV"]["e0"], 1000, width)
    T = box(data["other_field_eV"]["beta"], 1, width)
    if V[0] <= T[1]:
        raise ArithmeticError("The square bound requires V > T")
    return S, V, T


def rational_factors():
    """L and J in V - T = S L (1-r), T = S J (1-r)^2. No (97) mass factors."""
    a, b = prev.atan_bounds(5), prev.atan_bounds(239)
    pi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    xi = tuple((1+x)/2 for x in book.root(F(5), 2))
    eta = tuple(book.root(x**4/(x**4+4), 4)[i] for i, x in enumerate(pi))
    d = tuple(book.root(x**4/(x**4+5), 4)[i] for i, x in enumerate(pi))
    ia, ib = map(box, book.INVERSES)
    alpha = 1/ia[1], 1/ia[0]
    # All factors are positive. Allow repeated appearances to vary separately.
    bracket = tuple((pi[i]/3)**2+(eta[i]/d[1-i])**2*alpha[i]/(3*xi[1-i]) for i in ENDS)
    L = tuple(4*(3-alpha[1-i])*book.root(d[i], 2)[i]*bracket[i]*ib[i]/pi[1-i] for i in ENDS)
    J = tuple(2*alpha[i]/xi[1-i]**2 for i in ENDS)
    return L, J


def free_ratio(S, V, T, L, J):
    """The image of the table box under T -> J(V-T)^2/(S L^2) must contain T."""
    required = tuple(J[i]*(V[i]-T[1-i])**2/(S[1-i]*L[1-i]**2) for i in ENDS)
    gap = required[0]-T[1]
    return dict(S_eV=dec(S), V_eV=dec(V), T_eV=dec(T), L=dec(L), J=dec(J),
                required_T_eV=dec(required), gap_eV=book.anchor.decimal_fraction(gap),
                disjoint=not prev.overlap(required, T),
                gap_above_00013_eV=gap > F("0.00013"))


def needed_inverse(S, V):
    """Fixed (97). Divide C by the printed 1/beta to enclose C per unit inverse."""
    f = book.field_coefficients()
    ib = box(book.INVERSES[1])
    per_unit = prev.quotient(f["C"], ib)
    needed = tuple((V[i]/S[1-i]-2*f["Bv"][1-i])/per_unit[1-i] for i in ENDS)
    return dict(needed=dec(needed), printed=dec(ib), overlap=prev.overlap(needed, ib))


def coupling_cases(pi, S, V):
    """Printed H004 values and the actual branches of its (105), kept separate."""
    eta = book.coupling.eta_k_q(pi, k=1, q=1)
    pairs = dict(printed_inverses=tuple(map(prev.bounds, book.INVERSES)),
                 printed_direct=tuple((1/hi, 1/lo) for lo, hi in map(prev.bounds, DIRECT)),
                 equation_105=tuple((x, x) for x in prev.sheet("H019", pi)["calculated_inverses"]))
    rows = {}
    for key, (ia, ib) in pairs.items():
        low = prev.book_terms(pi, ia[1], ib[0])
        high = prev.book_terms(pi, ia[0], ib[1])
        predicted = tuple(S[i]*(4*t["Av"]*(3-1/ia[i])*eta.sqrt()+2*t["Bv"])
                          for i, t in enumerate((low, high)))
        rows[key] = dict(inverse_alpha=ia, inverse_beta=ib, V_eV=predicted,
                         overlap=prev.overlap(predicted, V), minimum_shortfall_eV=V[0]-predicted[1])
    return rows


def mass_relations(data, pi, mass_width=1):
    """Fix V to its printed center. Eliminate A_v algebraically in each mass."""
    args = pi, *map(D, book.INVERSES)
    values = prev.book_terms(*args)
    Bv, r = values["Bv"], values["r"]
    d = book.coupling.eta_k_q(pi, k=1, q=1)
    L0 = 4*(3-1/args[1])*d.sqrt()
    V = D(data["assigned_field_keV"]["e0"])*1000
    rows = []
    for row in data["rows"]:
        name, code, _, _, energy = row
        _, P, Q, _ = map(int, code)
        w = book.evaluate(row, *args)
        t = w["signed"]*w["Fq"]/L0
        slope = w["polynomial"]+Bv*(P+Q-2*t)+4*w["q"]*r
        if slope <= 0:
            raise ArithmeticError("Expected positive slope for "+name)
        bounds = tuple((e-t*V)/slope for e in dec(box(energy, 10**6, mass_width)))
        rows.append(dict(id=name, t=t or D(0), slope=slope, S_eV=bounds))
    left = max(rows, key=lambda x: x["S_eV"][0])
    right = min(rows, key=lambda x: x["S_eV"][1])
    lo, hi = left["S_eV"][0], right["S_eV"][1]
    scale = (lo, hi) if lo <= hi else None
    report = dict(V_input_eV=V, rows=rows, common_S_eV=scale, lower_by=left["id"],
                  upper_by=right["id"], max_lower_eV=lo, min_upper_eV=hi)
    if scale is not None:
        report["field_controls"] = controls(data, V, scale, Bv, pi)
        # A fixed S that works for BOTH endpoints works for all printed V in between.
        V_box = dec(box(data["assigned_field_keV"]["e0"], 1000))
        robust_lo, robust_hi = scale
        for row, eq in zip(data["rows"], rows, strict=True):
            low, high = dec(box(row[-1], 10**6, mass_width))
            terms = sorted(eq["t"]*v for v in V_box)
            robust_lo = max(robust_lo, (low-terms[0])/eq["slope"])
            robust_hi = min(robust_hi, (high-terms[1])/eq["slope"])
            change = max(abs(eq["t"]*(v-s*values["spin"])) for v in V_box for s in scale)
            eq["max_shift_in_half_units"] = 2*change/(high-low) or D(0)
        report["common_S_for_all_printed_V_eV"] = (robust_lo, robust_hi) if robust_lo <= robust_hi else None
        # Reinsert the same eliminated contribution at each endpoint in all rows.
        for s in scale:
            av = (V/s-2*Bv)/L0
            for row, eq in zip(data["rows"], rows, strict=True):
                w = book.evaluate(row, *args)
                forward = s*(w["polynomial"]+av*w["signed"]*w["Fq"]+w["tail"])
                lo, hi = dec(box(row[-1], 10**6, mass_width))
                tol = D("1e-44")
                if not (lo-tol <= forward <= hi+tol and abs(forward-eq["slope"]*s-eq["t"]*V) < tol):
                    raise ArithmeticError("Failed endpoint verification: "+row[0])
        report["endpoint_checks"] = 2*len(rows)
    return report


def controls(data, V, scale, Bv, pi):
    """Additional comparisons only, never used to clip the 25-row interval."""
    xi = (1+D(5).sqrt())/2
    eta = book.coupling.eta_k_q(pi, k=0, q=1)
    multipliers = dict(mu=1+2*xi/(3*eta**2), pi0=2/(1+4*xi), pi0_118b=1/(1+4*xi))
    results = {}
    for name in ("R", "P", "beta", *multipliers):
        if name in multipliers:
            token = data["assigned_field_keV"][name.split("_")[0]]
            printed = dec(box(token, 1000))
            t = multipliers[name]
            prediction = tuple(sorted(t*V+2*Bv*s*(1-t) for s in scale))
        else:
            printed = dec(box(data["other_field_eV"][name]))
            prediction = tuple(s*Bv*(2 if name == "beta" else 1) for s in scale)
        results[name] = dict(predicted_eV=prediction, printed_eV=printed,
                             overlap=prev.overlap(prediction, printed),
                             contained=printed[0] <= prediction[0] <= prediction[1] <= printed[1])
    return results


def calculate(precision=60):
    with localcontext() as ctx:
        ctx.prec = precision
        pi = book.coupling.mathematical_pi()
        data = book.load_table()
        L, J = rational_factors()
        cases = {}
        for label, width in (("half_unit", 1), ("full_unit", 2)):
            S, V, T = anchors(data, width)
            cases[label] = dict(free_r=free_ratio(S, V, T, L, J), with_97=needed_inverse(S, V),
                                couplings=coupling_cases(pi, dec(S), dec(V)))
        return prev.display(dict(scope="H004 internal constraints, not new constants or an empirical test.",
                                 source=book.INPUT.relative_to(book.ROOT).as_posix(), direct_302=DIRECT,
                                 widths="Table units only. Couplings at half-unit or (105) roots.",
                                 cases=cases, eliminated_Av=mass_relations(data, pi)))


def main():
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
        print("OK: H004 free-r constraint, three coupling cases and A_v elimination")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
