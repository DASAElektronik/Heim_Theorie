"""Check the tracked tree. Also works on a clean git archive without local source caches."""
import argparse
import ast
import csv
from collections import Counter
import json
from pathlib import Path
import posixpath
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LIB = "04_reconstruction/formula_library/"
LINK = re.compile(r'\]\(([^)]+)\)|<img [^>]*?src="([^"]+)"')


def files():
    if (ROOT / ".git").exists():
        data = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        return set(data.decode("utf-8").split("\0")[:-1])
    return {f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*") if f.is_file()}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8-sig")


def unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key {key}")
        out[key] = value
    return out


def table(name, key=None):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        r = csv.DictReader(stream)
        rows = list(r)
        if len(set(r.fieldnames)) != len(r.fieldnames) or any(
                None in row or None in row.values() for row in rows):
            raise ValueError(f"CSV fields: {name}")
    if not key:
        return rows
    indexed = {row[key]: row for row in rows}
    if not all(indexed) or len(indexed) != len(rows):
        raise ValueError(f"missing/duplicate {key} in {name}")
    return indexed


def links(name, text):
    """Inline Markdown file paths and img src, excluding code, URLs and fragments."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m and (not fence or m[1].startswith(fence)):
            fence = None if fence else m[1]
            continue
        if fence:
            continue
        line = re.sub(r"(`+).*?\1", "", line)
        for match in LINK.finditer(line):
            target = unquote((match[1] or match[2]).split("#", 1)[0].strip())
            if not target or re.match(r"\w+:|//", target):
                continue
            yield number, posixpath.normpath(posixpath.join(posixpath.dirname(name), target))


def catalog(paths):
    formulas = table(LIB+"formula_catalog.csv", "formula_id")
    queue = table(LIB+"SOURCE_CHECK_QUEUE.csv", "formula_id")
    decisions = table(LIB+"normalization/NORMALIZATION_DECISIONS.csv", "decision_id")
    if set(formulas) != set(queue):
        raise ValueError("Formula catalog and source queue differ")
    for key, row in formulas.items():
        check = queue[key]
        if (row["source_lines"] != check["source_lines"] or row["source_file"] != check["source_text"]
                or (row["status"] == "source_checked" and check["status"] != "checked")
                or LIB+"formulas/"+key+".md" not in paths):
            raise ValueError(f"Check source mapping for {key}")
    for key, row in decisions.items():
        if {s.strip() for s in row["formula_id"].split(";")} - formulas.keys():
            raise ValueError(f"Unknown formula for {key}")
        match = re.search(r"(normalization/decisions/[^ ]+\.md)", row["next_action"])
        if not match or LIB+match[1] not in paths:
            raise ValueError(f"Missing decision record for {key}")
    print("Formulas:", len(formulas), "decisions:", dict(Counter(d["status"] for d in decisions.values())))


def check(paths):
    folders = {p.as_posix() for name in paths for p in Path(name).parents}
    counts = Counter()
    for name in sorted(paths):
        if not (ROOT / name).is_file():
            raise ValueError(f"Missing tracked file {name}")
        ext = Path(name).suffix
        counts[ext] += 1
        if ext == ".json":
            try:
                json.loads(read(name), object_pairs_hook=unique)
            except ValueError as exc:
                raise ValueError(f"{name}: {exc}") from exc
        elif ext == ".csv":
            table(name)
        elif ext == ".md":
            for line, target in links(name, read(name)):
                counts["links"] += 1
                if target not in paths and target not in folders:
                    raise ValueError(f"{name}:{line}: path not included: {target}")
    catalog(paths)
    index = "06_docs/README.md"
    linked = [link for _, link in links(index, read(index)) if link.startswith("06_docs/")]
    expected = {p for p in paths if p.startswith("06_docs/") and p.endswith(".md") and p != index}
    if set(linked) != expected or len(linked) != len(expected):
        raise ValueError(f"Check report index for missing or duplicate entries: {expected ^ set(linked)}")
    print("Local paths:", counts["links"], "Markdown:", counts[".md"], "reports:", len(expected),
          "JSON:", counts[".json"], "CSV:", counts[".csv"])


def impact(paths, name):
    """Trace potential reuse. Module imports do not prove numerical dependence."""
    graph = {}
    for path in sorted(paths):
        if not re.fullmatch(r"scripts/\w+\.py", path):
            continue
        tree = ast.parse(read(path), filename=path)
        deps = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                deps.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    deps.add(node.module)
                else:
                    deps.update(alias.name for alias in node.names)
        graph[Path(path).stem] = deps
    if name not in graph:
        raise ValueError(f"Unknown module in scripts: {name}")
    seen = {name}
    while True:
        new = {m for m, deps in graph.items() if deps & seen} - seen
        if not new:
            return sorted(seen-{name})
        seen.update(new)


def run(name, *args):
    print(name, *args, flush=True)
    subprocess.run([sys.executable, "-B", "-X", "utf8", name, *args], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--full", action="store_true", help="Run arithmetic checks, builds and unit tests")
    cli.add_argument("--impact", metavar="MODULE", help="List direct and indirect users in scripts/")
    args = cli.parse_args()
    paths = files()
    check(paths)
    if args.impact:
        users = impact(paths, args.impact)
        print(f"{args.impact}: {len(users)} potential users", *users, sep="\n")
    run("scripts/validate_finding_register.py")
    run("scripts/audit_initial_masses.py", "--check")
    if args.full:
        for name in sorted(paths):
            if re.fullmatch(r"scripts/audit_\w+\.py", name) and not name.endswith("/audit_initial_masses.py"):
                run(name, *([] if name.endswith("/audit_book_wz.py") else ["--check"]))
        for name in ("plot_book_mass_scale", "build_eta_visual", "build_resonance_view", "build_foundations", "build_review"):
            run(f"scripts/{name}.py", "--check")
        subprocess.run([sys.executable, "-B", "-X", "utf8", "-m", "unittest", "discover", "-s", "tests"],
                       cwd=ROOT, check=True)
    print("OK")
