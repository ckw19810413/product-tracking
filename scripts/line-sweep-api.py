#!/usr/bin/env python3
"""LINE Creators catalog sweep (cookie-only, urllib, no browser).

Pages /api/v2/sticker?page=N (20/page cap) with the session cookie from
~/.priv/line_creators_cookies.json, strips the JSONP guard, and writes a flat
{id: [confirmationStatus, title]} map to /tmp/line_sweep_result.json (override
with argv[1]). Prints the map sorted by set id descending.

Persisted 2026-12-26 (round 7) from /tmp/line_sweep2.py so the 12/31 CNY
runbook and ad-hoc verifications survive /tmp cleanup. Auth contract unchanged:
on 401/403/login-HTML the session is expired — report and ask for re-login at
http://localhost:6868/line-login.html; never print cookie values.
"""

import json, re, urllib.request, urllib.error

cookies = json.load(open('/home/wayne/.priv/line_creators_cookies.json'))
cookie_str = '; '.join(f"{c['name']}={c['value']}" for c in cookies)
base = 'https://creator.line.me/my/W92XqLPqBOQfJ2Ro/api/v2/sticker'
items, page = [], 1
while True:
    req = urllib.request.Request(f'{base}?page={page}&limit=20',
        headers={'Cookie': cookie_str, 'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw, http = r.read().decode('utf-8'), r.status
    except urllib.error.HTTPError as e:
        print(f'HTTP {e.code} page {page}'); break
    m = re.match(r"^\)\]\}'\n?", raw)
    if m: raw = raw[m.end():]
    try: data = json.loads(raw)
    except Exception:
        print('UNPARSEABLE page', page, ':', raw[:200].replace('\n',' ')); break
    pi = data.get('items') or data.get('data') or []
    if not pi: break
    items.extend(pi)
    page += 1
    if page > 20: print('PAGE-CAP safety stop'); break

print(f'pages={page-1} total={len(items)}')
sm = {}
for it in items:
    sm[str(it.get('id'))] = (it.get('confirmationStatus'), (it.get('title') or '')[:45])
import sys
_out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/line_sweep_result.json'
json.dump(sm, open(_out,'w'), ensure_ascii=False, indent=1)
for sid, (st, t) in sorted(sm.items(), key=lambda x: -int(x[0])):
    print(sid, '|', st, '|', t)
