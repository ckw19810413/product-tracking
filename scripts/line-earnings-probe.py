#!/usr/bin/env python3
"""
LINE Creators Market — earnings/sales API probe (cookie-only, no browser).

Probes the payment_request endpoint family in the documented order
(see research/line-earnings-api.md), strips the JSONP guard, and writes
parsed payloads to data/line-earnings.json for the daily sweep.

Auth: reads session cookies from ~/.priv/line_creators_cookies.json
(re-login at http://localhost:6868/line-login.html refreshes them).

Exit codes:
  0 = session live (or liveness inconclusive with at least one payload
       captured — v2 404s on the payout-history family are recorded as
       "not_available = no payout data yet", not errors, and transient
       HTTP 500s from the v2 backend do not block the run)
  2 = operational error (missing cookie file, network failure, bad JSON)
  3 = session dead — authoritative liveness check on the v1 payment_request
       endpoint returned the LINE login page (HTML). The v2 endpoints are
       NOT used for liveness: they intermittently 500 while the session is
       alive, so a v2 failure alone must never trigger this. Re-login at
       http://localhost:6868/line-login.html when this fires.

Usage:
  python3 scripts/line-earnings-probe.py [--max-pages N]
"""
import json
import re
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

COOKIE_FILE = Path(os.environ.get("LINE_COOKIES", str(Path.home() / ".priv" / "line_creators_cookies.json")))
SELLER_TOKEN = os.environ.get("LINE_SELLER_TOKEN", "W92XqLPqBOQfJ2Ro")
BASE = f"https://creator.line.me/my/{SELLER_TOKEN}"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36")
REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT = REPO_ROOT / "data" / "line-earnings.json"
JSONP_GUARD = ")]}',\n"  # 6 chars; always first bytes of LINE API responses


def load_cookies():
    if not COOKIE_FILE.exists():
        raise FileNotFoundError(f"cookie file missing: {COOKIE_FILE}")
    cookies = json.loads(COOKIE_FILE.read_text(encoding="utf-8"))
    if isinstance(cookies, dict):
        cookies = cookies.get("cookies", [])
    cookie_header = " ; ".join(f"{c['name']}={c['value']}" for c in cookies)
    if not cookie_header.strip():
        raise ValueError("cookie file contains no cookies")
    mtime = datetime.fromtimestamp(COOKIE_FILE.stat().st_mtime, tz=timezone.utc)
    return cookie_header, len(cookies), mtime


def strip_jsonp(text: str) -> str:
    if text.startswith(JSONP_GUARD):
        return text[len(JSONP_GUARD):]
    return text


def is_session_dead(body: str, content_type: str) -> bool:
    """Expired-session signature: the LINE login page served as HTML.
    A transient HTTP 500 with a bare `{"error":"Internal server error"}` JSON
    is NOT a dead session — it is a backend hiccup. Only an HTML login-page
    body means the cookie is expired."""
    low = body.strip().lower()
    if "text/html" in (content_type or "").lower() or low.startswith("<!doctype") or low.startswith("<html"):
        return True
    return False


def _looks_like_login_page(body: str) -> bool:
    """Login-form signature for HTML bodies. Unlike is_session_dead() this is
    safe for pages that are legitimately HTML on a live session (e.g. the
    server-rendered /payment_request/ page)."""
    low = (body or "").lower()
    return "<form" in low and ("password" in low or "login" in low)


def fetch(url: str, cookie_header: str, timeout: int = 20):
    """Returns (code, ctype, body). Non-2xx responses propagate as urllib
    HTTPError with a `.body` attribute attached. The caller decides whether a
    404/500 means "session dead" (gated on liveness_check) or just "no payout
    data yet / transient server hiccup"."""
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Referer": "https://creator.line.me/",
        "Cookie": cookie_header,
        "Accept": "application/json, text/plain, */*",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, resp.headers.get("Content-Type", ""), body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        e.body = body
        raise


def parse_body(body: str):
    return json.loads(strip_jsonp(body))


def probe_history(url_base: str, cookie_header: str, max_pages: int):
    """Follow page=1..N until an empty page arrives.

    Returns a status dict: {"state": "ok", "rows": [...]} on success, or
    {"state": "not_available", "http": code, "rows": []} when the endpoint
    404s/500s or serves a session-dead body. On this seller the payout-history
    endpoints have simply not been enabled yet (all sales = 0), so a 404 is
    the expected "no data yet" case, not an error."""
    rows = []
    for page in range(1, max_pages + 1):
        sep = "?" if "page=" not in url_base and page == 1 else "&"
        try:
            code, ctype, body = fetch(f"{url_base}{sep}page={page}", cookie_header)
        except urllib.error.HTTPError as e:
            if e.code in (404, 500):
                return {"state": "not_available", "http": e.code, "rows": []}
            raise
        if is_session_dead(body, ctype):
            return {"state": "not_available", "http": code, "rows": []}
        data = parse_body(body)
        # Accept either a bare list or {"items": [...]} / {"data": [...]} shapes.
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            items = data.get("items") or data.get("data") or data.get("rows") or []
        else:
            items = []
        rows.extend(items)
        if len(items) == 0:
            break
    return {"state": "ok", "rows": rows}


