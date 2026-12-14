"""Lifetime denominators, log output and source-unit checks for the 18 port entries."""
import argparse
from decimal import Decimal
import json
from math import log10
from pathlib import Path

if __package__:
    from . import audit_extended_lifetimes as life, heim_extended as eq
else:
    import audit_extended_lifetimes as life
    import heim_extended as eq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "05_analysis/lifetime_sources.json"
SOURCE = ROOT / "04_reconstruction/alpha_audit/resonance_sources.json"


def seconds(mantissa, power, column):
    """Apply the unit of the column exactly once, in addition to the local exponent."""
    return float(Decimal(mantissa).scaleb(power+column))


def measures(ratios):
    logs = [log10(v) for v in ratios]
    printed = [float(f"{v:+.2f}") for v in logs]
    return dict(factor_3=sum(1/3 <= v <= 3 for v in ratios),
                pct12=sum(abs(v-1) <= .12 for v in ratios),
                pct01=sum(abs(v-1) <= .01 for v in ratios),
                log05=sum(abs(v) <= .05 for v in logs),
                printed_log05=sum(abs(v) <= .05 for v in printed),
                printed_log00=printed.count(0.0))


def calculate():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    port = json.loads(life.INPUT.read_text(encoding="utf-8"))["ground"]
    printed = {r[0]: r[1:] for r in data["H013"]}
    column = data["time_column_exponent"]
    rows = []
    for entry in port:
        key, reference = entry[0], entry[-1]
        if reference <= 0:
            continue
        row = life.lifetime(entry, .75)
        old_mass = row["mass_MeV"]-abs(row["charge"])*eq.CHARGE*(1-eq.PLUS)
        old_seconds = row["seconds"]*row["mass_MeV"]/old_mass
        _, mantissa, power, occupations = printed[key]
        h013 = seconds(mantissa, power, column)
        s006 = seconds(*data["S006_time_differences"].get(key, [mantissa, power]), column)
        s012_table = data["S012_g_tables_seconds_different_from_H013"].get(key, h013)
        rows.append(dict(name=key, reference=reference, prediction=row["seconds"],
                         legacy_charge=old_seconds, H013=h013, S006=s006, g_tables=s012_table,
                         same_occupation=occupations == row["occupation"],
                         relative_percent=100*(row["ratio"]-1), log10_ratio=log10(row["ratio"]),
                         log_display=f'{log10(row["ratio"]):+.2f}',
                         relative_to_H013=row["seconds"]/h013-1))
    summary = {k: measures([r[k]/r["reference"] for r in rows]) for k in
               ("prediction", "legacy_charge", "H013", "S006", "g_tables")}
    summary["same_occupation"] = sum(r["same_occupation"] for r in rows)
    return dict(summary=summary, rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    result = calculate()
    payload = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored time-source results differ")
    print(json.dumps(result["summary"]))
