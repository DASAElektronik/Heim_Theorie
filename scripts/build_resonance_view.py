"""Build the portable side-by-side view from the stored result files."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "07_outputs/Resonanzvergleich.html"


def render():
    template = (ROOT / "scripts/resonance_view.html").read_text(encoding="utf-8")
    logo = (ROOT / "07_outputs/figures/heim_logo.svg").read_text(encoding="utf-8")
    data = {}
    for key, name in (("states", "resonance_search"), ("times", "extended_lifetime")):
        path = ROOT / "05_analysis" / (name+"_results.json")
        data[key] = json.loads(path.read_text(encoding="utf-8"))
    path = ROOT / "05_analysis/excitation_reading.json"
    forward = json.loads(path.read_text(encoding="utf-8"))
    for entry in forward["rows"]:
        entry["profiles"] = {name: entry["profiles"][name] for name in
                             ("control", "omega", "together", "printed_scale")}
        del entry["last_zone"]
    data["forward"] = forward
    product = json.loads((ROOT / "05_analysis/eta_product_results.json").read_text(encoding="utf-8"))
    data["delta"] = {**product["delta"], **product["summary"]["DELTA_++"],
                     "manuscripts": product["manuscripts"]["delta"]["rows"]}
    block = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return template.replace("<!--LOGO-->", logo).replace("/*DATA*/null", block.replace("<", r"\u003c"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    html = render()
    if cli.parse_args().write:
        OUT.write_text(html, encoding="utf-8", newline="\n")
    elif OUT.read_text(encoding="utf-8") != html:
        raise SystemExit("Stored comparison differs")
    print("OK", OUT.name)
