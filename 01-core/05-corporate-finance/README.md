# Core 05 — Corporate Finance

## 1. Purpose and learning outcomes

**Purpose:** Learn how firms decide what to invest in, how to pay for it, and what it is worth. This is the decision-making core of all three tracks.

By the end of this module you can:

- [ ] Apply time value of money: FV, PV, annuities, perpetuities.
- [ ] Evaluate projects with NPV and IRR, and explain when each misleads.
- [ ] Compute WACC and use it as a discount rate, stating its assumptions.
- [ ] Explain capital structure (debt vs equity) and the cost of each.
- [ ] Build a simple DCF valuation and sensitivity-test its key inputs.

## 2. Prerequisites and estimated hours

- **Prerequisites:** Core 01–04.
- **Estimated hours:** 20–25 (video 8 hrs + notes 4 hrs + practice 6 hrs + mini-project 6 hrs)
- **Suggested pace:** 2–3 weeks at ~10 hrs/week.

## 3. Core free video course

**Primary course:**

- **Finance Theory I (15.401)** — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch sessions on time value of money, investment analysis, and cost of capital from the index.

**Supplementary (theory):**

- **Finance Theory I (15.401) — Part I of Present Value Relations** — MIT OpenCourseWare, Prof. Andrew Lo (Graduate)
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/part-i-of-present-value-relations/
  - access: A
  - last_verified: 2026-12-07
- **Finance Theory I (15.401) — Part II of Capital Budgeting** — MIT OpenCourseWare, Prof. Andrew Lo (Graduate)
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/part-ii-of-capital-budgeting/
  - access: A
  - last_verified: 2026-12-07

## 4. Original notes

### 4.1 Intuition

A firm faces three questions:

1. **Invest:** Which projects create value? (Buy the machine? Launch the product?)
2. **Finance:** How do we pay? (Debt, equity, retained earnings?)
3. **Value:** What is the firm (or project) worth?

The unifying idea is **time value of money**: a dollar today is worth more than a dollar tomorrow because it can be invested. So we compare projects by converting all future cash flows to today's dollars (discounting) and asking: **does this project add value after accounting for the cost of capital?**

### 4.2 Formulas

- **NPV:** `NPV = Σ CF_t/(1+r)ᵗ − Initial investment`. Accept if NPV > 0.
- **IRR:** the rate r where NPV = 0. Accept if IRR > cost of capital (with caveats).
- **WACC:** `WACC = (E/V)·Ke + (D/V)·Kd·(1−T)`. Ke = cost of equity, Kd = cost of debt, T = tax rate.
- **CAPM (for Ke):** `Ke = Rf + β·(Market return − Rf)`.
- **Perpetuity:** `PV = CF / r` (constant forever). **Growing perpetuity:** `PV = CF₁/(r − g)`, requires r > g.
- **Free cash flow to firm:** `FCFF = EBIT·(1−T) + Depreciation − Capex − ΔWorking capital`.

### 4.3 Worked example

Project: invest $100 today; receive $60 in year 1 and $60 in year 2. Cost of capital 10%.

- PV of inflows = 60/1.1 + 60/1.21 ≈ 54.55 + 49.59 = $104.13.
- NPV = 104.13 − 100 = **+$4.13** → accept (creates value).
- IRR: solve −100 + 60/(1+r) + 60/(1+r)² = 0 → r ≈ **13.1%**. Since 13.1% > 10%, accept.
- Sensitivity: at 15% discount rate, PV = 52.17 + 45.34 = $97.51 → NPV = −$2.49 → reject. The decision flips — which is why sensitivity analysis is mandatory.

### 4.4 Common mistakes

- **Using the wrong discount rate.** Project risk, not firm average, should drive r. WACC is a starting point, not a universal rate.
- **Confusing accounting profit with cash flow.** DCF uses cash flows, not earnings.
- **Trusting IRR blindly.** IRR fails with non-standard cash flows, mutually exclusive projects, and scale differences. NPV is the safer rule.
- **Forgetting working capital and capex.** "Free" cash flows that ignore these overstate value.
- **False precision.** A DCF to two decimals implies knowledge you do not have. Report ranges and sensitivities.

## 5. Practice

### 5.1 Problems (with solutions)

**P1.** CFs: −$50, +$30, +$30 at 8%. NPV?
*Solution: −50 + 30/1.08 + 30/1.1664 ≈ −50 + 27.78 + 25.72 = +$3.50. Accept.*

**P2.** Firm: E = $600m, D = $400m, Ke = 12%, Kd = 6%, T = 25%. WACC?
*Solution: WACC = 0.6×12% + 0.4×6%×0.75 = 7.2% + 1.8% = 9.0%.*

**P3.** A perpetuity pays $5m/year forever. At 10%, PV?
*Solution: 5/0.10 = $50m.*

**P4.** Why can IRR mislead for mutually exclusive projects? One sentence.
*Solution: IRR is a percentage and ignores scale — a small project can have higher IRR but lower NPV (less value created).*

**P5.** EBIT $200m, T = 25%, depreciation $30m, capex $50m, ΔWC $10m. FCFF?
*Solution: 200×0.75 + 30 − 50 − 10 = $120m.*

### 5.2 Excel / Python exercises (with solutions)

**Excel:** Build a 5-year DCF: input revenue growth, margins, capex, WC, WACC, terminal growth. Use `NPV` and `IRR` functions. Add a sensitivity table (WACC × growth). *Check: NPV matches manual calculation; terminal value uses Gordon growth with r > g.*

**Python:**

```python
import numpy as np
cfs = [-100, 60, 60]
r = 0.10
npv = sum(cf / (1 + r) ** t for t, cf in enumerate(cfs))
print(f"NPV at 10%: {npv:.2f}")  # 4.13
# IRR via numpy (numpy_financial if installed, else manual search)
for guess in [0.05, 0.10, 0.13, 0.15, 0.20]:
    val = sum(cf / (1 + guess) ** t for t, cf in enumerate(cfs))
    print(f"r={guess:.0%} -> NPV={val:.2f}")
```

## 6. Checkpoint — "Move on when you can…"

Move on when you can:

- Compute NPV, IRR, and WACC from scratch and explain when NPV and IRR disagree.
- Build a DCF with terminal value and run a two-way sensitivity without notes.
- Explain in plain words why discounting exists and what WACC represents.

## 7. Mini-project

**Deliverable:** A 1-page "Investment Memo": evaluate one real (or realistic) project with NPV/IRR/WACC, state assumptions, and recommend accept/reject with sensitivity. Include the Excel model.

**Rubric:** cash flows correct (30%), discount rate justified (25%), sensitivity shown (25%), recommendation follows from numbers (20%).

**Capstone link:** This memo is the template for the IB valuation and FP&A investment cases. Keep it.
