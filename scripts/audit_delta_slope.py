"""Cross-check workbook 0.4 at P=3, k=2, kappa=0 using the scale from J0033."""
import argparse
import hashlib
import json
from math import e, isclose, pi, sqrt
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

if __package__:
    from . import audit_eta_product as product
else:
    import audit_eta_product as product

order = product.inv.order
OUT = order.ROOT / "05_analysis/delta_slope.json"
WORKBOOK_HASH = "de1b2a4bd1287a40ec0d88024efcbe20769125d9d716d1dd46f6907bf5b62d66"


def check_source(path):
    """Optional read-only trace of the pinned workbook. No Excel or macro execution."""
    if hashlib.sha256(path.read_bytes()).hexdigest() != WORKBOOK_HASH:
        raise ValueError("Expected the archived H008 workbook, version 0.4")
    with ZipFile(path) as archive:
        book = ET.fromstring(archive.read("xl/workbook.xml"))
        names = {node.get("name"): node.text for node in book.findall(".//{*}definedName")}
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet3.xml"))
        formulas = {c.get("r"): c.findtext("{*}f") or "" for c in sheet.findall(".//{*}c")}
    for label, ref in [("ag", "120"), ("bg", "118"), ("C.", "117"), ("X.", "119")]:
        if names[label] != "Elementarteilchen!$D$"+ref:
            raise ValueError(label)
    for address, token in [("D120", "_eta11*_eta12*P..2"), ("D120", "P^2/k*(4-k)/4"),
                           ("D118", "(P^2+1)"), ("D118", "-C."), ("D121", "ag*N/(N+1)+bg*N"),
                           ("D68", "IF(kq=2,OffsetN3,0)")]:
        if token not in "".join(formulas[address].split()):
            raise ValueError(address)


def terms(q):
    """Specialization of Elementarteilchen D117:D120, with alpha fixed to 1/137.03604095."""
    eta = pi/(pi**4+4)**.25
    eta11, eta12 = pi/(pi**4+5)**.25, pi/(pi**4+6)**.25
    t = pi/(pi**4+6*q**4)**.25
    theta, theta12 = 1+2*sqrt(eta)+5*eta, 1+2*sqrt(eta12)+5*eta12
    a = (9/4+pi/4-3*eta11*eta12)/t**2.5
    C = pi*(1-sqrt(eta))**2*(1+sqrt(pi)+3/8*(
        3/e+q*(8+t)+4*pi*e/sqrt(eta)*(1-q*3*pi*eta/(5*e*t))))
    inner = (1+sqrt(eta))/2*(1+.75*eta11*eta12)+theta12/theta-24/10
    total = theta*10*inner/(137.03604095*16*t**2.5)
    return dict(a=a, C=C, b_plus_C=total, b=total-C)


def calculate():
    data = json.loads(product.OUT.read_text(encoding="utf-8"))
    rows = {r["name"]: r for r in order.calculate()["rows"] if r["P"] == 3}
    checks = {}
    for name, row in rows.items():
        t = terms(abs(row["charge"]))
        if not isclose(t["a"], product.new_a(row), abs_tol=1e-14, rel_tol=0):
            raise ArithmeticError("D120 mismatch")
        if not isclose(t["b"], row["print_real"]["reading"]["b"], abs_tol=1e-14, rel_tol=0):
            raise ArithmeticError("D118 mismatch")
        limit = row["target"]
        z, w = row["print_real"]["value"], row["W"]
        scale = [(product.inv.slope(z, w, t["a"], n)+t["C"])/t["b_plus_C"]
                 for n in (limit+1, limit)]
        tenth = t["b_plus_C"]/10-t["C"]
        checks[name] = dict(**t, printed_L=limit, scale_for_L=scale,
                            L=order.order(z, w, t["a"], t["b"]),
                            L_if_tenth=order.order(z, w, t["a"], tenth))
    key = "DELTA_++"
    t, ground = checks[key], rows[key]
    lo, hi, _ = data["summary"][key]["intersection"][0]
    trial_b = t["b_plus_C"]/10-t["C"]
    hits = {}
    for label, case in [("IGW_2003", data), ("typescripts", data["manuscripts"])]:
        matches = []
        for r in case["delta"]["rows"]:
            trial = product.forward_delta(ground, t["a"], trial_b, r["N"])
            if trial and abs(trial["mass"]-r["target_MeV"]) <= .1 and abs(trial["kb"]-r["target_kb"]) <= .5:
                matches.append(r["N"])
        hits[label] = matches
    return dict(states=checks, delta_b=[lo, hi],
                delta_scale=[(x+t["C"])/t["b_plus_C"] for x in (lo, hi)],
                b_if_tenth=trial_b, distance_above_upper=(trial_b-hi)/(hi-lo),
                hits_if_tenth=hits)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    cli.add_argument("--workbook", type=Path)
    args = cli.parse_args()
    if args.workbook:
        check_source(args.workbook)
    payload = json.dumps(calculate(), ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif json.loads(OUT.read_text("utf-8")) != json.loads(payload):
        raise SystemExit("Stored Delta comparison differs")
    print("OK", OUT.name)
