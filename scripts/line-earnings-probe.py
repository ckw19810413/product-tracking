#!/usr/bin/env python3
"""
LINE Creators Market — earnings/sales API probe (cookie-only, no browser).

Probes the payment_request endpoint family in the documented order
(see research/line-earnings-api.md), strips the JSONP guard, and writes
parsed payloads to data/line-earnings.json for the daily sweep.

Auth: reads session cookies from ~/.priv/line_creators_cookies.json
(re-login at http://localhost:6868/line-login.html refreshes them).

Exit codes:
  0 = session live, payloads captured (or empty-but-valid history)
  2 = operational error (missing cookie file, network failure, bad JSON)
  3 = session dead (cookie expired — re-login required)

Usage:
  python3 scripts/line-earnings-probe.py [--max-pages N]
"""
import json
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
    """Expired-session signature: v1 paths serve the LINE login page HTML
    at HTTP 200; v2 paths 404/500 with a bare internal-error JSON."""
    low = body.strip().lower()
    if "text/html" in (content_type or "").lower() or low.startswith("<!doctype") or low.startswith("<html"):
        return True
    try:
        obj = json.loads(strip_jsonp(body))
        if isinstance(obj, dict) and obj.get("error") == "Internal server error":
            return True
        return False
    except (json.JSONDecodeError, ValueError):
        return False  # non-JSON but not HTML → caller handles


def fetch(url: str, cookie_header: str, timeout: int = 20):
    """Returns (code, ctype, body); raises SessionDead on session-dead HTTP
    signatures (v2 paths 404/500 with the bare internal-error JSON, or any
    HTML login-page body). Other HTTP errors propagate as urllib HTTPError."""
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
        if e.code in (401, 403, 404, 500) and is_session_dead(body, ""):
            raise SessionDead(f"{url}: HTTP {e.code} session-dead variant")
        e.body = body
        raise


def parse_body(body: str):
    return json.loads(strip_jsonp(body))


def probe_history(url_base: str, cookie_header: str, max_pages: int):
    """Follow page=1..N until an empty page arrives; return list of rows."""
    rows = []
    for page in range(1, max_pages + 1):
        sep = "?" if "page=" not in url_base and page == 1 else "&"
        code, ctype, body = fetch(f"{url_base}{sep}page={page}", cookie_header)
        if is_session_dead(body, ctype):
            raise SessionDead(f"page {page}: session-dead signature at {url_base}")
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
    return rows


class SessionDead(Exception):
    pass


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
    endpoints = [
        ("seller", f"{BASE}/api/v2/seller", "single"),
        ("payment_request", f"{BASE}/api/v2/payment_request", "single"),
        ("revenue_share_history", f"{BASE}/api/v2/payment_request/revenue_share_history", "paged"),
        ("requested_history", f"{BASE}/api/v2/payment_request/requested_history", "paged"),
        ("v1_payment_request", f"{BASE}/api/payment_request", "single"),
    ]

    try:
        for name, url, kind in endpoints:
            time.sleep(1)
            if kind == "paged":
                rows = probe_history(url, cookie_header, max_pages)
                record["endpoints"][name] = {
                    "url": url,
                    "state": "ok",
                    "row_count": len(rows),
                    "rows": rows,
                }
            else:
                code, ctype, body = fetch(url, cookie_header)
                entry = {"url": url, "http": code}
                if is_session_dead(body, ctype):
                    entry["state"] = "session_dead"
                    record["endpoints"][name] = entry
                    record["status"] = "session_dead"
                    raise SessionDead(f"{name}: session-dead signature (cookie expired)")
                entry["payload"] = parse_body(body)
                record["endpoints"][name] = entry

        record["status"] = "ok"
    except SessionDead as e:
        record["status"] = "session_dead"
        record["error"] = f"{e} — re-login at http://localhost:6868/line-login.html"
        print(f"[line-earnings] session dead: {e}")
        rc = 3
    except urllib.error.HTTPError as e:
        record["status"] = "error"
        record["error"] = f"HTTP {e.code} from LINE API: {e.reason}"
        print(f"[line-earnings] {record['error']}")
        rc = 2
    except (urllib.error.URLError, json.JSONDecodeError, ValueError) as e:
        record["status"] = "error"
        record["error"] = f"{type(e).__name__}: {e}"
        print(f"[line-earnings] {record['error']}")
        rc = 2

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
