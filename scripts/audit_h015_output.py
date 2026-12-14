"""Cross-check the 16 complete records of the H015 output photograph, PDF 38."""
import argparse
from decimal import Decimal as D, localcontext
import hashlib
import json
from pathlib import Path

if __package__:
    from . import audit_eta_structure as eta, audit_historical_constants as constants
else:
    import audit_eta_structure as eta
    import audit_historical_constants as constants

ROOT = Path(__file__).resolve().parents[1]
INPUT = constants.INPUT.with_name("h015_output_38.json")
OUTPUT = ROOT / "05_analysis/h015_output_38.json"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def margins(x):
    """Measured in neutral structural units. No mass scale or excitation formula."""
    u,v,w,d = x
    return [u**3-sum(i*i for i in range(1,v+1)), v*v-sum(range(1,w+1)), w-d]


def replay(orders, precision=60):
    """Only orders enter from the photograph, no occupations or masses."""
    with localcontext() as ctx:
        ctx.prec = precision
        params = dict(eta.profiles())["H015"]
        c = constants.initialize(read(constants.INPUT)["inputs"],precision)
        step = 4*c["AMU"]*c["FAKMEV"]*c["ALFP"]
        for n in orders:
            total = eta.total(params,n)
            x = eta.historical_trace(total)["x"]
            u,v,w,d = x
            # H015 PDF 24, GMASS with k=1, PG=QG=KQ=0, FIG=0.
            units = sum(i**3 for i in range(u+1))+sum(i*i for i in range(v+1))+sum(range(w+1))+d
            yield x, step*units, eta.limits(total)


def calculate(doc,precision=60):
    if doc["common_fields"] != dict(CS=0,KQ=0,EPS=1,QX=0):
        raise ValueError("Check neutral output fields")
    orders = [r[0] for r in doc["rows"]]
    if orders != list(range(25,41)):
        raise ValueError("Record sequence")
    rows = []
    for (n,x,raw,token),(computed,mass,total) in zip(doc["rows"],replay(orders,precision),strict=True):
        if any(type(j) is not int or j < 0 for j in x) or [
                a-b for a,b in zip(x,raw,strict=True)] != [3,3,2,1]:
            raise ValueError(f"Shift or sign at {n}")
        value = constants.number(token)
        if value.as_tuple().exponent != -4:
            raise ValueError("Expected 0.0001 MeV resolution")
        diffs = margins(x)
        rows.append(dict(N=n,printed=x,structural_margins=diffs,negative=[
            j for j,gap in enumerate(diffs,2) if gap < 0], W1=total, computed=computed,
            computed_MeV=format(mass,".10f"),error_eV=format((mass-value)*10**6,".6f"),
            match=computed == x and abs(mass-value) < D("0.00005")))
    return dict(replayed=sum(r["match"] for r in rows),
                negative_orders=[r["N"] for r in rows if r["negative"]],rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    cli.add_argument("--verify-sources", action="store_true")
    args = cli.parse_args()
    doc = read(INPUT)
    if args.verify_sources:
        digest = hashlib.sha256((ROOT/doc["scan"]).read_bytes()).hexdigest()
        if digest.lower() != read(constants.INPUT)["source_sha256"].lower():
            raise SystemExit("H015 source changed")
    rendered = json.dumps(calculate(doc),ensure_ascii=False,indent=2)+"\n"
    if args.write:
        OUTPUT.write_text(rendered,encoding="utf-8",newline="\n")
    elif OUTPUT.read_text("utf-8") != rendered:
        raise SystemExit("H015 photograph comparison differs")
    print("OK",OUTPUT.name)
