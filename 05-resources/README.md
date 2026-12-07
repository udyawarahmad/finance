# 05 — Resources

> The master library: policy, template, bibliography, and datasets. If a resource is not listed here (or in a module/track file with full metadata), do not use it.

## Contents

- [Free-Resource Policy](free-resource-policy.md) — what counts as free (Access A/B), what is banned, and how verification works.
- [Module Template](module-template.md) — the required skeleton for every module.
- [Bibliography](bibliography.md) — verified free academic backbone with access levels and last-verified dates.
- [Datasets](datasets.md) — free datasets used in capstones (Damodaran, FRED, Yahoo Finance).

## How to add a resource

1. Check the [free-resource policy](free-resource-policy.md).
2. Verify the canonical URL yourself; record `access` and `last_verified`.
3. Add it to the bibliography (or the relevant module/track `resources.md`) in the standard format.
4. Run `python tools/check_links.py` and `python tools/check_content.py`.

## Backbone at a glance

| Source | What it covers | Access |
|---|---|---|
| MIT OCW 15.401 Finance Theory I (Andrew Lo) | Core finance theory, problem sets, exams | A |
| MIT OCW 18.S096 Math with Applications in Finance | Linear algebra, probability, regression, VaR, time series, volatility | A |
| NYU Aswath Damodaran (YouTube + datasets) | Corporate finance, valuation, accounting, statistics | A |
| Yale Open Courses — Financial Markets (Robert Shiller) | Risk, institutions, behavioural finance | A |
| Khan Academy | Math, statistics, economics, beginner finance | B |
| freeCodeCamp — Data Analysis with Python | NumPy, Pandas, visualisation, SQL | A |

See [bibliography.md](bibliography.md) for full URLs and verification dates.
