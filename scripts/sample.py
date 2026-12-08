#!/usr/bin/env python3
"""Population reconciliation and reproducible sample selection for control testing.

Plugin-authored. Reads a CSV population, checks it before any sampling, then selects a seeded,
period-spread sample. It does not decide sample sizes: pass the size your auditor uses, or a
documented internal readiness size.

Usage:
  python3 sample.py population.csv --id-col change_id --date-col merged_at \
      --period-start 2026-01-01 --period-end 2026-06-30 --expected-count 412 --size 25 --seed 2026

Exit codes: 0 population reconciled and sample drawn; 1 reconciliation problems found (sample still
shown but marked unreliable); 2 invalid input.
"""
import argparse, csv, json, random, sys
from collections import Counter
from datetime import date, datetime

def parse_date(v):
    v = (v or "").strip()
    for f in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M"):
        try:
            return datetime.strptime(v, f).date()
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(v.replace("Z", "+00:00")).date()
    except ValueError:
        return None

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv"); p.add_argument("--id-col", required=True); p.add_argument("--date-col")
    p.add_argument("--period-start"); p.add_argument("--period-end")
    p.add_argument("--expected-count", type=int, help="count from an independent source, for reconciliation")
    p.add_argument("--size", type=int, required=True); p.add_argument("--seed", type=int, required=True)
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8-sig")))
    except Exception as e:
        print(f"error: cannot read CSV: {e}", file=sys.stderr); return 2
    if not rows or a.id_col not in rows[0] or (a.date_col and a.date_col not in rows[0]):
        print("error: empty CSV or missing id/date column", file=sys.stderr); return 2
    if a.size <= 0:
        print("error: --size must be positive", file=sys.stderr); return 2
    ps = date.fromisoformat(a.period_start) if a.period_start else None
    pe = date.fromisoformat(a.period_end) if a.period_end else None
    issues = []
    ids = [r[a.id_col].strip() for r in rows]
    blank = sum(1 for i in ids if not i)
    dups = [i for i, n in Counter(ids).items() if i and n > 1]
    if blank: issues.append(f"{blank} rows with blank ID")
    if dups: issues.append(f"{len(dups)} duplicate IDs: {dups[:10]}")
    in_period = rows
    if a.date_col:
        bad = [r[a.id_col] for r in rows if parse_date(r[a.date_col]) is None]
        if bad: issues.append(f"{len(bad)} rows with unparseable date: {bad[:10]}")
        outside = [r[a.id_col] for r in rows if (d := parse_date(r[a.date_col])) and ((ps and d < ps) or (pe and d > pe))]
        if outside: issues.append(f"{len(outside)} rows outside the period (excluded from sampling): {outside[:10]}")
        in_period = [r for r in rows if (d := parse_date(r[a.date_col])) and not ((ps and d < ps) or (pe and d > pe))]
    seen, pop = set(), []
    for r in in_period:
        i = r[a.id_col].strip()
        if i and i not in seen:
            seen.add(i); pop.append(r)
    if a.expected_count is not None and a.expected_count != len(pop):
        issues.append(f"population count {len(pop)} does not reconcile to expected {a.expected_count}")
    rng = random.Random(a.seed)
    size = min(a.size, len(pop))
    if a.date_col and pop:
        # spread across months: round-robin over month buckets in shuffled order
        buckets = {}
        for r in pop:
            buckets.setdefault(parse_date(r[a.date_col]).strftime("%Y-%m"), []).append(r)
        for b in buckets.values(): rng.shuffle(b)
        order, months = [], sorted(buckets)
        while len(order) < size:
            for m in months:
                if buckets[m] and len(order) < size:
                    order.append(buckets[m].pop())
        sample = order
    else:
        sample = rng.sample(pop, size)
    res = {"population_rows_in_file": len(rows), "population_in_period_unique": len(pop), "expected_count": a.expected_count,
           "reconciled": not issues, "issues": issues, "seed": a.seed, "requested_size": a.size, "sample_size": len(sample),
           "sample_ids": [r[a.id_col] for r in sample],
           "by_month": dict(Counter(parse_date(r[a.date_col]).strftime("%Y-%m") for r in sample)) if a.date_col else None,
           "note": "Test every selected item; never replace failing or missing items. Record seed and population source."}
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        print(f"Population: {len(rows)} rows in file, {len(pop)} unique in period" + (f", expected {a.expected_count}" if a.expected_count is not None else ""))
        print("Reconciled: " + ("yes" if not issues else "NO"))
        for i in issues: print(f"  - {i}")
        print(f"Sample (seed {a.seed}, {len(sample)} of {len(pop)}): " + ", ".join(res["sample_ids"]))
        if res["by_month"]: print("By month: " + ", ".join(f"{k}: {v}" for k, v in sorted(res["by_month"].items())))
        print(res["note"])
    return 0 if not issues else 1

if __name__ == "__main__":
    sys.exit(main())
