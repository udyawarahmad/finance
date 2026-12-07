# 04 — Projects (Cross-Track Capstone Library)

> Every track's detailed briefs live in its own `projects.md`; this page is the cross-track library: all capstones in one place, shared standards, rubrics, and how to present them.

## Capstone library — one line per track

| # | Track | Capstone 1 | Capstone 2 | Capstone 3 |
|---|---|---|---|---|
| 1 | Investment Banking & M&A | Sell-side valuation (DCF + comps) | Merger model (accretion/dilution + leverage) | Full capstone: teaser + valuation + merger model + memo |
| 2 | Corporate Finance & FP&A | Driver-based budget | Variance pack (actual vs budget) | Full capstone: annual plan + variance pack + investment case |
| 3 | Accounting, Audit & Controllership | Month-end close pack | Audit file (risk, tests, conclusion) | Controllership pack (3 statements, variance, controls) |
| 4 | Equity Research & Asset Management | Earnings model (3-year forecast) | Valuation & implied return (DCF + multiples) | Full capstone: initiation report + portfolio recommendation |
| 5 | Sales, Trading & Capital Markets | Morning market brief | Trade blotter + risk sheet (VaR, slippage) | Client pitch + issuance note |
| 6 | Private Equity & Venture Capital | LBO model | VC term sheet + screening memo | Portfolio review |
| 7 | Quantitative Finance | Strategy backtest (with costs/hold-out) | Derivatives pricing model (BS + MC) | Risk engine (VaR/ES + stress) |
| 8 | Financial Risk Management | Risk register + controls | VaR/stress pack + credit EL | Board risk report + crisis playbook |
| 9 | Financial Planning & Wealth Management | Full financial plan | Retirement + investment case | Annual review + client letter |
| 10 | Commercial Banking & Credit | Credit memo (spreading + DSCR) | Portfolio review (concentration + watchlist) | Workout case (distressed borrower) |
| 11 | FinTech, Blockchain & Digital Assets | FinTech product analysis | Digital asset assessment | Compliance & launch plan |
| 12 | Real Estate Finance | Acquisition underwriting | Development feasibility | Portfolio review |
| 13 | Actuarial Science & Insurance | Pricing model (frequency/severity) | Reserving analysis (chain-ladder, IBNR) | Product & portfolio review |
| 14 | ESG & Sustainable Finance | ESG integration case | Climate risk assessment | Sustainable product review |

Each track has ≥3 substantial capstones. Briefs, datasets, rubrics, and model-answer outlines: see each track's own `projects.md` (linked from the [track chooser](../02-careers/README.md)).

## Capstone standards (all tracks, all levels)

Every capstone — mini-project or full — must include:

1. **Model** (Excel, auditable; Python where relevant): inputs separated from formulas, formulas visible, checks included, no hard-coded outputs.
2. **Write-up** (PDF or Markdown, typically 2–8 pages depending on level and track brief): situation → approach → numbers → judgement → risks. Track-specific briefs may specify different page counts; follow the track brief where it differs.
3. **SOURCES.md**: dataset names, providers, URLs, download dates, adjustments made. Real public data preferred; synthetic data must be documented.
4. **Reproducibility**: someone else could rebuild your numbers from your sources + model.
5. **Assumptions & limitations**: state every material assumption and where the model can fail.
6. **Ethics**: where relevant, note conflicts, data limits, and professional boundaries (this curriculum is not tax/legal/investment advice).

## Shared rubric template (adapt per track)

| Criterion | Weight | What assessors check |
|---|---|---|
| Technical correctness | 30% | Maths/formulas/code correct; statements tie; model runs |
| Assumptions & sources | 20% | Every assumption stated; sources cited with URLs/dates |
| Judgement & insight | 20% | Recommendation follows from numbers; risks identified |
| Communication | 15% | Write-up clear; charts/tables labelled; one-page summary |
| Reproducibility & ethics | 15% | Rebuildable; limitations honest; no overclaim |

Track-specific rubrics are inside each track's `projects.md`.

## Portfolio presentation

- Host PDFs/models on GitHub (this repo, a personal fork, or your own account) or a free portfolio site.
- Lead with your strongest capstone. Link it from your CV and LinkedIn.
- Write a 3-sentence summary per project: what you built, what you found, what you would do next.
- Label each capstone with track + level so recruiters see progression.

## Datasets (all free, Access A)

See [05-resources/datasets.md](../05-resources/datasets.md): Damodaran datasets (multiples, cost of capital), FRED (macro), Yahoo Finance (`yfinance`), SEC EDGAR (filings). Record download dates — data updates, and your analysis is time-stamped.
