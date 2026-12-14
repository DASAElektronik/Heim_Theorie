"""Etappe 63. Printed star runs, historical controls and an isolated eta grid change."""
import argparse
from fractions import Fraction as F
from itertools import groupby
import json

if __package__:
    from . import audit_eta_107a as boundary
else:
    import audit_eta_107a as boundary

structure, eta = boundary.structure, boundary.eta
I, limits = structure.I, structure.limits
INPUT = eta.spacing.INPUT.with_name("meson_stars_inputs.json")
OUTPUT = eta.OUTPUT.with_name("meson_stars_results.json")
PROFILES = ("printed_inverses", "printed_direct", "equation_105")


def tables():
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    neutral = json.loads(eta.spacing.INPUT.read_text(encoding="utf-8"))
    rows = {key: (data["added_rows"] if key in data["added_rows"] else neutral)[key]
            for key in data["families"]}
    return rows, data["PDG_1982"]["controls"]


def runs(rows):
    """Preserve positions, duplicate orders, named subgroups and line wraps in reading order."""
    for marked, group in groupby(enumerate(rows, 1), key=lambda item: item[1][2] == "*"):
        if marked:
            yield list(group)


def decimal(value, places):
    """Exact decimal for terminating inputs. Refuse to round a print midpoint."""
    scaled = value*10**places
    if scaled.denominator != 1:
        raise ValueError("Inexact decimal")
    n = scaled.numerator
    return ("-" if n < 0 else "")+f"{abs(n)//10**places}.{abs(n)%10**places:0{places}d}"


def midpoint(left, right):
    center = (F(left)+F(right))/2
    bounds = [(a+b)/2 for a, b in zip(eta.field.box(left), eta.field.box(right), strict=True)]
    places = max(len(x.split(".")[1]) for x in (left, right))
    return dict(mean_MeV=decimal(center, places+1),
                mean_interval_MeV=[decimal(x, places+2) for x in bounds])


def control(reference, tokens):
    positions, label, mass, error, page, pdf = reference
    if len(positions) != len(tokens) or len(tokens) not in (1, 2):
        raise ValueError("One single term or two paired terms expected")
    lo, hi = F(mass)-F(error), F(mass)+F(error)

    def locate(interval):
        a, b = interval
        if b < lo:
            return "below"
        if a > hi:
            return "above"
        return "inside" if lo <= a <= b <= hi else "partial"

    result = dict(positions=positions, label=label, mass_MeV=mass, error_MeV=error,
                  table_page=page, pdf_page=pdf, terms_MeV=tokens,
                  terms=[locate(eta.field.box(t)) for t in tokens])
    if len(tokens) == 2:
        mid = midpoint(*tokens)
        result["mean"] = locate(tuple(map(F, mid["mean_interval_MeV"])))
        result["mean_minus_center_MeV"] = decimal(F(mid["mean_MeV"])-F(mass), 5)
    return result


def fine_target(params, order):
    """Change only (110) as on H003 p.297, kappa=0. Other inputs fixed to H004."""
    if type(order) is not int or order < 4:
        raise ValueError("Real refined eta branch requires integer order >=4")
    W, a, b = params
    return W*(1+a*order/(order+4)+b*I.point(order*(order-4)).sqrt()/2)


def grid_point(params, order):
    target = fine_target(params, order)
    base, _, d, _ = boundary.bracket(target)
    state = eta.structure(boundary.selection(base, d))
    return dict(order=order, W1=limits(target), x=state["x"], m=state["m"], beta=state["beta_107a"])


def grid_check(params, orders, reference, step, mean):
    left, right = orders
    old = [grid_point(params, 2*n) for n in orders]
    for n, state in zip(orders, old, strict=True):
        if state["x"] != reference[n]["x"] or state["m"] != reference[n]["m"]:
            raise ArithmeticError("Even refined point differs from Etappe 59")
    # Halfway in order is a preselected diagnostic, not an assignment in either book.
    center = grid_point(params, left+right)
    E = step*center["m"]
    gap = E-I(*map(F, mean["mean_interval_MeV"]))
    return dict(even_orders=[x["order"] for x in old], center=center,
                center_energy_MeV=limits(E, 6), minus_print_mean_MeV=limits(gap, 6),
                overlaps_print_mean=gap.lo <= 0 <= gap.hi,
                twice_m_minus_endpoints=2*center["m"]-sum(state["m"] for state in old))


def calculate():
    rows, controls = tables()
    saved = json.loads(eta.OUTPUT.read_text(encoding="utf-8"))["profiles"]
    params = dict(structure.profiles())
    states = {name: {s["N"]: s for s in saved[name]["states"]} for name in PROFILES}
    step = I(*eta.field.box(eta.inputs()[0][0][1]))/59093
    kappas = {name: int(code[-1]) for name, code, *_ in eta.book.load_table()["rows"]}
    report = dict(scope="H004 printed order. Adjacency hypothesis, fixed PDG 1982 controls. H003 grid change only.",
                  families={}, pairs=[], other_runs=[], historical=[])
    for key, items in rows.items():
        report["families"][key] = dict(positions=len(items), stars=sum(r[2] == "*" for r in items),
                                       kappa=kappas[key])
        for group in runs(items):
            positions = [pos for pos, _ in group]
            if len(group) != 2:
                report["other_runs"].append(dict(family=key, positions=positions))
                continue
            orders = [r[0] for _, r in group]
            tokens = [r[1] for _, r in group]
            mid = midpoint(*tokens)
            pair = dict(family=key, positions=positions, orders=orders, terms_MeV=tokens, **mid)
            if key == "eta":
                pair["grid"] = {name: grid_check(params[name], orders, states[name], step, mid)
                                for name in PROFILES}
            report["pairs"].append(pair)
    expected = [[2]]+[p["positions"] for p in report["pairs"] if p["family"] == "eta"]
    if expected != [r[0] for r in controls] or rows["eta"][1][2] != "":
        raise ValueError("Historical control positions no longer match the printed eta list")
    for item in controls:
        report["historical"].append(control(item, [rows["eta"][i-1][1] for i in item[0]]))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if args.check:
        if result != json.loads(OUTPUT.read_text(encoding="utf-8")):
            raise SystemExit("Stored meson star comparison differs")
        print("OK: printed star runs, historical controls and finer eta grid")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
