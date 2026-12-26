#!/usr/bin/env python3
"""Kill-criterion pre-check for the LINE sticker growth plan (plan §8).

Kill criterion (playbook §三, 原文): 4 週後銷售 <10 筆 且 短影片觀看 <5k → 重審渠道，轉重 B2B.
Early re-eval trigger (12/04 pre-check): 累計 clip 總觀看 <5,000 → 提前復評.

Inputs (all under product-tracking/):
  data/clip-views.json   — cumulative clip-view ledger: {entries: [{date, tiktok_total, shorts_total, total, source}]}
  data/gumroad-data.json — {date, week, sales_count, total_revenue_cents, products:[...]}
  data/line-earnings.json— probe state; usable LINE sales only when status == "live"

Outputs: reports/kill-precheck-<YYYY-MM-DD>.md (verdict + data table + next actions)

SAFETY: refuses to overwrite an existing output file unless --force is passed.
reports/kill-precheck-2026-12-27.md carries hand-merged sections (measured LINE
share, options table, decision-card cross-refs) that the template would destroy;
regenerate that date only after re-merge, or pass --force deliberately.
Exit codes: 0 = not triggered, 1 = early re-eval / kill triggered, 2 = inconclusive (missing data).

Usage: python3 scripts/kill-precheck.py [--date YYYY-MM-DD]   (default: today, Asia/Taipei)
"""
import json, sys, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LAUNCH_DAY1 = datetime.date(2026, 11, 29)
FULL_KILL_DAY = LAUNCH_DAY1 + datetime.timedelta(days=28)  # 12/27

def load(p):
    try:
        return json.load(open(ROOT / p))
    except FileNotFoundError:
        return None

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=None, help="check date YYYY-MM-DD (default: today)")
    ap.add_argument("--force", action="store_true",
                    help="overwrite an existing report file (default: refuse; briefs may carry hand-merged content)")
    a = ap.parse_args()
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    check_date = datetime.date.fromisoformat(a.date) if a.date else now.date()

    cv = load("data/clip-views.json") or {}
    entries = [e for e in cv.get("entries", []) if isinstance(e, dict)]
    # latest entry with a measured total wins (ledger is cumulative)
    measured = [e for e in entries if isinstance(e.get("total"), (int, float))]
    views = int(measured[-1]["total"]) if measured else None
    views_asof = measured[-1].get("date") if measured else None

    g = load("data/gumroad-data.json") or {}
    gumroad_sales = int(g.get("sales_count") or 0)
    gumroad_rev = float(g.get("total_revenue_cents") or 0) / 100.0
    gumroad_asof = g.get("date") or g.get("week")

    l = load("data/line-earnings.json") or {}
    l_status = l.get("status", "unknown")
    if l_status == "live":
        # live probe carries per-product sales; sum what's present
        ep = l.get("endpoints", {})
        line_sales = sum(int(v.get("total_sales", 0) or 0) for v in ep.values() if isinstance(v, dict))
        line_measured = True
    else:
        line_sales, line_measured = 0, False

    total_sales = line_sales + gumroad_sales
    days_since_launch = (check_date - LAUNCH_DAY1).days
    views_missing = views is None

    # verdict
    if views_missing:
        verdict, code = "INCONCLUSIVE", 2
        headline = "Clip 觀看數未回報 — 無法排除 kill 條件；12/04 前必須回填 data/clip-views.json"
    elif views < 5000:
        if days_since_launch >= 28:
            verdict, code = ("KILL" if total_sales < 10 else "EARLY RE-EVAL"), 1
            headline = ("KILL 觸發：4 週銷售 <10 筆 且 clip 觀看 <5k → 重審渠道，轉重 B2B"
                       if verdict == "KILL" else "提前復評觸發：clip 觀看 <5k")
        else:
            verdict, code = "EARLY RE-EVAL", 1
            headline = f"提前復評觸發：12/04 預檢門檻 <5,000 未達（{views:,} views）→ 提前重審渠道權重"
    else:
        verdict, code = "NOT TRIGGERED", 0
        headline = f"未觸發：clip 觀看 {views:,} ≥ 5,000；持續執行現有計畫"

    line_cell = (f"{line_sales} 筆" if line_measured else f"無法測量（LINE session status: {l_status}）")
    report = f"""# Kill-Criterion Pre-Check — {check_date.isoformat()}

**Verdict:** **{verdict}** — {headline}

- Check date: {check_date.isoformat()}（launch Day-1 = {LAUNCH_DAY1.isoformat()}，第 {days_since_launch + 1} 天）
- Full kill check date (Day-28): {FULL_KILL_DAY.isoformat()}
- Kill criterion: 4 週銷售 <10 筆 **且** clip 觀看 <5,000 → 重審渠道、轉重 B2B
- Pre-check trigger (12/04): 累計 clip 觀看 <5,000 → 提前復評

## Data table

| 指標 | 數值 | 來源 |
|---|---|---|
| 累計 clip 觀看 | {'未測量（null）' if views_missing else f'{views:,}'}{f" as of {views_asof}" if not views_missing else ''} | data/clip-views.json |
| Gumroad 銷售 | {gumroad_sales} 筆 / ${gumroad_rev:,.2f}{f"（as of {gumroad_asof}）" if gumroad_asof else ''} | data/gumroad-data.json |
| LINE 銷售 | {line_cell} | data/line-earnings.json（{l_status}） |
| 總銷售 | {total_sales if not views_missing else '—'} 筆 | 加總 |
| 距 4 週全檢 | {days_since_launch} / 28 天 | launch 11/29 |

## Next actions

"""
    actions = []
    if views_missing:
        actions.append("- [ ] 用戶：回報 Day-1/Day-2（clips 01–08）TikTok/Shorts 累計觀看 → 寫入 data/clip-views.json（source: user-reported）")
    if verdict in ("EARLY RE-EVAL", "KILL"):
        actions.append("- [ ] 重審渠道：提高 B2B 權重（b2b-cny-proposal.md 12/12 硬期限不變），clip 產線改投 12CM 企業贊助方向")
    if not line_measured:
        actions.append("- [ ] LINE 數據缺口：session " + l_status + " → 重登 http://localhost:6868/line-login.html 後跑 probe + ingest")
    if verdict == "NOT TRIGGERED":
        actions.append("- [ ] 維持現有計畫：12/12 CNY 提案、12/10 跨年包、12/06 B2B chase 不變")
    report += "\n".join(actions) + "\n\nBuilt by @slashman413 · [Kofi](https://ko-fi.com/ytstories0413)\n"

    out = ROOT / "reports" / f"kill-precheck-{check_date.isoformat()}.md"
    if out.exists() and not a.force:
        print(f"REFUSING to overwrite existing {out.name}: hand-merged content risk. "
              f"Re-merge rich sections first, or re-run with --force deliberately.", file=sys.stderr)
        sys.exit(2)
    out.write_text(report)
    print(f"{verdict}: {out} (exit {code})")
    sys.exit(code)

if __name__ == "__main__":
    main()
