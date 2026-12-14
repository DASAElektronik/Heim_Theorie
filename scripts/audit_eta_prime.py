"""Fixed-order reconstruction of the neutral eta-prime row in H013/H014."""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from math import ceil, floor, isqrt
from pathlib import Path

if __package__:
    from . import audit_alpha as alpha
else:
    import audit_alpha as alpha

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "04_reconstruction/alpha_audit/eta_prime_inputs.json"
OUTPUT = ROOT / "05_analysis/eta_prime_results.json"
MODES = ("formula", "table_N3", "printed")
TARGET = 144
HALF = D("0.00005")


def inputs():
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    if data["table_I"] != dict(k=1, P=0, Q=0, kappa=0, q=0, eta_ground=[18, 22, 17, 14]):
        raise ValueError("This reduction only applies to the neutral eta sector")
    if data["offsets"] != [3, 3, 2, 1]:
        raise ValueError("Unexpected k=1 offsets")
    return data


def parameters(data, edition, mode):
    """Equations reduced only at k=1, P=Q=kappa=q=0, z=0."""
    if mode not in MODES or edition not in ("H013", "H014"):
        raise ValueError((edition, mode))
    spec = data["editions"][edition]
    pi, e = alpha.mathematical_pi(), D(1).exp()
    eta = alpha.eta_k_q(pi, k=0, q=1)
    root = eta.sqrt()
    theta = 5*eta + 2*root + 1
    ratio = (1-root)/(1+root)
    plus = eta**(D(1)/6) * (1-theta*(2*ratio/eta)**2*(2*eta).sqrt()) / eta**2 - 1
    eta11 = alpha.eta_k_q(pi, k=1, q=1)
    eta12 = alpha.eta_k_q(pi, k=2, q=1)
    s = (1+alpha.eta_k_q(pi, k=2, q=2))*ratio**2
    correction = (1-3*s/(pi*eta**2*eta11*eta12) if edition == "H013"
                  else 1-s/eta11**2)
    small, _ = alpha.solve_branches(9*theta*correction/(2*pi)**5)
    inv = 1/small
    hbar, c, g = (D(spec[k]) for k in ("hbar", "c", "gravity"))
    mu = pi.sqrt().sqrt()*(3*pi*g*hbar)**(D(1)/3)*(c*hbar/(3*g)).sqrt()/c*D("1e31")
    n3 = 2*(-2/(3*pi*e)*(1-root)**2*(12*pi**2*e**2/(theta*(1-eta))-1)).exp()
    y = (22+1/(2*pi))/27
    a3 = 108*y/(1+y)-D(1)/31
    W = 72*(38+(-D(1)/3).exp())*(1+(28+(33+a3/108)/36)/108).exp()
    if mode != "formula":
        n3 = D(data["N3"])
    if mode == "printed":
        W, plus = D(data["W0"]), D(data["alpha_plus"])
        mu, inv = D(spec["mu_e31"]), D(spec["inverse_alpha"])
    b = theta*(1+root)/(32*inv) - pi*(1-root)**2
    unit = mu*D(spec["MeV_per_1e_minus31_kg"])*plus
    return dict(eta=eta, theta=theta, alpha_plus=plus, inverse_alpha=inv,
                mu_e31=mu, N3=n3, a3=a3, W0=W, b=b, unit_MeV=unit,
                bound_9a=D(spec["eta_MeV"])/(2*unit))


def zones(t, rho):
    """Largest integers before each sign change in (16), without enforcing (9)."""
    u = 0
    while (u+1)**3 <= t:
        u += 1
    v = isqrt(int(t-u**3))
    w = floor((t-u**3-v*v)/rho)
    delta = t-u**3-v*v-rho*w
    if not 0 < delta <= 1:
        raise ArithmeticError("No nonnegative last zone")
    d = floor(-3*delta.ln())
    upper = (-D(d)/3).exp()
    if not (-D(d+1)/3).exp() < delta <= upper:
        raise ArithmeticError("Unstable last zone")
    return [u, v, w, d], delta, upper-delta


