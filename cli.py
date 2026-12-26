from __future__ import annotations
import argparse
import sys
import pandas as pd
from arabdata.arabic import normalize_arabic
from arabdata.profiler import DataProfiler

def main() -> None:
    parser = argparse.ArgumentParser(prog="arabdata", description="Arabic dataset quality toolkit")
    sub = parser.add_subparsers(dest="command", required=True)
    profile = sub.add_parser("profile", help="Profile a CSV and export a report")
    profile.add_argument("csv")
    profile.add_argument("--out", default="arabdata-report.html")
    profile.add_argument("--json", dest="json_out")
    normalize = sub.add_parser("normalize", help="Normalize Arabic text")
    normalize.add_argument("text")
    args = parser.parse_args()
    if args.command == "normalize":
        print(normalize_arabic(args.text))
        return
    try:
        report = DataProfiler(pd.read_csv(args.csv)).profile()
        report.to_html(args.out)
        if args.json_out:
            report.to_json(args.json_out)
        print(f"Profiled {report.rows} rows x {report.columns} columns")
        print(f"HTML report: {args.out}")
    except (OSError, ValueError, pd.errors.ParserError) as exc:
        print(f"arabdata: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc

if __name__ == "__main__":
    main()
