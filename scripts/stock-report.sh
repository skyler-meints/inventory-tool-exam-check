#!/bin/bash
# stock-report.sh FILE [THRESHOLD]: print the reorder report for a stock file.
# THRESHOLD defaults to 5.
# Exit codes: 0 report printed, 2 no file given, 3 file not found.
set -euo pipefail
if [ "$#" -lt 1 ]; then
  echo "usage: stock-report.sh FILE [THRESHOLD]" >&2
  exit 2
fi
if [ ! -f "$1" ]; then
  echo "stock-report: file not found: $1" >&2
  exit 3
fi
python3 -m inventory "$1" "${2:-5}"
