# Core 03 — Accounting

## 1. Purpose and learning outcomes

**Purpose:** Learn to read the language every finance job uses. Accounting is how firms report reality; finance is how you judge whether that reality is good.

By the end of this module you can:

- [ ] Explain the three statements (income, balance sheet, cash flow) and how they link.
- [ ] Distinguish profit from cash and explain why both matter.
- [ ] Compute and interpret key ratios: margins, ROE, ROA, current ratio, debt/equity.
- [ ] Adjust reported profit for non-recurring items and understand depreciation/amortisation.
- [ ] Spot basic red flags (rising receivables, inventory build-up, aggressive revenue recognition).

## 2. Prerequisites and estimated hours

- **Prerequisites:** Core 01–02.
- **Estimated hours:** 20–25 (video 8 hrs + notes 4 hrs + practice 6 hrs + mini-project 5 hrs)
- **Suggested pace:** 2–3 weeks at ~10 hrs/week.

## 3. Core free video course

**Primary course:**

- **AccountingWorkbook** — Tony Bell (free workbook + video walkthroughs)
  - URL: https://accountingworkbook.com/
  - access: A
  - last_verified: 2026-12-07
  - Watch statement walkthroughs, journal entries, and ratio-analysis sessions.

**Supplementary:**

- **Finance Theory I (15.401)** — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch sessions on financial statements and corporate finance concepts.

## 4. Original notes

### 4.1 Intuition

Accounting answers: **"What happened, in money terms, over a period — and what do we own and owe right now?"**

- The **income statement** is a movie of one period: revenue minus expenses = profit.
- The **balance sheet** is a photograph at a moment: what we own (assets) vs what we owe (liabilities) vs what owners have put in and kept (equity).
- The **cash flow statement** is the truth serum: did profit turn into cash, or is it stuck in receivables and inventory?

The three link together: profit flows into equity; buying assets uses cash; borrowing adds both cash and liabilities. If you can trace one dollar through all three statements, you understand accounting.

### 4.2 Formulas

- **Net margin** = Net income / Revenue
- **ROE** = Net income / Shareholders' equity
- **ROA** = Net income / Total assets
- **Current ratio** = Current assets / Current liabilities
- **Debt-to-equity** = Total liabilities / Equity (also called liabilities-to-equity). Interest-bearing debt-to-equity uses only interest-bearing debt (loans, bonds) in the numerator — specify which convention you are using, as the two can differ materially.
- **Free cash flow (simplified)** = Operating cash flow − Capital expenditure
- **Depreciation:** spreads the cost of a long-lived asset over its useful life. It reduces profit but uses no cash — a key profit-vs-cash difference.

### 4.3 Worked example

A firm reports: Revenue $1,000m, COGS $600m, SG&A $200m, depreciation $50m, interest $30m, tax $24m.

- Gross profit = 1,000 − 600 = $400m (40% gross margin).
- Operating profit (EBIT) = 400 − 200 − 50 = $150m.
- Profit before tax = 150 − 30 = $120m. Net income = 120 − 24 = $96m. Net margin = 9.6%.
- Suppose operating cash flow is $180m (profit $96m + depreciation $50m + working-capital changes $34m) and capex is $80m. Free cash flow = $100m.
- Interpretation: the firm is profitable *and* cash-generative. If operating cash flow had been $40m despite $96m profit, you would investigate receivables/inventory — profit without cash is a warning sign.

### 4.4 Common mistakes

- **Treating profit as cash.** Always check the cash flow statement.
- **Ignoring depreciation.** It is non-cash but economically real (assets wear out). Do not add it back blindly without considering capex.
- **Comparing ratios across industries.** A 5% net margin can be excellent for retail and poor for software. Benchmark within industry.
- **Forgetting one-offs.** A large restructuring charge or asset sale distorts "normal" profit. Normalise before judging.
- **Reading only the income statement.** Balance-sheet health (leverage, liquidity) matters as much as profit.

## 5. Practice

### 5.1 Problems (with solutions)

**P1.** Revenue $800m, net income $64m. Net margin?
*Solution: 64/800 = 8%.*

**P2.** Equity $400m, net income $80m. ROE?
*Solution: 80/400 = 20%.*

**P3.** Current assets $250m, current liabilities $100m. Current ratio? What does it mean?
*Solution: 2.5×. The firm has $2.50 of short-term assets per $1 of short-term debt — comfortable liquidity.*

**P4.** Profit is $50m but operating cash flow is $10m. Name two likely causes.
*Solution: Receivables grew (sold but not yet paid) and/or inventory built up (cash spent, not yet expensed).*

**P5.** A machine costs $120,000, useful life 6 years, no salvage. Annual depreciation (straight-line)?
*Solution: $120,000/6 = $20,000 per year.*

### 5.2 Excel / Python exercises (with solutions)

**Excel:** Build a 3-statement mini-model for the §4.3 firm: income statement, balance sheet (assets = liabilities + equity check), and cash flow. Use formulas throughout — no hard-coded totals. *Check: balance sheet balances; equity rolls forward with net income.*

**Python:**

```python
import pandas as pd
df = pd.DataFrame({
    "item": ["Revenue", "COGS", "SGA", "Depreciation", "Interest", "Tax"],
    "value": [1000, 600, 200, 50, 30, 24],
})
v = dict(zip(df["item"], df["value"]))
ebit = v["Revenue"] - v["COGS"] - v["SGA"] - v["Depreciation"]
net = ebit - v["Interest"] - v["Tax"]
print(f"EBIT={ebit}, Net income={net}, Net margin={net/v['Revenue']:.1%}")
```

## 6. Checkpoint — "Move on when you can…"

Move on when you can:

- Link the three statements for a simple firm without notes, tracing one dollar through each.
- Compute margins, ROE, ROA, current ratio, and D/E and interpret each in one sentence.
- Explain profit vs cash with a concrete example, and name two accounting red flags.

## 7. Mini-project

**Deliverable:** A 2-page "Statements Teardown" for one real listed company (use SEC EDGAR or exchange filings): extract one year of income, balance sheet, and cash flow; compute 5 ratios; write a half-page assessment of profitability, liquidity, and leverage.

**Rubric:** statements accurately extracted (30%), ratios correct (30%), assessment uses evidence (25%), sources cited (15%).

**Capstone link:** Every capstone starts with this teardown. Keep the template — you will reuse it.
