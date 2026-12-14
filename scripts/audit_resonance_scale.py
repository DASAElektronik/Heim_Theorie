"""Reconstruct the table scale with fixed occupations and an independent zone selection."""
import argparse
from decimal import Decimal as D, localcontext
import json
from math import ceil, floor
from statistics import median

if __package__:
    from . import audit_eta_prime as ep, audit_slope_intervals as inv
else:
    import audit_eta_prime as ep
    import audit_slope_intervals as inv

ANALYSIS = ep.ROOT / "05_analysis"
OUT = ANALYSIS / "resonance_scale.json"
HALF = D("0.00005")  # MeV, half the last place in the resonance masses
LAST = D("5e-9")
MINUS = D(inv.DATA["alpha_minus"])
N123 = {(k, q): tuple(map(D, vals)) for k, q, *vals in inv.DATA["coeff"]}
N56 = {(k, q): tuple(map(D, vals)) for k, q, *vals in inv.DATA["mass_coeff"]}
FAMILIES = {"KAPPA_0": (1, 0, 4), "pi_0": (2, 0, 9), "pi_+-": (2, 1, 9)}
BASE = "H013_DD"
TRANSFER = "delta_11"


def read(name):
    return json.loads((ANALYSIS / name).read_text("utf-8"), parse_float=D)


def profiles(data):
    """Pairs (MeV per energy unit, MeV per absolute charge). D=print, F=formula."""
    pairs, bounds = {}, {}
    for edition, spec in data["editions"].items():
        U = D(spec["MeV_per_1e_minus31_kg"])
        p = ep.parameters(data, edition, "printed")
        f = ep.parameters(data, edition, "formula")
        for m, mu in zip("DF", (p["mu_e31"], f["mu_e31"])):
            for a, plus in zip("DF", (p["alpha_plus"], f["alpha_plus"])):
                minus = MINUS if a == "D" else f["eta"]*(1+plus)-1
                pairs[edition+"_"+m+a] = mu*U*plus, 4*mu*U*minus
        bounds[edition] = [4000*(p["mu_e31"]+h)*(U+h)*(p["alpha_plus"]+h)
                           for h in (-LAST, LAST)]
        ground = ep.state(0, p, edition)
        if ground["x"] != [21, 25, 19, 15]:
            raise ArithmeticError("Unexpected eta ground state")
        unit = D(spec["eta_MeV"])/(sum(ground["terms"])+ground["phi"])
        pairs[edition+"_ground"] = unit, 4*unit*MINUS/p["alpha_plus"]
    return pairs, bounds


def shift(k, P, Q, q):
    n5, n6 = N56[k, q]
    return (-1)**(P+Q)*P*(P+Q)*n5+Q*(P+1)*n6


def state(k, P, Q, q, x):
    u, v, w, d = x
    n1, n2, n3 = N123[k, q]
    poly = v*(v+1)*(2*v+1)
    # Exact 2/3 for neutral mesons. The polynomial is divisible by three.
    second = 2*poly//3 if (k, q) == (1, 0) else n2*poly
    E = n1*(u*(u+1))**2+second+n3*w*(w+1)+4*d+shift(k, P, Q, q)
    return dict(x=x, energy=E, kb=n3*w/2-d)


def mass(s, q, pair):
    unit, charge = pair
    return s["energy"]*unit+q*charge


def ratios(rows, omit=None):
    points = [(r["base_MeV"], r["target_MeV"]) for r in rows if r["N"] != omit]
    return (median(y/x for x, y in points), max((y-HALF)/x for x, y in points),
            min((y+HALF)/x for x, y in points))


def leave_one_out(rows):
    results = []
    for r in rows:
        scale, lo, hi = ratios(rows, r["N"])
        x, y = r["base_MeV"], r["target_MeV"]
        case = dict(N=r["N"], scale=scale, error_eV=(x*scale-y)*10**6,
                    interval=[lo, hi] if lo <= hi else None)
        if lo <= hi:
            # Enumerate every four-place value whose rounding bin touches the interval.
            first, last = ceil((x*lo-HALF)*10000), floor((x*hi+HALF)*10000)
            possible = [f"{D(i)/10000:.4f}" for i in range(first, last+1)]
            old = f"{y:.4f}"
            single = [s for s in possible if len(old) == len(s)
                      and sum(a != b for a, b in zip(old, s)) == 1]
            case.update(range_MeV=[x*lo, x*hi], possible=possible, one_digit=single)
        results.append(case)
    return results


def calibration(data, base):
    raw = read("eta_product_results.json")["manuscripts"]["delta"]["rows"]
    delta = []
    for r in raw:
        s = state(2, 3, 3, 2, r["x"])
        delta.append(dict(N=r["N"], target_MeV=r["target_MeV"], target_kb=r["target_kb"],
                          base_MeV=mass(s, 2, base), **s))
    multiples = read("eta_prime_results.json")["step_half"]["multiples"]
    eta = []
    for _, N, _, y, _ in data["table_IV_P0"]:
        energy = 4*multiples[str(N)]
        eta.append(dict(N=N, energy=energy, target_MeV=D(y), base_MeV=energy*base[0]))
    if (len(delta), len(eta)) != (12, 10) or not any(r["N"] == 302 for r in delta):
        raise ValueError("Unexpected table selection")
    return delta, eta


def forward(N, W, a, b, q):
    """Select k=1 zones before looking at either target. Same sign convention as (16)."""
    n1, n2, n3 = N123[1, q]
    weight = D(1) if q == 0 else 3*n2/2
    t = W*(1+a*N/(N+1)+b*N)
    u = 0
    while n1*(u+1)**3 <= t:
        u += 1
    rest = t-n1*u**3
    v = floor((rest/weight).sqrt())
    rest -= weight*v*v
    w = floor(2*rest/n3)
    residual = rest-w*n3/2
    if not 0 < residual <= 1:
        return None
    d = floor(-3*residual.ln())
    return [u, v, w, d]


