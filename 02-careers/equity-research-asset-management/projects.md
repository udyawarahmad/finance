# Equity Research & Asset Management — Projects

> Build these in order. Each project produces a portfolio artefact. The capstone is the centrepiece.

## Project ER-P1 — Earnings Model

**Brief:** Build a 3-year earnings forecast for one listed company: revenue drivers, margins, tax, shares. Show base/bull/bear cases.

**Dataset:** Filings (SEC EDGAR) + Yahoo Finance prices via `yfinance`. Record as-of dates.

**Rubric:** drivers explicit (30%), history linked (25%), scenarios sensible (25%), formatting clean (20%).

## Project ER-P2 — Valuation & Implied Return

**Brief:** Value the same company with DCF + multiples. Compute implied return vs current price. State what the price assumes.

**Dataset:** Damodaran inputs: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html (access: A, last_verified: 2026-12-07).

**Rubric:** DCF correct (30%), multiples cross-checked (25%), implied return clear (25%), "price assumes" stated (20%).

## Project ER-P3 — Portfolio Construction

**Brief:** Build a 5-stock portfolio (your ER-P1 company + 4 others). Compute returns, volatility, correlation. Justify each position and size.

**Dataset:** Yahoo Finance daily prices (2 years) via Python. See [datasets](../../05-resources/datasets.md).

**Rubric:** statistics correct (30%), sizing logic sound (30%), risk discussion (25%), reproducibility (15%).

## Capstone ER-C — Initiation Report + Portfolio Recommendation

**Brief:** Write an initiation report (6–8 pages): business, industry, financials, forecasts, valuation, thesis, risks, and rating (Buy/Hold/Sell) with price target. Add a 1-page portfolio recommendation: should this stock be in a 5-stock portfolio, at what weight, and what would change the call?

**Dataset:** One listed company + peers. Filings + Yahoo Finance + Damodaran data. Include `SOURCES.md`.

**Rubric (100 pts):**

| Criterion | Points |
|---|---|
| Company & industry analysis | 25 |
| Forecasts & valuation | 30 |
| Thesis, risks & rating logic | 20 |
| Portfolio recommendation | 15 |
| Sources & reproducibility | 10 |

**Model answer outline:** Clear business description, driver-based forecasts, DCF + multiples triangulated, rating follows from implied return vs hurdle, risks quantified where possible, portfolio weight reflects conviction × risk. Assessors check: is the thesis falsifiable, do numbers tie, is the rating justified?

**Deliverables:** PDF report + Excel/Python model + SOURCES.md. Save under `finance-work/capstone-eram/`.
