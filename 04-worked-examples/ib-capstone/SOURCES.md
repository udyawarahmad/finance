# SOURCES — IB-C Worked Example (Acme Corp)

## Data Status

**ALL DATA IS SYNTHETIC.** This worked example uses fabricated financial data created exclusively for educational purposes. No real company financials are used. Not investment advice.

## Sources and References

| Source | URL | Access | Last Verified | Use |
|--------|-----|--------|---------------|-----|
| Damodaran datasets (cost of capital inputs) | https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html | A | 2026-12-07 | WACC inputs (beta, equity risk premium, risk-free rate) |
| MIT OCW — Finance Theory I (15.401) | https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/ | A | 2026-12-07 | DCF methodology reference |
| Yale Open Courses — Financial Markets (ECON 252) | https://oyc.yale.edu/economics/econ-252-11/lecture-videos/ | A | 2026-12-07 | Valuation concepts reference |

## Methodology Notes

- DCF: FCFF = NOPAT + D&A − Capex − ΔWC; discounted at WACC; terminal value via Gordon Growth
- Comps: Median EV/EBITDA applied to subject EBITDA; cross-check with EV/Revenue
- Merger model: Pro-forma EPS = (Acquirer earnings + Target earnings − after-tax interest) ÷ acquirer shares; accretion/(dilution) = (Pro-forma EPS ÷ acquirer EPS) − 1
- All formulas follow standard investment banking practice as taught in Core 05–06 and the IB track curriculum

## Licensing

- Synthetic data: CC0 (public domain dedication) — created for this curriculum
- Methodology: Based on Core curriculum materials (Apache-2.0 licensed code, CC BY-SA for prose where applicable)
- External sources: Each retains its own license (MIT OCW: CC BY-NC-SA; Yale OYC: open access; Damodaran: free for educational use)

## Verification

Run `python model.py` to reproduce all calculations. Output should match the tables in `writeup.md`.