def mesons(pair):
    slopes = read("slope_intervals.json")
    ground = {r["name"]: r for r in inv.order.calculate()["rows"]}
    out = {}
    for family, (P, q, count) in FAMILIES.items():
        g = ground[family]
        if (g["k"], g["P"], g["Q"], abs(g["charge"])) != (1, P, 0, q):
            raise ValueError(family)
        reading = g["print_real"]["reading"]
        W, a, b = map(lambda t: D(str(t)), (g["W"], reading["a"], reading["b"]))
        (lo, hi, _), = slopes["summary"][family]["intersection"]
        midpoint = (lo+hi)/2
        rows = []
        for r in slopes["groups"][family]:
            N = r["order"]
            x = forward(N, W, a, b, q)
            direct = state(1, P, 0, q, x) if x is not None else None
            chosen, = [t["x"] for t in r["ranges"] if inv.contains(t["interval"], midpoint)]
            fixed = state(1, P, 0, q, chosen)
            item = dict(N=N, name=r["name"], target_MeV=r["target_MeV"],
                        target_kb=r["target_kb"], fixed=fixed, forward=direct)
            if q == 0:
                offset = shift(1, P, 0, q)
                multiple = (fixed["energy"]-offset)/4
                if multiple != int(multiple):
                    raise ArithmeticError("Nonintegral neutral step")
                item["multiple"] = int(multiple)
                item["nearest"] = round((r["target_MeV"]/pair[0]-offset)/4)
            rows.append(item)
        if len(rows) != count:
            raise ValueError(family)
        out[family] = dict(q=q, W=W, a=a, b=b, inverse_b=midpoint, rows=rows)
    return out


def score(rows, pair, q, mode=None):
    """Signed errors in eV. For mesons, count only joint hits including the bandwidth."""
    errors, hits = [], [0, 0]
    for r in rows:
        s = r[mode] if mode else r
        if s is None:
            errors.append(None)
            continue
        error = (mass(s, q, pair)-r["target_MeV"])*10**6
        errors.append(error.quantize(D("1e-9")) or D(0))
        if "target_kb" in r and abs(s["kb"]-r["target_kb"]) > D(".5"):
            continue
        for i, limit in enumerate((50, 100)):
            hits[i] += abs(error) <= limit
    return dict(hits=hits, errors_eV=errors)


def sensitivity(data, step_range, transfer):
    """Post hoc bounds. Do not select a new conversion or update the scores."""
    allowed = {}
    for edition, spec in data["editions"].items():
        U = D(spec["MeV_per_1e_minus31_kg"])
        factor = 4000*D(spec["mu_e31"])*D(data["alpha_plus"])
        lo, hi = (s/factor for s in step_range)
        allowed[edition] = dict(required_U=[lo, hi], printed_U=[U-LAST, U+LAST],
                                overlaps=max(lo, U-LAST) <= min(hi, U+LAST))
    first = {key: 0 for key in ("same", "u", "v", "w", "d", "failed")}
    edges = {}
    for family, group in transfer.items():
        edges[family] = []
        for r in group["rows"]:
            fwd = r["forward"]
            if fwd is None:
                first["failed"] += 1
            else:
                pairs = zip("uvwd", r["fixed"]["x"], fwd["x"], strict=True)
                first[next((k for k, x, y in pairs if x != y), "same")] += 1
            errors = []
            for s in step_range:
                pair = s/4000, s/1000*MINUS/D(data["alpha_plus"])
                err = mass(r["fixed"], group["q"], pair)-r["target_MeV"]
                errors.append(err*10**6)
            if max(map(abs, errors)) > 50:
                edges[family].append(dict(N=r["N"], range_eV=errors))
    return dict(conversion=allowed, first_difference=first, outside_at_either_edge=edges)


def calculate(precision=55):
    with localcontext() as ctx:
        ctx.prec = precision
        data = ep.inputs()
        pairs, bounds = profiles(data)
        base = pairs[BASE]
        delta, eta = calibration(data, base)
        scale, lo, hi = ratios(delta, 302)
        pairs[TRANSFER] = tuple(x*scale for x in base)
        step = 4000*base[0]
        transfer = mesons(pairs[TRANSFER])
        scores = {}
        for name, pair in pairs.items():
            runs = {family: {mode: score(series["rows"], pair, series["q"], mode)
                             for mode in ("fixed", "forward")}
                    for family, series in transfer.items()}
            scores[name] = dict(step_keV=4000*pair[0], charge_MeV=pair[1],
                                delta=score(delta, pair, 2), eta=score(eta, pair, 0), **runs)
        eta_scale, lower, upper = ratios(eta)
        reverse = score(delta, tuple(x*eta_scale for x in base), 2)
        step_range = [step*lo, step*hi]
        return dict(delta=delta, eta=eta, leave_one_out=leave_one_out(delta),
                    delta_step_keV=step_range, print_bounds_keV=bounds,
                    sensitivity=sensitivity(data, step_range, transfer),
                    eta_limits_keV=[step*lower, step*upper], eta_median_keV=step*eta_scale,
                    delta_from_eta=reverse, mesons=transfer, profiles=scores)


def rounded(x):
    # Round only the display, never the counts or interval tests.
    if isinstance(x, D):
        return format(x, ".17g")
    raise TypeError(type(x))


def render(precision=55):
    return json.dumps(calculate(precision), ensure_ascii=False, allow_nan=False,
                      default=rounded, indent=2)+"\n"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    payload = render()
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text("utf-8") != payload:
        raise SystemExit("Stored scale comparison differs")
    print("OK", OUT.name)
