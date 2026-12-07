# Template: Complete Worked Capstone Example

**Purpose:** This template defines what each track's complete worked capstone example should contain. One example has been completed (IB-C). The remaining 41 capstones should follow this pattern.

**Status:** 1 of 42 complete (IB-C). Template defined.

---

## Required Files (per capstone)

```
/04-worked-examples/<track-slug>-capstone/
├── dataset_<entity>.csv        # Fixed synthetic dataset with data dictionary
├── model.py                    # Complete reproducible Python model
├── writeup.md                  # Full Markdown write-up (situation → approach → numbers → risks)
├── SOURCES.md                  # Data sources, methodology, licensing, verification
└── README.md                   # Optional: track-specific notes
```

## File Specifications

### 1. dataset_*.csv — Fixed Synthetic Dataset

**Requirements:**
- All data is SYNTHETIC — clearly labeled, not real company data
- Fixed numbers (not ranges) so learners can reproduce exact results
- Includes a data dictionary (column descriptions, units, source rationale)
- If peers/comparables are needed, use a separate peers CSV

**Example columns (IB):**
```
ticker,revenue,ebit,depreciation,capex,change_wc,tax_rate,shares_out,price_per_share,total_debt,cash
```

### 2. model.py — Complete Reproducible Python Model

**Requirements:**
- Uses only standard library or clearly documented packages (pandas, numpy, etc.)
- Reads from the dataset CSV(s)
- Prints all intermediate and final calculations
- Includes sensitivity analysis where relevant
- All assumptions stated at the top of the script as variables

**Structure:**
```
# 1. Load data
# 2. State assumptions (WACC, growth, tax rate, etc.)
# 3. Build forecast / calculations
# 4. Print results table
# 5. Valuation summary
# 6. (If applicable) Merger model / accretion-dilution
# 7. Sensitivity analysis
```

### 3. writeup.md — Full Markdown Write-up

**Required sections:**
1. **Situation** — What the client/company needs, the decision to be made
2. **Approach** — Step-by-step methodology (DCF, comps, merger model, etc.)
3. **Numbers** — Complete tables with all calculations
4. **Assumptions & Limitations** — Table of all assumptions with rationale
5. **Recommendation** — Clear buy/sell/hold or go/no-go with reasoning
6. **Risks** — Valuation, market, execution, financing, data risks
7. **Ethics & Boundaries** — Not investment advice, synthetic data disclaimer
8. **Reproducibility** — How to run the model, file descriptions

**All numbers must match model.py output exactly.**

### 4. SOURCES.md — Data Sources & Methodology

**Required table:**
| Source | URL | Access | Last Verified | Use |

**Required sections:**
- Data status (synthetic vs real)
- Methodology notes (formulas used)
- Licensing (each source's terms)
- Verification steps (how to reproduce)

---

## Review Checklist (before marking complete)

- [ ] All data is synthetic OR properly licensed public data
- [ ] model.py runs without errors and produces the numbers in writeup.md
- [ ] All 7 write-up sections present
- [ ] SOURCES.md has complete source table with access + last_verified
- [ ] Assumptions are stated explicitly with rationale
- [ ] Limitations are honest (not overclaiming)
- [ ] Ethics disclaimer included
- [ ] Referenced from track's projects.md
- [ ] Content check passes (tools/check_content.py)

---

## Progress Tracking

| # | Track | Capstone | Status | Files |
|---|-------|----------|--------|-------|
| 1 | IB/M&A | IB-C — Sell-side valuation + merger | ✅ Complete | 04-worked-examples/ib-capstone/ |
| 2 | CF/FP&A | CF-C — Annual plan + variance + investment case | ⏳ Template ready |
| 3 | Accounting | AC-C — Controllership pack | ⏳ Template ready |
| 4 | ER/AM | ER-C — Initiation report + portfolio | ⏳ Template ready |
| 5 | S/T/CM | ST-C — Client pitch + issuance note | ⏳ Template ready |
| 6 | PE/VC | PE-C — Portfolio review | ⏳ Template ready |
| 7 | QF | QF-C — Risk engine (VaR/ES + stress) | ⏳ Template ready |
| 8 | FRM | RM-C — Board risk report + crisis playbook | ⏳ Template ready |
| 9 | FP&WM | WP-C — Annual review + client letter | ⏳ Template ready |
| 10| CB | CB-C — Workout case (distressed borrower) | ⏳ Template ready |
| 11| FinTech | FT-C — Compliance & launch plan | ⏳ Template ready |
| 12| RE | RE-C — Portfolio review | ⏳ Template ready |
| 13| Actuarial | AI-C — Product & portfolio review | ⏳ Template ready |
| 14| ESG | ES-C — Sustainable product review | ⏳ Template ready |

Each track also has 2 mini-projects (P1, P2) that could benefit from worked examples, but the 3 capstones (C) per track are the priority.

---

## Next Steps

1. Pick the next track (suggested: CF/FP&A or ER/AM as they have clear quantitative briefs)
2. Create synthetic dataset appropriate to the capstone brief
3. Write model.py that reproduces all calculations
4. Write writeup.md with all 7 sections
5. Write SOURCES.md with source table
6. Reference from track's projects.md
7. Run tools/check_content.py to verify
8. Repeat for remaining 40 capstones
