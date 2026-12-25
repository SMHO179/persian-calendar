import argparse
import sys

import jdatetime

from . import __version__
from .cli import render_calendar


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        prog="pcal",
        description="Persian calendar for terminal",
    )

    parser.add_argument(
        "-m",
        "--month",
        type=int,
        help="Persian month",
    )

    parser.add_argument(
        "-y",
        "--year",
        type=int,
        help="Persian year",
    )

    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
        help="Show the version and exit",
    )

    args = parser.parse_args()

    today = jdatetime.date.today()

    year = args.year or today.year
    month = args.month or today.month

    if not 1 <= month <= 12:
        parser.error("month must be between 1 and 12")

    render_calendar(year, month)


if __name__ == "__main__":
    main()
