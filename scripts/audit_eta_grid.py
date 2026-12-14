"""Etappe 64. H003 p.297 in the fixed real H004 eta window. No empirical matching."""
import argparse
from decimal import localcontext
import hashlib
import json

if __package__:
    from . import audit_meson_stars as stars
else:
    import audit_meson_stars as stars

eta, structure = stars.eta, stars.structure
OUTPUT = eta.OUTPUT.with_name("eta_grid_results.json")
FIRST, LAST = 4, 2*eta.LIMIT
PRIMARY = stars.PROFILES[0]


def digest(rows):
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode("ascii")).hexdigest()


def counts(rows):
    minima = [min(s["beta"]) for s in rows]
    return dict(total=len(rows), negative=sum(x < 0 for x in minima),
                zero=minima.count(0), positive=sum(x > 0 for x in minima))


def triples(rows):
    """Local comparisons use unrounded integer masses, prior to any boundary reset."""
    eligible = rising = 0
    for i in range(1, len(rows)-1, 2):
        left, mid, right = rows[i-1:i+2]
        if all(min(s["beta"]) > 0 for s in (left, mid, right)):
            eligible += 1
            rising += left["m"] < mid["m"] < right["m"]
    return dict(all_positive=eligible, strictly_rising=rising, other=eligible-rising)


def trace(params):
    return [stars.grid_point(params, r) for r in range(FIRST, LAST+1)]


def order_check(params, rows):
    """Post-count check of the integer ordering lemma explained in the report."""
    W, a, b = params
    step = W*b/2
    if a.lo < 0 or step.lo <= 1:
        raise ArithmeticError("Increasing floors not guaranteed")
    checked = 0
    for left, right in zip(rows, rows[1:]):
        if not left["x"][:3] < right["x"][:3]:
            raise ArithmeticError("Expected lexicographic growth")
        if min(left["beta"]) >= 0:
            if right["m"] <= left["m"]:
                raise ArithmeticError("Mass did not increase after a nonnegative predecessor")
            checked += 1
    return dict(step_lower_term=structure.limits(step), nonnegative_predecessors=checked)


def compare(name, params):
    rows = trace(params)
    with localcontext() as ctx:
        ctx.prec = 70
        original = dict(eta.parameters())[name]
        for state in rows[::2]:
            old = eta.select(state["order"]//2, original)
            if (state["x"], state["m"], state["beta"]) != (old["x"], old["m"], old["beta_107a"]):
                raise ArithmeticError(f"Mismatch at even order {state['order']}")
    # For eta, (B33) gives a_B=0. Any fixed rescaling of its order preserves f_B(2r)=2f_B(r).
    W = params[0]
    f4, f8 = (stars.fine_target(params, r)/W-1 for r in (4, 8))
    result = dict(even=counts(rows[::2]), odd=counts(rows[1::2]),
                  f4=structure.limits(f4), f8=structure.limits(f8),
                  f8_minus_twice_f4=structure.limits(f8-2*f4),
                  order_check=order_check(params, rows),
                  zones_sha256=digest([s["x"] for s in rows]))
    if name == PRIMARY:
        result["local_triples"] = triples(rows)
        result["first_three"] = rows[:3]
    return result


def calculate():
    params = dict(structure.profiles())
    return dict(scope="H003 grid only. H004 eta inputs, before any reset. No identified particles.",
                old_window=[FIRST//2, LAST//2], refined_window=[FIRST, LAST],
                profiles={key: compare(key, params[key]) for key in stars.PROFILES})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if args.check:
        if result != json.loads(OUTPUT.read_text(encoding="utf-8")):
            raise SystemExit("Stored grid counts differ")
        print("OK: all even eta orders, added points and local triples")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2))
