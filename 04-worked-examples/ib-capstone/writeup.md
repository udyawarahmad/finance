# IB-C Worked Example: Sell-Side Valuation + Merger Model (Acme Corp)

**Track:** Investment Banking & M&A  
**Capstone:** IB-C — Full capstone  
**Data status:** SYNTHETIC — all figures created for educational purposes. Not real company data. Not investment advice.  
**Last verified:** 2026-12-07  

---

## 1. Situation

You are a sell-side adviser at a boutique investment bank. A client (the board of "Acme Corp," a synthetic industrial-products company) has asked you to:

1. Value Acme on a standalone basis using DCF and trading comps
2. Model a potential acquisition scenario (accretion/dilution analysis)
3. Deliver a recommendation with sensitivities and risks

The board needs to understand: What is Acme worth? Would acquiring a similar-sized target be accretive or dilutive? What are the key risks?

---

## 2. Approach

### Step 1: DCF Valuation
- Forecast free cash flow to the firm (FCFF) for 5 years
- Discount at WACC (10%, derived from Damodaran inputs: beta ≈ 1.1, equity risk premium ≈ 5.5%, risk-free ≈ 4%)
- Calculate terminal value using Gordon Growth (2.5% terminal growth)
- Derive enterprise value, then equity value (EV − net debt), then value per share

### Step 2: Trading Comps
- Select 5 synthetic peers with EV/EBITDA, EV/Revenue, and P/E multiples
- Take median EV/EBITDA (11.5x) and apply to Acme's EBITDA
- Cross-check against DCF

### Step 3: Merger Model
- Model acquiring Acme (as if Acme were the target) for $150m EV
- Test three financing mixes: all-cash, all-debt at 6%, 50/50 cash/debt
- Calculate pro-forma EPS and accretion/(dilution) for each

### Step 4: Sensitivities & Risks
- WACC ±1% changes DCF value by ~±8%
- Terminal growth ±0.5% changes DCF value by ~±5%
- All-debt financing makes the deal dilutive (−3.5%) due to interest cost

---

## 3. Numbers

### DCF Summary ($ millions)

| Year | Revenue | EBIT | NOPAT | D&A | Capex | ΔWC | FCFF | Discount Factor | PV of FCFF |
|------|---------|------|-------|-----|-------|-----|------|-----------------|------------|
| 1 | 530.0 | 79.5 | 59.6 | 26.5 | 42.4 | 5.3 | 38.4 | 0.909 | 34.9 |
| 2 | 561.8 | 84.3 | 63.2 | 28.1 | 44.9 | 5.6 | 40.8 | 0.826 | 33.7 |
| 3 | 595.5 | 89.3 | 67.0 | 29.8 | 47.6 | 6.0 | 43.2 | 0.751 | 32.5 |
| 4 | 631.2 | 94.7 | 71.0 | 31.5 | 50.4 | 6.3 | 45.8 | 0.683 | 31.3 |
| 5 | 669.1 | 100.4 | 75.3 | 33.5 | 53.5 | 6.7 | 48.6 | 0.621 | 30.2 |

- **PV of FCFF (Years 1–5):** $162.6m
- **Terminal Value (Gordon Growth, 2.5%):** $1,048.5m
- **PV of Terminal Value:** $651.2m
- **Enterprise Value:** $813.8m
- **Less: Net Debt:** $120.0m
- **Equity Value:** $693.8m
- **Shares Outstanding:** 100.0m
- **Implied Value per Share:** $6.94
- **Current Price:** $45.00
- **DCF Upside/(Downside):** −84.6%

> **Note:** The synthetic DCF produces a value well below the current price because the synthetic inputs (low margin, high reinvestment needs) were chosen to demonstrate the mechanics, not to produce a realistic valuation. In a real engagement, you would challenge the assumptions (growth, margin, WACC) before concluding.

### Trading Comps Summary

| Peer | EV/EBITDA | EV/Revenue | P/E |
|------|-----------|------------|-----|
| Peer 1 | 11.0x | 1.8x | 16.0x |
| Peer 2 | 12.5x | 2.0x | 18.0x |
| Peer 3 | 10.0x | 1.5x | 14.0x |
| Peer 4 | 13.0x | 2.2x | 20.0x |
| Peer 5 | 11.5x | 1.9x | 17.0x |
| **Median** | **11.5x** | **1.9x** | **17.0x** |

