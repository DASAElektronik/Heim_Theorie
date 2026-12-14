"""J0033 (15a): upper order from ground data alone, independently of Tables IV and V."""
import argparse
import json
from math import exp, floor, sqrt
from pathlib import Path

if __package__:
    from . import audit_excitation_reading as exc, heim_extended as eq
else:
    import audit_excitation_reading as exc
    import heim_extended as eq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "05_analysis/order_limit_results.json"
INPUT = ROOT / "04_reconstruction/alpha_audit/order_limit_inputs.json"
UNIT = float(exc.PRINT["alpha_plus"])*float(exc.H013["mu_e31"])*float(exc.H013["MeV_per_1e_minus31_kg"])
PROFILES = {"port": {"scale"}, "omega": {"scale", "omega"}, "reading": exc.ALL | {"scale"}}


def bounds(k, P, mass, coefficients, integral):
    """Shifted u,v,w,d at (9a-d). Solve the cubic for v by bracketing."""
    n1, n2, n3 = coefficients
    clip = floor if integral else float
    u = clip(((P+1)*mass/(2*UNIT*n1))**(1/3))
    top = 4*n1*u**3/n2
    left, right = 0., 1.
    while right*(right+1)*(2*right+1) <= top:
        right *= 2
    for _ in range(72):
        mid = (left+right)/2
        if mid*(mid+1)*(2*mid+1) <= top:
            left = mid
        else:
            right = mid
    v = clip(left)
    w = clip((sqrt(1+24*n2*v**2/n3)-1)/2)
    d = clip(n3*w/2)
    x = u, v, w, d
    z = n1*u**3+1.5*n2*v**2+n3*w/2+exp(-eq.beta(k)*d)
    return x, z


def order(value, W, a, b):
    """Positive root of bN^2+(a+b-D)N-D=0 with D=value/W-1."""
    delta = value/W-1
    if delta >= a >= 0 and b < 0:
        # For N>=0 the excitation is strictly below a. This excludes every solution.
        return None
    if delta <= 0 or a < 0 or b <= 0:
        raise ArithmeticError("Non-monotone or empty upper-order problem")
    slope = a+b-delta
    disc = sqrt(slope*slope+4*b*delta)
    return (disc-slope)/(2*b) if slope < 0 else 2*delta/(disc+slope)


def compare(value, W, a, b, target):
    root = order(value, W, a, b)
    b_target = (value/W-1)/target-a/(target+1)
    if root is None:
        return dict(a=a, b=b, solution=None, difference=None, floor=None, nearest=None,
                    b_from_table=b_target, b_ratio=b/b_target)
    return dict(a=a, b=b, solution=root, difference=root-target,
                floor=floor(root), nearest=floor(root+.5),
                b_from_table=b_target, b_ratio=b/b_target)


def calculate():
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    mass = {**exc.selection.GROUND, **{k: float(m) for k, m in data["additional_MeV"].items()}}
    printed = {(k, q): tuple(map(float, c)) for k, q, *c in data["coeff"]}
    rows = []
    for name, k, P, Q, h, charge, weight, target in data["ground"]:
        W, q = float(weight), abs(charge)
        entry = dict(name=name, k=k, P=P, Q=Q, kappa=h, charge=charge, target=target,
                     W=W, mass=mass[name])
        for table, coeff in [("print", printed[k, q]), ("port_N", eq.coefficients(k, q)[:3])]:
            for label, discrete in [("real", False), ("integer", True)]:
                x, value = bounds(k, P, mass[name], coeff, discrete)
                rec = dict(x=x, value=value)
                for tag, flags in PROFILES.items():
                    a, b = exc.coefficients(k, P, h, charge, flags)
                    rec[tag] = compare(value, W, a, b, target)
                entry[table+"_"+label] = rec
        rows.append(entry)
    summary = {}
    for case in ("print_real", "print_integer", "port_N_real", "port_N_integer"):
        summary[case] = {}
        for tag in PROFILES:
            summary[case][tag] = {
                "floor": sum(r[case][tag]["floor"] == r["target"] for r in rows),
                "nearest": sum(r[case][tag]["nearest"] == r["target"] for r in rows),
                "within_percent": sum(abs(r[case][tag]["difference"]) <= .01*r["target"]
                                      for r in rows if r[case][tag]["solution"] is not None),
                "within_one": sum(abs(r[case][tag]["difference"]) < 1 for r in rows
                                  if r[case][tag]["solution"] is not None)}
    return dict(summary=summary, rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = exc.base.rounded(calculate())
    payload = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored order limits differ")
    print(json.dumps(result["summary"]))
