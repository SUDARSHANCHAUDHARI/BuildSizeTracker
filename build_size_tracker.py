#!/usr/bin/env python3
"""
build_size_tracker.py — BuildSizeTracker (SudarshanTechLabs)   [UNVERIFIED — test on your Mac]

Records APK/AAB size per app over time and shows the trend, so size regressions are visible
across releases. Stdlib only.

History: ~/Documents/BuildSizes/history.json

Usage:
  python3 build_size_tracker.py record app-release.aab --app MyApp [--version 1.4.0]
  python3 build_size_tracker.py trend --app MyApp
  python3 build_size_tracker.py --about
"""
import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime, timezone

STORE = Path.home() / "Documents" / "BuildSizes"
HIST = STORE / "history.json"
ABOUT = ("\n  BuildSizeTracker v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def load():
    if not HIST.exists():
        return []
    try:
        data = json.loads(HIST.read_text())
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"cannot read {HIST}: {e} (fix or move it; not overwriting)")
    if not isinstance(data, list):
        sys.exit(f"{HIST} is not a list of records (fix or move it; not overwriting)")
    return [e for e in data if isinstance(e, dict) and {"app", "version", "size", "file", "at"} <= e.keys()]


def save(x):
    STORE.mkdir(parents=True, exist_ok=True)
    tmp = HIST.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(x, indent=2))
    os.replace(tmp, HIST)


def human(n): return f"{n/1024/1024:.2f} MB"


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="BuildSizeTracker — track APK/AAB size trend")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("record"); pr.add_argument("file"); pr.add_argument("--app", required=True); pr.add_argument("--version", default="")
    pt = sub.add_parser("trend"); pt.add_argument("--app", required=True)
    a = ap.parse_args()

    if a.cmd == "record":
        f = Path(a.file)
        if not f.is_file():
            print(f"not found: {f}"); sys.exit(1)
        idx = load()
        idx.append({"app": a.app, "version": a.version, "size": f.stat().st_size,
                    "file": f.name, "at": datetime.now(timezone.utc).isoformat()})
        save(idx)
        print(f"  ✓ recorded {a.app} {a.version or f.name}: {human(f.stat().st_size)}")
        return

    rows = [e for e in load() if e["app"] == a.app]
    if not rows:
        print(f"  no history for {a.app}"); return
    rows.sort(key=lambda e: e["at"])
    print(f"\n  {a.app} — size trend")
    prev = None
    for e in rows:
        delta = ""
        if prev is not None:
            d = e["size"] - prev
            delta = f"  ({'+' if d >= 0 else ''}{d/1024/1024:.2f} MB)"
        print(f"    {e['at'][:10]}  {e['version'] or e['file']:<14} {human(e['size'])}{delta}")
        prev = e["size"]
    print()


if __name__ == "__main__":
    main()
