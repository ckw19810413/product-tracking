# B2B Services — Gumroad Listing Fix Kit

Purpose: make the two B2B service products on `slashmaster6` fully purchasable
(currently missing cover, file, and rich content — the W49 15/17 health gap).
All assets are pre-generated; the dashboard work below is ~15 minutes per product.

## Files (in this repo, `marketing-assets/`)

| Asset | Use on |
|---|---|
| `covers/b2b-ai-implementation-deposit-cover.png` (1200×628) | Cover for **$1,250 Kickoff Deposit** |
| `covers/b2b-ai-workflow-builder-sprint-cover.png` (1200×628) | Cover for **$2,500 Fixed-Scope Sprint** |
| `b2b-sprint-onboarding-kit.pdf` | Attach as the digital **file** on BOTH products |

## 1) B2B AI Implementation — $1,250 Kickoff Deposit

- **Short URL:** https://slashmaster6.gumroad.com/l/b2b-ai-implementation-deposit
- **Type:** digital (keep), price $1,250, no variations.

### Rich content (paste verbatim)

> **What this is:** a $1,250 kickoff deposit that locks your slot in a fixed-scope, done-for-you AI implementation sprint. The full sprint is $2,500; this deposit is 50% of it and is credited toward your total — the remaining $1,250 is due only at delivery.
>
> **What you get:**
> - A **fixed-scope, fixed-price sprint**: we take one high-value process in your business and turn it into a working multi-agent AI workflow you can run unattended.
> - **Workflow spec document** you can audit: every input, agent, decision rule, and failure path.
> - **Deployed automation with logging** — every run is traceable, so you see exactly what the system did and why.
> - **Validation report**: before/after numbers (time saved, error rate, cost per run) measured on your real data.
> - **Handover session** (60 min, recorded) + **30 days of support** after delivery.
>
> **Timeline:** kickoff call + scope lock in Day 1–2; build and validation Day 3–10; delivery and handover Day 10–12; 30-day support window after that. You commit roughly **2 hours of your time total**.
>
> **How it works:** you buy the deposit → we send the scoping form within 1 hour → 45-minute kickoff call → scope is locked in writing → we build, validate on your data, and deliver.
>
> **Why a deposit instead of the full price up front?** It protects both sides: your slot is reserved and we start scoping immediately, while your balance is only due when you've seen the delivered result.
>
> **Guarantee:** if the kickoff reveals the process isn't automatable with current AI, you keep the full workflow spec and the sprint is refunded.
>
> **Proof:** the studio behind this product has shipped **12+ automation products** (see the Everything Bundle), including the $99 AI Workflow Builder template this sprint is based on.
>
> **Built by @slashman413.** Questions before kickoff are included in every sprint.

### Tags (≤10)

`ai-automation` `done-for-you` `workflow-implementation` `ai-agent` `b2b-service` `kickoff-deposit` `business-automation` `ai-consulting` `ai-implementation` `multi-agent`

## 2) B2B AI Workflow Builder Implementation — $2,500 Fixed-Scope Sprint

- **Short URL:** https://slashmaster6.gumroad.com/l/b2b-ai-implementation
- **Type:** digital (keep), price $2,500, no variations.

### Rich content (paste verbatim)

> **What this is:** a fixed-scope, done-for-you sprint where we build one AI workflow around your highest-value business process and leave it running for you. One number, one scope, one price: **$2,500 fixed-scope.**
>
> **What you get:**
> - **A multi-agent AI workflow** that handles the process end-to-end, unattended, with full run logging.
> - **Workflow spec document** — every agent, input, and decision rule documented so you (or a contractor) can extend it later.
> - **Validation report** with before/after metrics measured on your real data samples.
> - **60-minute handover session** (recorded) so your team can run and tweak everything.
> - **30 days of support** included, plus **full IP transfer** on final payment.
>
> **Timeline (42 days max, delivery in ~2 weeks):**
> - **Day 1–2:** 45-minute kickoff call; scope confirmed in writing and locked — no surprise changes later.
> - **Day 3–10:** build + validation on your data, checkpoint on Day 5.
> - **Day 10–12:** delivery, handover, validation report.
> - **Day 12–42:** 30-day support window.
>
> **What we need from you:** ~2 hours of your time total, 2–3 real examples of the process today, and up to 2 decision round-trips during the build.
>
> **Scope changes:** if the scope must change mid-sprint, we agree the delta in writing before continuing — you never pay for surprises.
>
> **Guarantee:** if the kickoff reveals the process isn't automatable with current AI, you keep the full workflow spec (usable as a roadmap) and the sprint is refunded.
>
> **Proof:** the studio behind this product has shipped **12+ automation products**, including the $99 AI Workflow Builder template this sprint is a done-for-you version of.
>
> **Built by @slashman413.**

### Tags (≤10)

`ai-automation` `workflow-automation` `ai-agent` `done-for-you` `b2b-service` `ai-implementation` `multi-agent` `business-automation` `ai-consulting` `fixed-price`

## Dashboard steps (per product, ~15 min)

1. Gumroad dashboard → Products → edit the product.
2. **Cover:** upload the matching PNG from `marketing-assets/covers/` (1200×628).
3. **Files:** upload `b2b-sprint-onboarding-kit.pdf` (the buyer's deliverable file).
4. **Content:** paste the rich content above (keep markdown formatting — Gumroad renders it).
5. **Tags:** add the 10 tags above (Gumroad accepts up to 20; 10 is plenty and keeps the listing tight).
6. Keep **product type = digital**, price unchanged ($1,250 / $2,500), currency USD.
7. Publish, then open the short URL and confirm: cover visible, PDF downloadable, no "no files" banner.

## After listing is live

- Add to `data/revenue.json`: `"gumroad_b2b_ai_implementation_deposit": 0` and `"gumroad_b2b_ai_workflow_builder_sprint": 0` (same `gumroad_<slug>` key pattern as the sticker SKUs).
- MroBoss CNY outreach (user-executed) should now link the **$2,500 sprint** listing; 12/06 chase references the deposit product as the low-commitment option.
- Update `reports/weekly-2026-W49.md` lines 25–26 from `⚠️ 待檢查` to `✅ listing fix ready` (agent-side; done in the W49 update alongside this commit).

## Claims policy (do not deviate)

- Only claim "12+ shipped automation products" (via the Everything Bundle) — **never** sales numbers.
- Sticker-side claims stay "68 組在架、62 組銷售中、LINE 特輯參與" — no revenue claims; no mention of competitor author 5797072.
