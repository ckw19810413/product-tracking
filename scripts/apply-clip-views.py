#!/usr/bin/env python3
"""Apply user-reported cumulative clip views to data/clip-views.json and re-issue verdict.

Usage (from repo root):
  python3 scripts/apply-clip-views.py 5830 [--tiktok N] [--shorts N] [--date YYYY-MM-DD]
                                          [--source TEXT] [--note TEXT]
                                          [--check-date YYYY-MM-DD]
                                          [--no-commit] [--no-precheck] [--dry-run]

Behavior:
  1. Append a new entry {date, total, source: user-reported, ...} to data/clip-views.json
     (keeps history; kill-precheck reads the latest measured entry, so appending is safe).
  2. Commit + push data/clip-views.json (plain push, never force) unless --no-commit.
  3. Run scripts/kill-precheck.py --date <check-date> (default 2026-12-04, the pre-check
     date on record) and print its verdict line.
  Exit code: 0 = verdict NOT TRIGGERED (or --dry-run), 1 = triggered / inconclusive.
"""
import argparse
import datetime
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CV = ROOT / "data" / "clip-views.json"
TZ_TAIPEI = datetime.timezone(datetime.timedelta(hours=8))


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[git] {' '.join(args)} failed:\n{r.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("total", type=int, help="cumulative clip views across TikTok + Shorts")
    ap.add_argument("--tiktok", type=int, default=None, help="TikTok component (optional, recorded)")
    ap.add_argument("--shorts", type=int, default=None, help="Shorts component (optional, recorded)")
    ap.add_argument("--date", default=None, help="entry date YYYY-MM-DD (default: today Asia/Taipei)")
    ap.add_argument("--source", default="user-reported", help="source annotation stored on the entry")
    ap.add_argument("--note", default=None, help="optional free-text note stored on the entry")
    ap.add_argument("--check-date", default="2026-12-04",
                   help="date passed to kill-precheck.py (default: the pre-check date on record)")
    ap.add_argument("--no-commit", action="store_true", help="skip git commit/push")
    ap.add_argument("--no-precheck", action="store_true", help="skip running kill-precheck.py")
    ap.add_argument("--dry-run", action="store_true", help="print the entry + planned actions, change nothing")
    a = ap.parse_args()

    if a.total < 0:
        print("error: total must be >= 0", file=sys.stderr)
        sys.exit(2)

    entry_date = a.date or datetime.datetime.now(TZ_TAIPEI).date().isoformat()
    entry = {
        "date": entry_date,
        "tiktok_total": a.tiktok,
        "shorts_total": a.shorts,
        "total": a.total,
        "source": a.source,
    }
    if a.note:
        entry["note"] = a.note

    print(f"entry to append: {json.dumps(entry, ensure_ascii=False)}")
    if a.dry_run:
        print("[dry-run] no changes written; kill-precheck not run")
        print(f"[dry-run] would: append entry -> data/clip-views.json"
              + ("" if a.no_commit else " -> git add/commit/push")
              + f" -> kill-precheck.py --date {a.check_date}")
        sys.exit(0)

    doc = json.loads(CV.read_text())
    entries = doc.setdefault("entries", [])
    entries.append(entry)
    CV.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    print(f"wrote data/clip-views.json ({len(entries)} entries)")

    if not a.no_commit:
        git("add", "data/clip-views.json")
        git("commit", "-m",
            f"clip-views: user-reported total {a.total:,} as of {entry_date} ({a.source})")
        git("push")
        print("committed + pushed data/clip-views.json")
    else:
        print("[skip] git commit/push (--no-commit)")

    if a.no_precheck:
        print("[skip] kill-precheck (--no-precheck)")
        sys.exit(0)

    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "kill-precheck.py"),
                        "--date", a.check_date], cwd=ROOT)
    verdict = {0: "NOT TRIGGERED", 1: "TRIGGERED (EARLY RE-EVAL / KILL)", 2: "INCONCLUSIVE"}.get(
        r.returncode, f"exit {r.returncode}")
    print(f"kill-precheck verdict: {verdict} (exit {r.returncode})")
    sys.exit(0 if r.returncode == 0 else 1)


if __name__ == "__main__":
    main()
