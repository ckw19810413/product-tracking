# Fleet traffic & revenue inventory (measured 2026-12-26, round 12)

Purpose: the static-tool fleet (slashmantools.us ecosystem) had never been inventoried against
the $10k/mo goal. This file records what exists, what is measurable server-side, and what is
dashboard-only, so future rounds do not re-probe dead paths or trust stale numbers.

## Assets (verified 2026-12-26)

| Asset | URL | Host/repo | Status |
|---|---|---|---|
| Apex content site | https://slashmantools.us/ | Hugo 0.128, Cloudflare-fronted (172.67/104.21), repo not identified this round | 200; `robots: index, follow`; canonical self; "evergreen guides on money, productivity, web" |
| Tools hub | https://tools.slashmantools.us/ | `free-tools-hub` repo, GitHub Pages, CNAME `tools.`, `.nojekyll` | 200; 16 tool dirs + ads.txt + og.png |
| Tool pages | tools.slashmantools.us/<tool>/ | same repo, per-tool dirs | **AdSense wired**: `adsbygoogle` in 143 HTML files; `ads.txt` = `google.com, pub-7217603696203672, DIRECT` |
| hermes-pro dashboard | local repo | `hermes-pro/data/` | **STALE scaffold**: snapshot.json dated 2026-07-23 (booked $0, target $500/day); revenue.json empty list; funnel.json GA4 columns unfilled since 2026-07 |

## Measurement status (what can/cannot be seen server-side)

- **GitHub repo traffic insights** (`/traffic/views`): 0 views/14d for unit-converter (probed);
  NOTE this endpoint does NOT include GitHub Pages site traffic — zeros are a weak lower bound only.
- **GitHub Pages analytics**: dashboard-only, no API.
- **GA4**: not connected anywhere server-side (funnel.json expects manual Monday fills; never filled).
- **AdSense**: revenue/earnings visible only in the publisher dashboard (pub-7217603696203672).
- **Cloudflare**: apex analytics (if any) behind user's CF account.

⇒ Fleet revenue is currently UNKNOWN but channels are WIRED (AdSense DIRECT). The fleet is not
a zero-revenue asset by construction; it is an unmeasured one.

## Implications for the goal

1. **Do not trust hermes-pro snapshot/funnel** as current state (July dates, zeros by non-fill).
   Central truth for this goal remains `data/revenue.json` (product-tracking) + line-earnings probe.
2. **Cross-promo / SEO levers deferred until traffic data exists**: adding paid-product links to
   hub/tool/apex pages is a shot in the dark while traffic is unmeasured (apex repo not even
   identified). First action if user supplies traffic data: place paid-product row on highest-
   traffic pages only (evidence-based), not blanket.
3. **Optional user asks (non-blocking, surfaced 12/26)**: (a) AdSense dashboard earnings/pageview
   screenshot or connect GA4 → makes fleet measurable; (b) identify apex Hugo repo (probe next:
   `slashmantools-platform` deploy/ dir, CF Pages config, or `dig` origin headers) before any
   apex edit.
4. **ads.txt presence ≠ serving proof**: 143 pages carry the AdSense loader; whether ads actually
   render/earn depends on publisher approval + traffic — dashboard-only question (same ask as 3a).

## Re-probe guard

Dead ends recorded 12/26 (rounds 11–12): DDG html search (CAPTCHA), LINE STORE web search route
(400, app-only), GitHub repo traffic as Pages proxy (endpoint excludes Pages). Do not retry
without new information.