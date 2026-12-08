#!/usr/bin/env python3
"""Business Days Calculator - count working days and add business days.

Skips Saturdays and Sundays by default, and optionally skips a list of
holidays given as YYYY-MM-DD dates.

Examples:
    python3 business_days_calculator.py count 2026-12-01 2026-12-31
    python3 business_days_calculator.py add 2026-12-07 10
    python3 business_days_calculator.py count 2026-12-01 2026-12-31 --holidays 2026-12-25
"""

import argparse
import sys
from datetime import date, datetime, timedelta

DATE_FORMATS = ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y")


def parse_date(text):
    if text.strip().lower() == "today":
        return date.today()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Could not parse date '{text}'. Use YYYY-MM-DD.")


def is_business_day(day, holidays=frozenset()):
    """True for Mon-Fri days that are not in the holiday set."""
    return day.weekday() < 5 and day not in holidays


def count_business_days(start, end, holidays=frozenset()):
    """Count business days from start to end inclusive."""
    if end < start:
        start, end = end, start
    total = 0
    day = start
    while day <= end:
        if is_business_day(day, holidays):
            total += 1
        day += timedelta(days=1)
    return total


def add_business_days(start, days, holidays=frozenset()):
    """Return the date `days` business days after `start`."""
    if days < 0:
        raise ValueError("Days must be 0 or more.")
    day = start
    remaining = days
    while remaining > 0:
        day += timedelta(days=1)
        if is_business_day(day, holidays):
            remaining -= 1
    return day


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count working days and add business days.")
    sub = parser.add_subparsers(dest="command", required=True)

    count_p = sub.add_parser("count", help="Count business days between two dates")
    count_p.add_argument("start", help="Start date (YYYY-MM-DD)")
    count_p.add_argument("end", help="End date (YYYY-MM-DD)")
    count_p.add_argument("--holidays", nargs="*", default=[], help="Holiday dates YYYY-MM-DD")

    add_p = sub.add_parser("add", help="Find the date N business days after a date")
    add_p.add_argument("start", help="Start date (YYYY-MM-DD)")
    add_p.add_argument("days", type=int, help="Number of business days to add")
    add_p.add_argument("--holidays", nargs="*", default=[], help="Holiday dates YYYY-MM-DD")

    args = parser.parse_args(argv)
    try:
        holidays = {parse_date(h) for h in args.holidays}
        start = parse_date(args.start)
        if args.command == "count":
            end = parse_date(args.end)
            total_days = (end - start).days + 1
            business = count_business_days(start, end, holidays)
            print(f"\n{start} to {end}")
            print(f"Calendar days: {total_days}")
            print(f"Business days: {business}")
            print(f"Weekend/holiday days: {total_days - business}\n")
        else:
            result = add_business_days(start, args.days, holidays)
            print(f"\n{args.days} business day(s) after {start} ({start.strftime('%A')})")
            print(f"= {result} ({result.strftime('%A')})\n")
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
