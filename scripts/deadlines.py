#!/usr/bin/env python3
"""Compliance deadline calculator.

Computes statutory/regulatory deadlines from a trigger time. Plugin-authored.

Usage:
  python3 deadlines.py --event gdpr-breach --start 2026-12-08T09:30 --tz Europe/Oslo
  python3 deadlines.py --event all --start 2026-12-08T09:30 --tz Europe/Oslo --json
  python3 deadlines.py --list

Exit codes: 0 ok, 2 invalid input.
Business days are Monday-Friday; public holidays are NOT excluded - check local holidays.
Deadlines are computed, not legal advice: confirm the trigger (awareness, discovery, receipt) and any
contractual or national-law variations before relying on them.
"""
import argparse, calendar, json, sys
from datetime import datetime, timedelta, timezone
try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

def add_months(dt, n):
    m = dt.month - 1 + n
    y, m = dt.year + m // 12, m % 12 + 1
    d = min(dt.day, calendar.monthrange(y, m)[1])
    return dt.replace(year=y, month=m, day=d)

def add_business_days(dt, n):
    d = dt
    while n > 0:
        d += timedelta(days=1)
        if d.weekday() < 5:
            n -= 1
    return d

# event -> list of (label, function(start)->datetime, basis)
EVENTS = {
 "gdpr-breach": [
   ("Notify supervisory authority (where feasible)", lambda s: (s.astimezone(timezone.utc) + timedelta(hours=72)).astimezone(s.tzinfo), "GDPR Art. 33(1): 72 hours after becoming aware"),
   ("Processor -> controller", None, "GDPR Art. 33(2): without undue delay (no fixed hours; check DPA)"),
   ("Data subjects (if high risk)", None, "GDPR Art. 34: without undue delay")],
 "gdpr-dsar": [
   ("Respond", lambda s: add_months(s, 1), "GDPR Art. 12(3): one month of receipt"),
   ("Latest with extension (notify within first month)", lambda s: add_months(s, 3), "GDPR Art. 12(3): extendable by two further months")],
 "hipaa-breach": [
   ("Notify individuals (outer limit)", lambda s: s + timedelta(days=60), "45 CFR 164.404: no later than 60 calendar days after discovery"),
   ("HHS if 500+ (same time as individuals)", lambda s: s + timedelta(days=60), "45 CFR 164.408(b)"),
   ("Media if 500+ residents of a state", lambda s: s + timedelta(days=60), "45 CFR 164.406"),
   ("HHS if fewer than 500 (annual log)", lambda s: datetime(s.year, 12, 31, 23, 59, tzinfo=s.tzinfo) + timedelta(days=60), "45 CFR 164.408(c): within 60 days after the end of the calendar year of discovery")],
 "hipaa-ba-breach": [
   ("Business associate -> covered entity (outer limit)", lambda s: s + timedelta(days=60), "45 CFR 164.410: no later than 60 days after discovery; BAA may be shorter")],
 "hipaa-access": [
   ("Respond", lambda s: s + timedelta(days=30), "45 CFR 164.524(b)(2): 30 days"),
   ("Latest with one extension", lambda s: s + timedelta(days=60), "One 30-day extension with written notice")],
 "ca-breach": [
   ("Notify California residents", lambda s: s + timedelta(days=30), "Cal. Civ. Code 1798.82 (SB 446): 30 calendar days of discovery/notification"),
   ("Attorney General sample notice if 500+ residents", lambda s: s + timedelta(days=45), "15 calendar days after resident notice (computed from the 30-day outer limit)")],
 "ccpa-request": [
   ("Confirm receipt", lambda s: add_business_days(s, 10), "11 CCR 7021(a): 10 business days"),
   ("Respond to know/delete/correct", lambda s: s + timedelta(days=45), "Cal. Civ. Code 1798.130: 45 calendar days"),
   ("Latest with extension", lambda s: s + timedelta(days=90), "One 45-day extension with notice")],
 "ccpa-optout": [
   ("Comply with opt-out of sale/sharing or limit", lambda s: add_business_days(s, 15), "11 CCR 7026(f)/7027: no later than 15 business days")],
 "ai-act-serious-incident": [
   ("Report (general)", lambda s: s + timedelta(days=15), "EU AI Act Art. 73(2): immediately, and not later than 15 days after awareness"),
   ("Report (death)", lambda s: s + timedelta(days=10), "Art. 73(4): not later than 10 days"),
   ("Report (widespread infringement or critical infrastructure)", lambda s: s + timedelta(days=2), "Art. 73(3): not later than 2 days")],
}

def parse(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--event", help="event key or 'all'")
    p.add_argument("--start", help="trigger time, ISO 8601 (e.g. 2026-12-08T09:30)")
    p.add_argument("--tz", default="UTC", help="IANA time zone for --start if it has no offset")
    p.add_argument("--json", action="store_true")
    p.add_argument("--list", action="store_true")
    return p.parse_args(argv)

def main(argv=None):
    a = parse(argv if argv is not None else sys.argv[1:])
    if a.list:
        for k, v in EVENTS.items():
            print(k + ": " + "; ".join(x[0] for x in v))
        return 0
    if not a.event or not a.start:
        print("error: --event and --start are required (or use --list)", file=sys.stderr); return 2
    keys = list(EVENTS) if a.event == "all" else [a.event]
    if any(k not in EVENTS for k in keys):
        print(f"error: unknown event {a.event!r}; use --list", file=sys.stderr); return 2
    try:
        s = datetime.fromisoformat(a.start)
        if s.tzinfo is None:
            if ZoneInfo is None:
                print("error: zoneinfo unavailable; give an offset in --start", file=sys.stderr); return 2
            s = s.replace(tzinfo=ZoneInfo(a.tz))
    except Exception as e:
        print(f"error: invalid --start or --tz: {e}", file=sys.stderr); return 2
    out = []
    for k in keys:
        for label, fn, basis in EVENTS[k]:
            out.append({"event": k, "deadline": label, "due": fn(s).isoformat(timespec="minutes") if fn else None, "basis": basis})
    if a.json:
        print(json.dumps({"start": s.isoformat(timespec="minutes"), "deadlines": out}, indent=1))
    else:
        print(f"Trigger: {s.isoformat(timespec='minutes')}")
        for o in out:
            print(f"- [{o['event']}] {o['deadline']}: {o['due'] or 'no fixed deadline'}  ({o['basis']})")
        print("Business days exclude weekends only; check public holidays and contract terms.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
