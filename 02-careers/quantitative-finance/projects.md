# Quantitative Finance — Projects

> 3 capstones. All require reproducible Python notebooks.

## Capstone QF-C1 — Strategy Backtest

**Brief:** Backtest one strategy (e.g. momentum, mean-reversion, factor tilt) on 5+ years of Yahoo Finance data: signals, returns, Sharpe, drawdown, costs, walk-forward. Report in-sample vs out-of-sample.

**Dataset:** Yahoo Finance via `yfinance` (2+ tickers or index). Record as-of dates.

**Rubric (100):** data pipeline clean (20) · strategy logic sound (25) · statistics correct (25) · costs/overfitting addressed (20) · reproducibility (10).

**Model answer:** Sharpe reported net of costs; hold-out shown; drawdown quantified; conclusion states limits.

## Capstone QF-C2 — Derivatives Pricing Model

**Brief:** Implement Black-Scholes + Monte Carlo (Asian or barrier) in Python: pricing, Greeks, convergence, hedging simulation. 4-page report with limitations.

**Dataset:** Synthetic parameters (state them) + optional market quotes.

**Rubric (100):** BS correct (25) · MC correct with SE (25) · Greeks/hedging (20) · convergence shown (15) · limitations honest (15).

**Model answer:** BS matches closed form; MC converges to BS for European; hedging P&L shown; model risks stated.

## Capstone QF-C3 — Risk Engine

**Brief:** Build a portfolio risk engine: VaR/ES (historical + parametric), stress tests, contribution analysis. 3-page report.

**Dataset:** Yahoo Finance portfolio (5 stocks, 2 years).

**Rubric (100):** VaR/ES correct (30) · stress sensible (25) · contributions clear (20) · limitations stated (15) · code quality (10).

**Model answer:** VaR/ES computed both ways; stresses include rate/correlation shocks; limits (normality, history) stated.
