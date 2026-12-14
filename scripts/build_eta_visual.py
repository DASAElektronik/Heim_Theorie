"""Build the portable interactive H004 illustration, with no network or JS dependencies."""
import argparse
from decimal import Decimal, localcontext
import json

if __package__:
    from . import audit_eta_107a as boundary, audit_eta_grid as grid, audit_meson_stars as stars
    from . import audit_eta_prime as prime
    from . import audit_eta_114 as substitutions, audit_eta_resonance as eta, audit_eta_structure as structure
else:
    import audit_eta_107a as boundary
    import audit_eta_grid as grid
    import audit_eta_prime as prime
    import audit_meson_stars as stars
    import audit_eta_114 as substitutions
    import audit_eta_resonance as eta
    import audit_eta_structure as structure

TEMPLATE = eta.book.ROOT / "scripts/heim_visual.html"
OUTPUT = eta.book.ROOT / "07_outputs/Heims_Theorie.html"


def prime_panel():
    result = json.loads(prime.OUTPUT.read_text(encoding="utf-8"))
    panel = {}
    for edition, entry in result["editions"].items():
        panel[edition] = {}
        for mode, profile in entry["profiles"].items():
            check = next(c for c in profile["checks"] if c["N"] == result["target_N"])
            panel[edition][mode] = dict(N3=profile["parameters"]["N3"], target=check,
                                        x=profile["nearby"][-1]["x"],
                                        points=[{k: row[k] for k in ("N", "MeV", "passes_9")}
                                                for row in profile["nearby"]])
    return panel


def payload(precision=60):
    with localcontext() as ctx:
        ctx.prec = precision
        params = dict(eta.parameters())["printed_inverses"]
        rows = [eta.select(i, params) for i in range(eta.LIMIT+1)]
        fine = json.loads(grid.OUTPUT.read_text(encoding="utf-8"))["profiles"][grid.PRIMARY]
        zones = [rows[r//2]["x"] if r%2 == 0 else eta.select_real(Decimal(r)/2, params)["x"]
                 for r in range(grid.FIRST, grid.LAST+1)]
        if grid.digest(zones) != fine["zones_sha256"]:
            raise ArithmeticError("Half orders differ from interval reconstruction")
        tokens, scales = eta.inputs()
        ground = eta.book.load_table()["rows"]
        profiles = eta.calculate(precision)["profiles"]
        primary = profiles["printed_inverses"]
        checks = primary["checks"]
        bounds = json.loads(structure.OUTPUT.read_text(encoding="utf-8"))
        edge = json.loads(boundary.OUTPUT.read_text(encoding="utf-8"))
        cases = edge["profiles"]["printed_inverses"]["cases"]
        gaps = {str(r["N"]): r["excluded_gap"] for r in bounds["profiles"]["printed_inverses"]["rows"]
                if r["excluded_gap"]}
        # Keep the full exact selection in Python. JS uses formatted traces only for display.
        series = [[*r["x"], r["m"], float(r["W1"]), float(r["W5"]) if r["W5"] is not None else None]
                  for r in rows]
        return dict(series=series, ground=ground, printed=tokens, checks=checks,
                    scales={k: float(v) for k, v in scales.items()}, summary=primary["summary"],
                    params=primary["params"], limit=primary["limit"],
                    gaps=gaps, massGap=bounds["mass_gap_62"],
                    stars=json.loads(stars.OUTPUT.read_text(encoding="utf-8")),
                    refined=dict(odd=zones[1::2], counts=fine["odd"], triples=fine["local_triples"]),
                    etaPrime=prime_panel(), eta107a=cases, stepKeV=edge["step_keV"][0],
                    eta114=json.loads(substitutions.OUTPUT.read_text(encoding="utf-8")),
                    roots=profiles["equation_105"]["summary"])


def render(data):
    template = TEMPLATE.read_text(encoding="utf-8")
    marker = "/*HEIM_DATA*/null"
    if template.count(marker) != 1:
        raise ValueError("Expected one data insertion point")
    block = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return template.replace(marker, block.replace("<", r"\u003c"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = payload()
    if data != payload(90):
        raise SystemExit("60/90 digit results differ")
    html = render(data)
    if args.check:
        if OUTPUT.read_text(encoding="utf-8") != html:
            raise SystemExit("Stored HTML differs")
    else:
        OUTPUT.write_text(html, encoding="utf-8", newline="\n")
    print(f"OK: {OUTPUT.name}, {len(data['series'])} eta orders, {len(data['ground'])} ground masses")
