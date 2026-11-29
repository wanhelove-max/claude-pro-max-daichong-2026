#!/usr/bin/env python3
"""CLI entrypoint for Claude Pro / Max / Claude Code environment & cost doctor."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from claude_env_doctor.core import diagnose_environment, format_markdown


def main() -> int:
    parser = argparse.ArgumentParser(description="Claude Pro/Max/Claude Code local risk & cost doctor.")
    parser.add_argument("--daily-hours", type=float, default=3.0, help="Daily Claude Code coding hours (default: 3.0)")
    parser.add_argument("--usd-cny", type=float, default=7.25, help="USD/CNY exchange rate")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    res = diagnose_environment(daily_hours=args.daily_hours, usd_cny=args.usd_cny)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