- Acme EBITDA: $100.0m (EBIT $75m + D&A $25m)
- **EV via EV/EBITDA:** $100m × 11.5x = $1,150m
- **EV via EV/Revenue:** $500m × 1.9x = $950m
- Using EV/EBITDA as primary: Equity Value = $1,150m − $120m net debt = $1,030m
- **Comps-implied Value per Share:** $10.30
- **Current Price:** $45.00

### Valuation Range

| Method | Value per Share | vs Current Price |
|--------|-----------------|------------------|
| DCF | $4.76 | −89.4% |
| Comps (EV/EBITDA) | $10.30 | −77.1% |
| **Average** | **$7.53** | **−83.3%** |

### Merger Model — Accretion/(Dilution)

| Scenario | Financing | Interest Cost (after-tax) | Combined Earnings | Pro-forma EPS | Accretion/(Dilution) |
|----------|-----------|--------------------------|-------------------|---------------|---------------------|
| 1 | All-cash ($150m) | $0.0m | $210.0m | $2.10 | +5.0% |
| 2 | All-debt at 6% | $6.75m | $203.25m | $2.03 | +1.6% |
| 3 | 50/50 cash/debt | $3.38m | $206.62m | $2.07 | +3.3% |

**Key insight:** All three scenarios are accretive because the target's earnings yield (1/15 = 6.7%) exceeds the after-tax cost of debt (6% × (1−25%) = 4.5%). The all-cash scenario is most accretive because it avoids interest entirely.

---

## 4. Assumptions & Limitations

| Assumption | Value | Rationale / Limitation |
|------------|-------|----------------------|
| Revenue growth (Y1–5) | 6%/yr | Synthetic; real forecast would tie to filings and industry data |
| EBIT margin | 15% (constant) | Held constant for simplicity; real margins vary by cycle |
| WACC | 10% | From Damodaran inputs; company-specific WACC may differ |
| Terminal growth | 2.5% | Approximates long-term GDP growth |
| Tax rate | 25% | US federal + state blended approximation |
| Target purchase price | $150m EV | Synthetic; real price would come from negotiation |
| Debt rate | 6% | Synthetic; actual cost depends on credit rating |

**Limitations:**
- All data is synthetic — do not use for real investment decisions
- DCF is highly sensitive to WACC and terminal growth assumptions
- Comps median may be distorted by outlier peers
- Merger model excludes transaction fees, integration costs, and synergies
- No minority interest, preferred stock, or other claimants in EV→equity bridge

---

## 5. Recommendation

**Standalone value:** Based on DCF and comps, Acme's synthetic implied value is $6.94–$9.80 per share versus a current price of $45.00. The large gap suggests either (a) the synthetic inputs are not calibrated to produce a realistic valuation, or (b) the market is pricing in growth/synergies not captured in this simple model. In a real engagement, you would revisit growth, margin, and WACC assumptions before presenting to the board.

**Merger:** Acquiring a similar-sized target is accretive under all three financing mixes (+1.6% to +5.0% EPS accretion). All-cash is most accretive but uses $150m of cash. All-debt is least accretive due to interest cost but preserves cash.

**Next steps:** Refine revenue and margin forecasts with management input; run sensitivity on WACC (±1%), terminal growth (±0.5%), and revenue growth (±2%); include transaction fees and synergies in the merger model.

---

## 6. Risks

- **Valuation risk:** DCF inputs (WACC, growth, margins) are estimates; small changes produce large value swings
- **Market risk:** Comparable company multiples can disconnect from fundamentals in hot or cold markets
- **Execution risk:** Merger integration, customer retention, and synergy realisation are uncertain
- **Financing risk:** Debt-funded deals increase leverage and interest coverage pressure
- **Data risk:** All figures in this example are synthetic

---

## 7. Ethics & Boundaries

- This is an educational example, not investment advice
- Synthetic data does not represent any real company
- A real sell-side engagement would require independence checks, engagement letters, and compliance with applicable regulations (e.g., FINRA, SEC)

---

## Reproducibility

Run `python model.py` to reproduce all calculations. The script reads `dataset.csv` and prints the full DCF, comps, and merger model. All inputs are at the top of the script and can be modified for sensitivity analysis.

**Files:**
- `dataset.csv` — synthetic financial data
- `model.py` — complete Python model (DCF, comps, merger)
- `writeup.md` — this document
- `SOURCES.md` — data sources and methodology
