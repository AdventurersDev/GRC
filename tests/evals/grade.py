#!/usr/bin/env python3
"""Grade behavioural eval responses.

Layout: <run_dir>/<config>/<eval_id>.md, e.g. runs/2026-12-08/with_skill/P001.md and .../without_skill/P001.md
Usage: python3 grade.py <run_dir> [--json]

Automatic checks (regex `any` must match, `none` must not match) are scored per eval. Assertions without
automatic checks are listed for a judge (human or a separate model that has not seen the skill).
Exit 0 always unless input is invalid (2); this reports, it does not gate.
"""
import json, os, re, sys

def main(argv):
    if not argv:
        print(__doc__); return 2
    run = argv[0]; as_json = "--json" in argv
    ev = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "evals.json")))["evals"]
    if not os.path.isdir(run):
        print(f"error: {run} is not a directory", file=sys.stderr); return 2
    report = {}
    for cfg in sorted(d for d in os.listdir(run) if os.path.isdir(os.path.join(run, d))):
        rows = []
        for e in ev:
            f = os.path.join(run, cfg, e["id"] + ".md")
            if not os.path.exists(f):
                continue
            t = open(f, encoding="utf-8").read()
            res = []
            for c in e["checks"]:
                ok = any(re.search(p, t, re.M) for p in c.get("any", [])) if "any" in c else True
                ok = ok and not any(re.search(p, t, re.M) for p in c.get("none", []))
                res.append({"check": c["desc"], "passed": ok})
            rows.append({"id": e["id"], "framework": e["framework"], "auto_passed": sum(r["passed"] for r in res), "auto_total": len(res),
                         "checks": res, "judge_assertions": e["assertions"]})
        report[cfg] = rows
    if as_json:
        print(json.dumps(report, indent=1)); return 0
    for cfg, rows in report.items():
        p = sum(r["auto_passed"] for r in rows); t = sum(r["auto_total"] for r in rows)
        print(f"== {cfg}: {len(rows)} responses, automatic checks {p}/{t}")
        for r in rows:
            if r["auto_total"] and r["auto_passed"] < r["auto_total"]:
                print(f"  {r['id']} {r['framework']}: " + ", ".join(c["check"] for c in r["checks"] if not c["passed"]))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
