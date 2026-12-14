"""Rebuild the May comparison from transcriptions and the original reference edition."""
import argparse
import csv
from decimal import Decimal as D, localcontext
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "02_raw_data/reference_particle_masses_start.csv"
TRANSCRIPT = ROOT / "02_raw_data/initial_mass_sources.csv"
INPUTS = ROOT / "04_reconstruction/alpha_audit"
OUTPUT = ROOT / "05_analysis/initial_mass_residuals.csv"
FIELDS = ["particle", "symbol", "source_id", "locator", "heim_value_mev", "modern_value_mev",
          "modern_uncertainty_mev", "heim_minus_reference_mev", "relative_error_percent",
          "difference_over_reference_uncertainty", "reference_edition", "claim_status"]


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check_ground(rows):
    """Compare every printed H005 entry with the versioned H013 inputs by symbol."""
    h013 = json.loads((INPUTS / "resonance_sources.json").read_text("utf-8"), parse_float=D)
    ground = {name: mass for name, mass, *_ in h013["H013"]}
    extra = json.loads((INPUTS / "order_limit_inputs.json").read_text("utf-8"))
    ground.update({k: D(v) for k, v in extra["additional_MeV"].items()})
    matched = set()
    for r in rows:
        if r["source_id"] != "H005":
            continue
        key = r["h013_symbol"]
        if key in matched or D(r["mass_mev"]) != ground[key]:
            raise ValueError(f"Check H005 vs H013 for {key}")
        matched.add(key)
    if len(matched) != 16:
        raise ValueError("Incomplete H005 table")
    return matched


def residuals(value, reference, uncertainty):
    if not all(x.is_finite() and x > 0 for x in (value, reference, uncertainty)):
        raise ValueError("Positive finite mass, reference and uncertainty required")
    with localcontext() as ctx:
        ctx.prec = 50
        delta = value-reference
        return format(delta, "f"), f"{100*delta/reference:.12f}", f"{delta/uncertainty:.10f}"


def render():
    refs = read(REFERENCE)
    reference = {r["symbol"]: r for r in refs}
    if len(reference) != len(refs) or set(reference) != {"e", "mu", "p", "n", "tau", "W", "Z"}:
        raise ValueError("Check original seven references")
    sources = read(TRANSCRIPT)
    check_ground(sources)
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(FIELDS)
    seen = set()
    for r in sources:
        symbol = r["symbol"]
        if symbol not in reference:
            if r["source_id"] != "H005" or r["claim_status"] != "source_comparison_only":
                raise ValueError(f"Missing reference for {symbol}")
            continue
        key = r["source_id"], symbol, r["locator"]
        if key in seen:
            raise ValueError(f"Duplicate comparison {key}")
        seen.add(key)
        ref = reference[symbol]
        values = r["mass_mev"], ref["modern_value_mev_c2"], ref["standard_uncertainty_mev_c2"]
        writer.writerow([ref["particle"], symbol, r["source_id"], r["locator"], *values,
                         *residuals(*map(D, values)), ref["preferred_source"], r["claim_status"]])
    if len(seen) != 13:
        raise ValueError("The original comparison has 13 rows")
    return stream.getvalue()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    data = render()
    if args.write:
        OUTPUT.write_text(data, encoding="utf-8", newline="\n")
    elif OUTPUT.read_text(encoding="utf-8") != data:
        raise SystemExit("Initial mass comparison differs")
    print("OK: 16 H005/H013 masses, 13 residuals, 7 references")
