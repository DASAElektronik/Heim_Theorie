"""Etappe 58. Test integer energy spacings only, without selecting any zones."""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
from math import ceil, floor

if __package__:
    from . import audit_field_coefficient as field
else:
    import audit_field_coefficient as field

INPUT = field.book.INPUT.with_name("neutral_resonances.json")
OUTPUT = field.OUTPUT.with_name("neutral_spacing_results.json")
FAMILIES = ("eta", "K0", "pi0")


def intersect(a, b):
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    return (lo, hi) if lo <= hi else None


def indices(energy, base, scale):
    """E = base + 4*m*S. All integer possibilities, including ties."""
    low = ceil((energy[0]-base[1])/(4*scale[1]))
    high = floor((energy[1]-base[0])/(4*scale[0]))
    return list(range(low, high+1))


def shared_base(scale, energy, m, earlier):
    """Clip S using all pairwise intersections of allowed base intervals."""
    for other, n in earlier:
        # The ranges of E_i-4*m_i*S and E_j-4*m_j*S must intersect.
        if m == n:
            if intersect(energy, other) is None:
                return None
        else:
            p = (energy[0]-other[1])/(4*(m-n))
            q = (energy[1]-other[0])/(4*(m-n))
            scale = intersect(scale, (min(p, q), max(p, q)))
            if scale is None:
                return None
    return scale


def merge(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if result and lo <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], hi))
        else:
            result.append((lo, hi))
    return result


def joint(groups):
    result = groups[0]
    for group in groups[1:]:
        result = merge(part for a in result for b in group if (part := intersect(a, b)))
    return result


def solve_family(family, table, base, scale, shape, V, common, width, with_z=False):
    """For eta m is absolute, for K0 and pi0 it counts steps above ground."""
    if family == "eta":
        base = F(0), F(0)
    branches = [(scale, [(base, 0)])]
    linked = [field.dec(scale)]
    t, slope = shape["t"], shape["slope"]
    if family == "eta":
        t, slope = D(0), D(0)
    rows = []
    tokens = list(table[family])
    if with_z and family in table["Z_by_parent"]:
        tokens.append(table["Z_by_parent"][family])
    for order, token, mark in tokens:
        e = field.box(token, 10**6, width)
        options = indices(e, base, scale)
        branches = [(cut, earlier+[(e, m)]) for interval, earlier in branches for m in options
                    if (cut := shared_base(interval, e, m, earlier)) is not None]
        candidates = [tuple((value-t*V)/(slope+4*m) for value in field.dec(e)) for m in options]
        linked = joint([linked, candidates])
        raw_m = ((e[0]-base[1])/(4*scale[1]), (e[1]-base[0])/(4*scale[0]))
        rows.append(dict(N=order, MeV=token, mark=mark, possible_m=options,
                         index_bounds=field.dec(raw_m), after_Av_S_eV=candidates,
                         linked_to_ground=bool(common and joint([[common], candidates]))))
    return rows, merge(s for s, _ in branches), linked


def describe(intervals):
    return [dict(exact=list(map(str, pair)), eV=field.dec(pair)) for pair in intervals]


def paired_certificate(table, data, width):
    """Direct comparison of two starred entries using printed nu_pi as the field."""
    scale = field.anchors(data, width)[0]
    zero = F(0), F(0)
    pion = field.box(data["assigned_field_keV"]["pi0"], 1000, width)
    cases = {}
    for label, order, base in (("eta", 813, zero), ("pi0", 598, pion)):
        energy, = [field.box(e, 10**6, width) for n, e, mark in table[label] if n == order and mark == "*"]
        counts = indices(energy, base, scale)
        allowed = [tuple((energy[i]-base[1-i])/(4*m) for i in (0, 1)) for m in counts]
        cases[label] = dict(N=order, absolute_indices=counts, S_eV=describe(allowed))
    if width == 2:
        eta_m, = cases["eta"]["absolute_indices"]
        pi_m, = cases["pi0"]["absolute_indices"]
        lo = F(cases["eta"]["S_eV"][0]["exact"][0])
        hi = F(cases["pi0"]["S_eV"][0]["exact"][1])
        gap = (lo-hi)*4*pi_m
        cases.update(gap_eV=field.book.anchor.decimal_fraction(gap), exact_gap_eV=str(gap))
    return cases


def evaluate(precision, width):
    with localcontext() as ctx:
        ctx.prec = precision
        data = field.book.load_table()
        table = json.loads(INPUT.read_text(encoding="utf-8"))
        pi = field.book.coupling.mathematical_pi()
        relation = field.mass_relations(data, pi, width)
        scale = field.anchors(data, width)[0]
        common = relation["common_S_eV"]
        ground = {r[0]: field.box(r[-1], 10**6, width) for r in data["rows"]}
        lookup = {r["id"]: r for r in relation["rows"]}
        output = dict(input=INPUT.relative_to(field.book.ROOT).as_posix(),
                      scope="Necessary spacing at fixed ground labels. N is not m. Rational free-base test, decimal field relation.",
                      eta_anchor=describe([scale]), ground_relation_eV=common, families={})
        output["starred_pair_followup"] = paired_certificate(table, data, width)
        for z in (False, True):
            raw, linked = [], []
            for name in FAMILIES:
                rows, family, constrained = solve_family(name, table, ground[name], scale,
                                                         lookup[name], relation["V_input_eV"], common, width, z)
                raw.append(family)
                linked.append(constrained)
                if not z:
                    output["families"][name] = dict(rows=rows, shared_base=describe(family),
                                                    linked_S_eV=constrained,
                                                    missed_N=[r["N"] for r in rows if not r["linked_to_ground"]])
                elif name in table["Z_by_parent"]:
                    output["families"][name].update(Z=rows[-1], with_Z=describe(family),
                                                    linked_with_Z_eV=constrained)
            all_free = joint(raw)
            in_ground = joint([[field.dec(pair) for pair in all_free], [common]]) if common else []
            output["including_Z" if z else "main"] = dict(
                shared_base=describe(all_free), intersect_ground_eV=in_ground,
                linked_and_ground_eV=joint(linked+[[common]]) if common else [])
        unmarked = {k: [r for r in table[k] if r[2] != "*"] for k in FAMILIES}
        checks = [solve_family(k, unmarked, ground[k], scale, lookup[k],
                              relation["V_input_eV"], common, width) for k in FAMILIES]
        output["unstarred_followup"] = dict(
            count=sum(len(r) for r in unmarked.values()), shared_base=describe(joint([c[1] for c in checks])),
            linked_and_ground_eV=joint([c[2] for c in checks]+[[common]]) if common else [],
            misses={k: [r["N"] for r in c[0] if not r["linked_to_ground"]]
                    for k, c in zip(FAMILIES, checks, strict=True)})
        return field.prev.display(output)


def calculate(precision=60):
    return {name: evaluate(precision, width) for name, width in (("half_unit", 1), ("full_unit", 2))}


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
        print("OK: 58 neutral table positions and two separate Z checks")
    elif args.write:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