def state(N, params, edition):
    rho = params["N3"]/2
    t = params["W0"]*(1+params["b"]*N)
    x, delta, residual = zones(t, rho)
    u, v, w, d = x
    n, m, p, sig = u-3, v-3, w-2, d-1
    kb = rho*w-d
    margins = {"9a": params["bound_9a"]-u**3,
               "9b": u**3-v*(v+1)*(2*v+1)//6,
               "9c": v*v-rho*w*(w+1)/2, "9d": kb}
    # Phi vanishes. The two versions of phi differ only in the ground state here.
    phi = D(0)
    if N == 0:
        if edition == "H013":
            phi = 4*D(p)**2/(1+p*p)*d/D(1+sig*sig).sqrt()*D(2).sqrt().sqrt()
        else:
            phi = -4*D(sig)**2*d/(1+sig*sig)/(3+d)
    parts = [(u*(u+1))**2, 2*v*(v+1)*(2*v+1)//3, 2*rho*w*(w+1), 4*d]
    mass = (sum(parts)+phi)*params["unit_MeV"]
    return dict(N=N, x=x, nmps=[n, m, p, sig], T=t, delta=delta, residual_11=residual,
                terms=parts, phi=phi, MeV=mass, K_B=kb, floor_K_B=floor(kb),
                margins=margins, passes_9=all(v >= 0 for v in margins.values()))


def profile(data, edition, mode):
    params = parameters(data, edition, mode)
    table = {row[1]: row for row in data["table_IV_P0"]}
    rows = [state(i, params, edition) for i in range(max(table)+1)]
    checks = []
    for name, N, kb, mass, mark in table.values():
        r = rows[N]
        prior = rows[1:N]
        peak = max(prior, key=lambda a: a["MeV"])
        passed = max((a for a in prior if a["passes_9"]), key=lambda a: a["MeV"])
        diff = r["MeV"]-D(mass)
        checks.append(dict(name=name, N=N, K_B=r["K_B"], printed_K_B=kb,
                           KB_match=kb == r["K_B"], MeV=r["MeV"], printed_MeV=mass,
                           difference_eV=diff*10**6, mass_match=abs(diff) <= HALF,
                           passes_9=r["passes_9"], underlined=mark,
                           drops_previous=r["MeV"] < rows[N-1]["MeV"],
                           peak_N=peak["N"], below_peak=r["MeV"] < peak["MeV"],
                           peak_9_N=passed["N"], below_peak_9=r["MeV"] < passed["MeV"]))
    counts = {key: sum(c[key] == c["underlined"] for c in checks)
              for key in ("drops_previous", "below_peak", "below_peak_9")}
    ground = rows[0]
    return dict(parameters=params, ground=ground, ground_matches_table_I=(
        ground["nmps"] == data["table_I"]["eta_ground"]),
        nearby=rows[TARGET-2:TARGET+1], checks=checks, mark_matches=counts,
        KB_matches=sum(c["KB_match"] for c in checks))


def step_intersection(data, tolerance):
    """Post hoc diagnostic. Exact rational bounds, independent of zone selection."""
    step = F(data["step_keV"])/1000
    radius = F("0.000005")/1000
    bounds = {}
    for _, N, _, mass, _ in data["table_IV_P0"]:
        lo, hi = F(mass)-tolerance, F(mass)+tolerance
        first, last = ceil(lo/(step+radius)), floor(hi/(step-radius))
        if first != last:
            raise ArithmeticError(f"N={N} does not give a unique multiple")
        bounds[N] = first, lo/first, hi/first
    lower = max(bounds, key=lambda n: bounds[n][1])
    upper = min(bounds, key=lambda n: bounds[n][2])
    lo = max(step-radius, bounds[lower][1])
    hi = min(step+radius, bounds[upper][2])
    return dict(tolerance_MeV=str(tolerance), multiples={str(n): r[0] for n, r in bounds.items()},
                lower_N=lower, upper_N=upper, lo_MeV=str(lo), hi_MeV=str(hi),
                overlap=lo <= hi, signed_gap_eV=str((lo-hi)*10**6))


def zone_diagnostic(data, params, multiples):
    """Infer a necessary b interval with u,v,w fixed. Never feed this back into (14)."""
    if params["N3"] != 2:
        raise ValueError("Integer step diagnostic requires N3=2")
    intervals = []
    for _, N, kb, _, _ in data["table_IV_P0"]:
        r = state(N, params, "H014")  # phi vanishes for all excited states here
        u, v, w, d = r["x"]
        needed = w-kb
        base = u**3+v*v+w
        lo, hi = (((base+(-D(j)/3).exp())/params["W0"]-1)/N for j in (needed+1, needed))
        intervals.append(dict(N=N, d=d, required_d=needed, lower_open=lo, upper_closed=hi,
                              step_difference=multiples[str(N)]-sum(r["terms"])/4))
    lower = max(intervals, key=lambda x: x["lower_open"])
    upper = min(intervals, key=lambda x: x["upper_closed"])
    return dict(rows=intervals, lower_N=lower["N"], upper_N=upper["N"],
                lower_open=lower["lower_open"], upper_closed=upper["upper_closed"])


def rounding_check(data, printed):
    """Only alpha_plus varies within its last place, with the printed zones fixed."""
    row = printed["nearby"][-1]
    center = D(data["alpha_plus"])
    target = D(next(r[3] for r in data["table_IV_P0"] if r[1] == TARGET))
    lo, hi = ((target+s*HALF)*center/row["MeV"] for s in (-1, 1))
    radius = D("0.000000005")
    return dict(required_alpha_plus=[lo, hi], overlap=lo <= center+radius and hi >= center-radius)


def display(obj):
    if isinstance(obj, D):
        return format(obj, ".16f")
    if isinstance(obj, dict):
        return {key: display(v) for key, v in obj.items()}
    if isinstance(obj, list):
        return [display(v) for v in obj]
    return obj


def calculate(precision=60):
    data = inputs()
    with localcontext() as ctx:
        ctx.prec = precision
        results = {}
        half = step_intersection(data, F(HALF))
        for edition in data["editions"]:
            profiles = {mode: profile(data, edition, mode) for mode in MODES}
            results[edition] = dict(profiles=profiles,
                                    sensitivity=rounding_check(data, profiles["printed"]))
        return display(dict(target_N=TARGET, editions=results,
                            zone_diagnostic=zone_diagnostic(
                                data, results["H014"]["profiles"]["table_N3"]["parameters"],
                                half["multiples"]),
                            step_half=half,
                            step_whole=step_intersection(data, 2*F(HALF))))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = cli.parse_args()
    result = calculate()
    if result != calculate(90):
        raise SystemExit("Results differ at 60 and 90 digits")
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.write:
        OUTPUT.write_text(text, encoding="utf-8", newline="\n")
    elif OUTPUT.read_text(encoding="utf-8") != text:
        raise SystemExit("Stored results differ")
    print("OK: eta prime, two editions, three paths each, 60 and 90 digits")
