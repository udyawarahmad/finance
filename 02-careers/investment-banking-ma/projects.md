# Investment Banking & M&A — Projects

> Build these in order. Each project produces a portfolio artefact. The capstone is the centrepiece.

## Project IB-P1 — Trading Comps Pack

**Brief:** Select 5 listed peers for a chosen company. Pull EV, EBITDA, Revenue (Yahoo Finance / filings). Compute EV/EBITDA and EV/Revenue (median, mean, range). Write a half-page note on which multiple fits best and why.

**Dataset:** Yahoo Finance via `yfinance` (Python) or manual download. Record tickers and as-of date.

**Rubric:** peers justified (30%), multiples correct (30%), interpretation sound (25%), sources cited (15%).

## Project IB-P2 — DCF Valuation

**Brief:** Build a 5-year DCF for the same company: forecast revenue, EBIT, tax, depreciation, capex, WC → FCFF → WACC → terminal value. Add sensitivity (WACC × growth). Present a valuation range.

**Dataset:** Company filings (SEC EDGAR) + Damodaran WACC inputs: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html (access: A, last_verified: 2026-12-07).

**Rubric:** statements linked (25%), FCFF correct (25%), WACC justified (20%), sensitivity + range (20%), write-up (10%).

## Project IB-P3 — Merger Model

**Brief:** Model acquiring the company: sources & uses, pro-forma EPS, leverage, and return. Test two financing mixes (all-debt vs 50/50).

**Rubric:** sources = uses (25%), EPS/leverage correct (35%), financing comparison (25%), caveats stated (15%).

## Capstone IB-C — Sell-Side Valuation + Merger Model

**Brief:** Act as sell-side adviser for a listed target. Deliver: (1) teaser (1 page), (2) valuation summary (DCF + comps, 3 pages), (3) merger model (accretion/dilution + leverage, 2 pages), (4) 1-page recommendation memo. State assumptions, show sensitivities, and flag risks.

**Dataset:** One listed company of your choice + 5 peers. Use filings + Yahoo Finance + Damodaran data. Include `SOURCES.md` with URLs and download dates.

**Rubric (100 pts):**

| Criterion | Points |
|---|---|
| Valuation accuracy (DCF + comps) | 30 |
| Merger model correctness | 25 |
| Assumptions & sensitivities | 20 |
| Materials quality (teaser, memo) | 15 |
| Sources & reproducibility | 10 |

**Model answer outline:** DCF with WACC ~9–11% (justify from Damodaran beta/ERP), terminal growth 2–3%, EV/EBITDA comps median as cross-check, sources & uses balanced, accretion tested at ±200 bps rates, recommendation follows from range vs price. Your numbers will differ by company — the *structure and reasoning* are what is assessed.

**Worked example (synthetic data):** See `../../04-worked-examples/ib-capstone/` for a complete worked example of this capstone using synthetic company data. Includes dataset, Python model (DCF + comps + merger), Markdown write-up, and SOURCES.md. Use as a template for structure and reasoning — substitute real company data for your actual deliverable.

**Deliverables:** Excel model (auditable) + PDF write-up + SOURCES.md. Save under `finance-work/capstone-ib/`.