def probe_revenue_share_page(cookie_header: str):
    """Scrape the server-rendered /payment_request/ page for revenue-share figures.

    The v2 payout-history endpoints 404 on this seller until a payout request
    exists, but the page itself server-renders the current sale period's
    revenue share (verified 2026-12-26: Nov 2026 share JPY 738, tax JPY 150,
    payout-request threshold JPY 1,000). Pure urllib + cookie header, no
    browser. Additive endpoint entry: never affects the liveness/status
    contract or kill-precheck's sales-count input."""
    url = f"{BASE}/payment_request/"
    try:
        code, ctype, body = fetch(url, cookie_header)
    except urllib.error.HTTPError as e:
        if _looks_like_login_page(getattr(e, "body", "") or ""):
            return {"url": url, "state": "session_dead", "http": e.code}
        return {"url": url, "state": "error", "http": e.code,
                "note": f"page fetch failed: {e.reason}"}
    except Exception as e:  # defensive: never abort the whole sweep
        return {"url": url, "state": "error", "note": f"{type(e).__name__}: {e}"}

    # The page server-renders labels and values in separate table cells; strip
    # tags so label/value pairs become whitespace-adjacent (mirrors innerText).
    text = re.sub(r"<[^>]+>", " ", body)

    def num(pat):
        m = re.search(pat, text)
        return int(m.group(1).replace(",", "")) if m else None

    period = re.search(r'Sale Period\s*([0-9]{4}\.[0-9.]+\s*-\s*[0-9.]+)', text)
    share = num(r'Revenue Share\s*JPY(?:&nbsp;?)?\s*([\d,]+)')
    tax = num(r'Withholding Tax\s*(?:\([^)]*\))?\s*JPY(?:&nbsp;?)?\s*([\d,]+)')
    threshold = num(r'exceeds JPY(?:&nbsp;?)?\s*([\d,]+)')
    if share is None:
        # This page is legitimately HTML on a live session (unlike the JSON
        # API endpoints), so is_session_dead() must not be applied here;
        # detect an expired session by login-form markers instead.
        if _looks_like_login_page(body):
            return {"url": url, "state": "session_dead", "http": code,
                    "note": "login form served — re-login at http://localhost:6868/line-login.html"}
        return {"url": url, "state": "not_present", "http": code,
                "note": "page rendered but no revenue-share block (no sale period yet?)"}
    return {
        "url": url,
        "state": "measured",
        "sale_period": period.group(1).strip() if period else None,
        "revenue_share_jpy": share,
        "withholding_tax_jpy": tax,
        "payment_request_threshold_jpy": threshold,
        "note": ("server-rendered page; each sale period closes ~10th of the "
                 "following month; payout request only once a period's share "
                 "exceeds the threshold"),
    }


def liveness_check(cookie_header: str):
    """Authoritative session liveness: hit the v1 payment_request endpoint.
    A live session answers with JSON (possibly JSONP-guarded); a dead
    session serves the LINE login page as HTML at HTTP 200.

    Returns True (live), False (dead — login-page HTML), or None
    (inconclusive: 404/500 backend hiccup or network failure). The v2
    endpoints are deliberately NOT used for liveness: they intermittently
    500 while the session is perfectly alive, so a v2 failure alone must
    never trigger the "session dead" exit path."""
    url = f"{BASE}/api/payment_request"
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Referer": "https://creator.line.me/",
        "Cookie": cookie_header,
        "Accept": "application/json, text/plain, */*",
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            if resp.status == 200:
                return not is_session_dead(body, resp.headers.get("Content-Type", ""))
            return None
    except urllib.error.HTTPError:
        return None
    except Exception:
        return None


