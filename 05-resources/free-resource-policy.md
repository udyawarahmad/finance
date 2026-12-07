# Free-Resource Policy

> The rule that keeps this curriculum genuinely free. Every resource in this repo must pass this policy.

## Allowed access levels

| Level | Meaning | Examples |
|---|---|---|
| **A** | Fully open, no account, complete videos free | YouTube, MIT OpenCourseWare, Open Yale Courses |
| **B** | Full content free after creating a free account, clearly tagged | Khan Academy (free account optional for progress tracking; content itself is open — tagged B where an account is needed for full features) |

## Never allowed

- ❌ Trials, freemium previews, or "first N lessons free" courses
- ❌ Expiring access (e.g. 30-day free windows)
- ❌ Paid certificates required to access content
- ❌ Paid-only material, paywalled articles, or subscription-only platforms
- ❌ Coursera/edX "audit" assumed free — audit terms vary and often exclude graded content, transcripts, or full video. Prefer the canonical YouTube/OCW version instead.

## Required metadata for every video resource

```yaml
access: A | B
last_verified: YYYY-MM-DD
```

Plus: title, institution, instructor, level, and full canonical URL. If a resource cannot be verified, it does not ship.

## Verification process

1. Open the URL in a browser (no login) and confirm the full course/playlist loads.
2. Confirm the content is complete (not a trailer, preview, or excerpt).
3. Record the verification date. Re-verify at least every 6 months or when a link-check fails.
4. Run `python tools/check_links.py` — CI runs the same check on every PR.

## What "free" means for datasets and tools

- Datasets must be downloadable without payment (Damodaran datasets, FRED, Yahoo Finance via `yfinance`).
- Tools must have a free tier sufficient for the curriculum (Excel alternatives like LibreOffice Calc or Google Sheets are acceptable; Python is fully free).
- If a tool requires payment for a core feature used in a module, the module must provide a free alternative.

## Reporting a problem

If a resource stops being free or a link breaks, open an issue or PR. Maintainers will either replace it with an equivalent free source or remove it. See [CONTRIBUTING.md](../CONTRIBUTING.md).
