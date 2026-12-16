#!/usr/bin/env python3
"""Is this scheduled run still useful? First step of every recipe. Standard library only.

  in_window.py --days mon,thu --after 14:30 --before 15:45 [--tz Europe/Paris]

Prints "run" (exit 0) or "skip: <why>" (exit 3). Bad input: exit 2. The window is [after, before) on
one of the days. Time is the computer's local time unless --tz is given.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, time

DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


def parse_days(value: str) -> set[int]:
    names = [d.strip().lower()[:3] for d in value.split(",")]
    if not all(n in DAYS for n in names):
        raise argparse.ArgumentTypeError(f"days: a comma list of {', '.join(DAYS)}")
    return {DAYS.index(n) for n in names}


def parse_time(value: str) -> time:
    try:
        return datetime.strptime(value, "%H:%M").time()
    except ValueError:
        raise argparse.ArgumentTypeError("time must be HH:MM") from None


def current(tz: str | None) -> datetime:
    if not tz:
        return datetime.now()
    from zoneinfo import ZoneInfo
    return datetime.now(ZoneInfo(tz))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=parse_days, default=set(range(7)))
    ap.add_argument("--after", type=parse_time, default=time(0, 0))
    ap.add_argument("--before", type=parse_time, help="the moment the result stops being useful")
    ap.add_argument("--tz", help="IANA zone name")
    ap.add_argument("--now", type=datetime.fromisoformat, help="test time, YYYY-MM-DDTHH:MM")
    args = ap.parse_args(argv)
    if args.before and args.before <= args.after:
        ap.error("--before must be later than --after on the same day")
    try:
        now = args.now or current(args.tz)
    except (ImportError, LookupError, ValueError, OSError):
        ap.error(f"unknown time zone {args.tz!r} (on Windows: pip install tzdata, or leave --tz out)")
    if now.weekday() not in args.days:
        print(f"skip: {DAYS[now.weekday()]} {now:%H:%M} is not a run day")
        return 3
    if now.time() < args.after:
        print(f"skip: {now:%H:%M} is before {args.after:%H:%M}; a late run from an earlier day")
        return 3
    if args.before and now.time() >= args.before:
        print(f"skip: {now:%H:%M} is too late, the moment passed at {args.before:%H:%M}")
        return 3
    print("run")
    return 0


if __name__ == "__main__":
    sys.exit(main())