def main():
    max_pages = 5
    if "--max-pages" in sys.argv:
        max_pages = int(sys.argv[sys.argv.index("--max-pages") + 1])

    record = {
        "probed_at_utc": datetime.now(timezone.utc).isoformat(),
        "seller_token": SELLER_TOKEN,
        "cookie_file_mtime_utc": None,
        "cookie_count": None,
        "status": "error",
        "endpoints": {},
    }

    try:
        cookie_header, n_cookies, mtime = load_cookies()
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as e:
        record["status"] = "error"
        record["error"] = f"cookie load failed: {e}"
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[line-earnings] {record['error']}")
        return 2

    record["cookie_count"] = n_cookies
    record["cookie_file_mtime_utc"] = mtime.isoformat()
    age_h = (datetime.now(timezone.utc) - mtime).total_seconds() / 3600
    record["cookie_age_hours"] = round(age_h, 2)

    # Documented probe order: v2 seller → v2 payment_request →
    # revenue_share_history → requested_history → v1 payment_request.
    #
    # Per-endpoint failures (transient 500s, 404s = "no payout data yet")
    # are recorded and do NOT abort the run; final status is decided by the
    # independent liveness check plus the v1 endpoint result.
    endpoints = [
        ("seller", f"{BASE}/api/v2/seller", "single"),
        ("payment_request", f"{BASE}/api/v2/payment_request", "single"),
        ("revenue_share_history", f"{BASE}/api/v2/payment_request/revenue_share_history", "paged"),
        ("requested_history", f"{BASE}/api/v2/payment_request/requested_history", "paged"),
        ("v1_payment_request", f"{BASE}/api/payment_request", "single"),
    ]

    alive = liveness_check(cookie_header)
    record["session_alive"] = alive

    for name, url, kind in endpoints:
        time.sleep(1)
        try:
            if kind == "paged":
                res = probe_history(url, cookie_header, max_pages)
                entry = {
                    "url": url,
                    "state": res["state"],
                    "row_count": len(res["rows"]),
                    "rows": res["rows"],
                }
                if res["state"] == "not_available":
                    entry["http"] = res.get("http")
                    entry["note"] = "404/500 or dead-body = no payout data yet for this seller"
                record["endpoints"][name] = entry
            else:
                try:
                    code, ctype, body = fetch(url, cookie_header)
                except urllib.error.HTTPError as e:
                    body = getattr(e, "body", "") or ""
                    if alive is False and is_session_dead(body, ""):
                        record["endpoints"][name] = {
                            "url": url, "state": "session_dead", "http": e.code,
                        }
                    elif e.code == 404:
                        record["endpoints"][name] = {
                            "url": url, "state": "not_available", "http": 404,
                            "note": "404 = no payout data yet for this seller",
                        }
                    else:
                        note = ("endpoint hiccup this run; retry next sweep"
                                if alive is not False
                                else "endpoint error on a dead session; re-login required")
                        record["endpoints"][name] = {
                            "url": url, "state": "transient_error", "http": e.code,
                            "note": note,
                        }
                    continue
                entry = {"url": url, "http": code}
                if is_session_dead(body, ctype):
                    if alive is False:
                        entry["state"] = "session_dead"
                    else:
                        entry["state"] = "transient_error"
                        entry["note"] = "endpoint served HTML/internal-error body but v1 liveness check passed; retry next sweep"
                    record["endpoints"][name] = entry
                    continue
                entry["state"] = "ok"
                entry["payload"] = parse_body(body)
                record["endpoints"][name] = entry
        except urllib.error.HTTPError as e:
            record["endpoints"][name] = {
                "url": url, "state": "error", "http": e.code,
                "note": f"unexpected HTTP error: {e.reason}",
            }
        except (urllib.error.URLError, json.JSONDecodeError, ValueError) as e:
            record["endpoints"][name] = {
                "url": url, "state": "error",
                "note": f"{type(e).__name__}: {e}",
            }
        except Exception as e:  # defensive: never abort the whole sweep
            record["endpoints"][name] = {
                "url": url, "state": "error",
                "note": f"unhandled {type(e).__name__}: {e}",
            }

    # Additive: server-rendered revenue-share page. The v2 payout-history
    # family 404s until a payout request exists, but the page carries the
    # measured per-period revenue share; recorded as its own endpoint entry
    # so kill-precheck's status/sales-count contract stays untouched.
    try:
        record["endpoints"]["revenue_share_page"] = probe_revenue_share_page(cookie_header)
    except Exception as e:  # defensive
        record["endpoints"]["revenue_share_page"] = {
            "state": "error", "note": f"unhandled {type(e).__name__}: {e}",
        }

    # Decide the run status from the independent liveness check.
    if alive is False:
        record["status"] = "session_dead"
        record["error"] = "liveness check failed — re-login at http://localhost:6868/line-login.html"
        print("[line-earnings] session dead (liveness check)")
        rc = 3
    elif alive is None:
        # Inconclusive: treat as ok-if-data-was-captured, else error.
        got_payload = any(
            e.get("state") == "ok" for e in record["endpoints"].values()
        )
        record["status"] = "ok" if got_payload else "error"
        record["error"] = "liveness check inconclusive (network)"
        print(f"[line-earnings] liveness inconclusive; status={record['status']}")
        rc = 0 if got_payload else 2
    else:
        record["status"] = "ok"
        print("[line-earnings] session live")
        rc = 0

    # Keep prior good payloads when this run is session-dead/error, so the
    # sweep still has the last-known data to diff against.
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if OUTPUT.exists() and record["status"] != "ok":
        try:
            prev = json.loads(OUTPUT.read_text(encoding="utf-8"))
            if prev.get("status") == "ok":
                record["previous_ok_probed_at_utc"] = prev.get("probed_at_utc")
                record["previous_endpoints"] = prev.get("endpoints", {})
        except (json.JSONDecodeError, OSError):
            pass
    OUTPUT.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[line-earnings] status={record['status']} → {OUTPUT}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
