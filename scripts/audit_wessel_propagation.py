"""Trace charge, transcription and N3 effects separately on the twelve Delta rows."""
import argparse
from dataclasses import replace
from statistics import median

if __package__:
    from . import audit_resonance_scale as rs, audit_resonance_search as base
    from . import audit_resonance_selection as selection, heim_extended as eq
    from .wessel_grid import publish
else:
    import audit_resonance_scale as rs
    import audit_resonance_search as base
    import audit_resonance_selection as selection
    import heim_extended as eq
    from wessel_grid import publish


def evaluate(source, target, n3=None):
    ref = replace(source, mass=target)
    solution = base.search(ref, base.LIMITS[2][1:3], n3=n3)
    return dict(q=ref.charge, target_MeV=target, Q=solution["Q"], kappa=solution["kappa"],
                zones=solution["x"], dM_MeV=round(solution["mass"]-target, 8),
                dKB=round(solution["kb"]-ref.kb, 8), df=round(solution["df"], 8),
                z0=solution["z0"], failed=solution["failed"],
                mass_only_dM=round(solution["mass_only_dM"], 8),
                mass_only_dKB=round(solution["mass_only_dKB"], 8))


def fixed(zones, delta):
    """Signed change when replacing only N3 in the same q=2 state."""
    w = zones[2]
    return dict(w=w, dM_MeV=round(eq.UNIT*delta*w*(w+1), 9), dKB=round(delta*w/2, 9))


def calculate():
    table = {r["N"]: r for r in rs.read("resonance_scale.json")["delta"]}
    port = eq.coefficients(2, 2).n3
    printed = float(rs.N123[2, 2][2])
    delta = printed-port
    rows = []
    for r in base.inputs():
        if r.k != 2 or r.P != 3:
            continue
        corrected = selection.manuscript(r)
        if r.charge != 0 or corrected.charge != 2:
            raise ValueError("Check source conventions before interpreting the intervention")
        item = table[r.N]
        target = float(item["target_MeV"])
        a = evaluate(r, r.mass)
        b = evaluate(corrected, r.mass)
        c = evaluate(corrected, target)
        d = evaluate(corrected, target, printed)
        rows.append(dict(N=r.N, port=a, charge=b, manuscript_mass=c, replace_n3=d,
                         fixed_search=fixed(c["zones"], delta),
                         fixed_stage77=fixed(item["x"], delta)))

    if len(rows) != len(table) or len({r["N"] for r in rows}) != 12:
        raise ArithmeticError("Unexpected Delta subset")
    summary = {}
    for key in ("port", "charge", "manuscript_mass", "replace_n3"):
        samples = [r[key] for r in rows]
        summary[key] = dict(z0=sum(r["z0"] for r in samples),
                            kb_half=sum(abs(r["dKB"]) <= .5 for r in samples),
                            joint=sum(abs(r["dKB"]) <= .5 and abs(r["dM_MeV"]) < 2 for r in samples),
                            max_error_MeV=max(abs(r["dM_MeV"]) for r in samples),
                            median_error_MeV=round(median(abs(r["dM_MeV"]) for r in samples), 8))
    for key in ("fixed_search", "fixed_stage77"):
        differences = [abs(r[key]["dM_MeV"]) for r in rows]
        summary[key] = dict(over_50keV=sum(x > .05 for x in differences),
                            min_MeV=min(differences), max_MeV=max(differences))
    changes = {key: sum(r["manuscript_mass"][key] != r["replace_n3"][key] for r in rows)
               for key in ("zones", "Q", "kappa", "z0")}
    return dict(n3_port=round(port, 12), n3_print=printed, summary=summary,
                changes_after_new_search=changes, rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = calculate()
    publish("wessel_propagation", result, args.write)
    print(result["summary"], result["changes_after_new_search"])
