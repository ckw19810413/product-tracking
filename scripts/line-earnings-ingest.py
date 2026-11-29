#!/usr/bin/env python3
"""
LINE earnings ingest — merge live probe output into the revenue ledger.

Reads `data/line-earnings.json` (written by scripts/line-earnings-probe.py)
and, when the latest probe record is LIVE, merges it into `data/revenue.json`
under a `line_earnings` key (atomic write; all existing ledger keys are
preserved). The raw endpoint payloads are captured verbatim so the field
mapping can be refined after the first real capture (payload shapes were
undocumented while the session was dead).

Run AFTER a successful probe run (probe exit 0).

Exit codes:
  0 = ledger updated (or re-run found it already in sync)
  2 = operational error (missing/malformed inputs)
  3 = latest probe record is not live (session_dead / error) — ledger untouched

Usage:
  python3 scripts/line-earnings-ingest.py [--dry-run]
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROBE_FILE = REPO_ROOT / "data" / "line-earnings.json"
LEDGER = REPO_ROOT / "data" / "revenue.json"

# Case-insensitive leaf-key patterns → summary field names (first match wins
# per pattern; the raw payload is always captured regardless).
FIELD_PATTERNS = {
    "total_revenue": re.compile(r"total.*revenue|revenue.*total", re.I),
    "available_amount": re.compile(r"available|balance", re.I),
    "currency": re.compile(r"^currency$|^cny$|^jpy$|^usd$", re.I),
    "payout_threshold": re.compile(r"threshold|min.*payout", re.I),
    "payout_status": re.compile(r"status", re.I),
    "units_sold": re.compile(r"units|sales_count|quantity", re.I),
    "period": re.compile(r"^period$|^month$|^date$|^from$|^to$", re.I),
}


def walk(node, found: dict, depth=0):
    """Collect leaf scalars whose keys match FIELD_PATTERNS (depth-limited)."""
    if depth > 6 or len(found) >= len(FIELD_PATTERNS):
        return
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, (dict, list)):
                walk(v, found, depth + 1)
            else:
                if v in (None, "", [], {}):
                    continue
                for name, pat in FIELD_PATTERNS.items():
                    if name not in found and pat.search(k):
                        found[name] = v
    elif isinstance(node, list):
        for item in node:
            walk(item, found, depth + 1)


def main() -> int:
    dry_run = "--dry-run" in sys.argv
    if not PROBE_FILE.exists():
        print(f"ERROR: probe output missing: {PROBE_FILE}")
        return 2
    probe = json.loads(PROBE_FILE.read_text(encoding="utf-8"))

    status = str(probe.get("status", "")).lower()
    live = status in ("ok", "live", "success") or (
        status not in ("session_dead", "error")
        and probe.get("endpoints")
        and not probe.get("error")
    )
    if not live:
        print(
            f"SKIP: latest probe record is not live "
            f"(status={status or 'unknown'}; error={probe.get('error')}). "
            "Re-login at http://localhost:6868/line-login.html, re-run the "
            "probe, then re-run ingest."
        )
        return 3

    summary = {}
    for value in probe.get("endpoints", {}).values():
        walk(value, summary)
    entry = {
        "last_probed_at_utc": probe.get("probed_at_utc"),
        "ingested_at_utc": datetime.now(timezone.utc).isoformat(),
        "seller_token": probe.get("seller_token"),
        "probe_status": status,
        "summary": summary or {"note": "raw captured; summary field mapping pending first live payload"},
        "raw": probe.get("endpoints", {}),
    }

    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    ledger["line_earnings"] = entry
    if dry_run:
        print("DRY-RUN: would write line_earnings:")
        print(json.dumps(entry["summary"], ensure_ascii=False, indent=1))
        return 0

    tmp = LEDGER.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(ledger, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tmp.replace(LEDGER)
    print(f"OK: line_earnings ingested ({len(summary)} summary field(s)); "
          f"ledger keys preserved: {len(ledger)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
