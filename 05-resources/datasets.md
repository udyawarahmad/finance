# Datasets

> Free datasets used across the curriculum. All are downloadable without payment. Record the download date in your project notes — datasets update.

## 1. Damodaran datasets (NYU Stern)

- **Current data:** https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html
- **Data index:** https://pages.stern.nyu.edu/~adamodar/New_Home_Page/data.html
- **access:** A · **last_verified:** 2026-12-07

Useful files:

| Dataset | Used in |
|---|---|
| Industry betas (unlevered/levered) | Valuation, WACC, IB comps |
| Enterprise value multiples by sector | IB trading comps, ER relative valuation |
| Cost of capital inputs (ERP, risk-free rate) | DCF models |
| Country risk premiums | ER/AM international valuation |

**How to use:** download the `.xls` file, note the "as of" date in your workbook, and cite NYU Stern. Do not mix vintages within one model.

## 2. FRED (Federal Reserve Economic Data)

- **Site:** https://fred.stlouisfed.org/
- **access:** A (free account optional for saving series; download is open)
- **last_verified:** 2026-12-07

Useful series: risk-free rate proxies (DGS10), CPI inflation, GDP, unemployment. Used in Core 04 (Economics) and FP&A forecasting exercises.

## 3. Yahoo Finance (via `yfinance` in Python)

- **Site:** https://finance.yahoo.com/
- **Python library:** `yfinance` (pip install yfinance) — free, no API key
- **access:** A
- **last_verified:** 2026-12-07

Useful for: historical prices, returns, volatility, and beta estimation in the ER/AM capstone. Note: Yahoo data is for educational use; cross-check critical figures against company filings.

## 4. Company filings (SEC EDGAR)

- **Site:** https://www.sec.gov/edgar/search/#/q=
- **access:** A
- **last_verified:** 2026-12-07

Useful for: 10-K/10-Q financial statements in all three capstones. For non-US companies, use the relevant national regulator or exchange filing portal and note the source.

## Citation standard

Every capstone must include a `SOURCES.md` listing: dataset name, provider, URL, download date, and any adjustments made. See [04-projects](../04-projects/README.md).
