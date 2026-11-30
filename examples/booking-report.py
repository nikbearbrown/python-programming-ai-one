"""Run: python3 booking-report.py bookings.csv"""
import argparse
import csv
import sys
from pathlib import Path

HEADER = ["booking_id", "room", "hours"]


def price_cents(hours):
    """Price one booking; hours is a positive integer."""
    if type(hours) is not int or hours < 1:
        raise ValueError("hours must be a positive integer")
    return 800 * hours - (200 if hours >= 3 else 0)


def read_report(stream):
    """Return accepted (ID, room, cents) rows and diagnostics; no printing."""
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("expected header booking_id,room,hours")
    accepted, diagnostics, seen = [], [], set()
    for fields in reader:
        line = reader.line_num
        if len(fields) != 3:
            diagnostics.append((line, "expected three fields"))
            continue
        booking_id, room, raw_hours = (field.strip() for field in fields)
        if not booking_id or not room:
            diagnostics.append((line, "booking ID and room are required"))
            continue
        if not (raw_hours.isascii() and raw_hours.isdecimal()):
            diagnostics.append((line, "hours must be a positive integer"))
            continue
        try:
            amount = price_cents(int(raw_hours))
        except ValueError:
            diagnostics.append((line, "hours must be a usable positive integer"))
            continue
        if booking_id in seen:
            diagnostics.append((line, f"duplicate ID {booking_id}"))
            continue
        seen.add(booking_id)
        accepted.append((booking_id, room, amount))
    return accepted, diagnostics


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args(argv)
    try:
        with args.input.open(encoding="utf-8", newline="") as file:
            rows, diagnostics = read_report(file)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Cannot make report from {args.input}: {error}", file=sys.stderr)
        return 2
    for line, message in diagnostics:
        print(f"line {line}: {message}", file=sys.stderr)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerows(rows)
    print(f"Total: {sum(cents for _, _, cents in rows)} cents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
