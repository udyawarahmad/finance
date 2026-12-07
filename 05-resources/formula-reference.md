# Formula Reference

> Core formulas used across this curriculum, grouped by topic. Each: formula, plain-language meaning, where it's used, and limitations. Intuition → formula → implementation → interview application (see [00-start-here/04-learning-method.md](../00-start-here/04-learning-method.md)).

All formulas are presented symbolically. Implement them in Excel (cell references) or Python (NumPy/Pandas) — never hard-code results.

---

## 1. Time Value of Money (TVM)

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| FV = PV × (1 + r)^n | Future value of a sum after n periods at rate r | Core 02, Core 05, RET, WP | Assumes constant rate; ignores inflation unless r is real |
| PV = FV / (1 + r)^n | Present value of a future sum | Core 02, Core 05, DCF, LBO | Discount rate choice drives everything |
| PV annuity = C × [1 − (1+r)^−n] / r | PV of equal payments C for n periods | Loans, annuities, retirement (WP) | Assumes level payments; level perpetuity if n→∞ |
| NPV = Σ CF_t / (1+r)^t − C_0 | Value created by an investment | Core 05, FP&A, IB, RE | Sensitive to r and terminal assumptions |
| IRR: 0 = Σ CF_t / (1+IRR)^t − C_0 | Discount rate making NPV = 0 | Core 05, IB LBO, PE, FP&A | Can mislead with non-conventional cash flows; check NPV |

---

## 2. Accounting & Statements

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| Assets = Liabilities + Equity | Balance sheet must balance | Core 03, AC | Identity, not a performance measure |
| Net Income = Revenue − Expenses − Interest − Tax | Bottom-line profit | Core 03, AC, ER | Accrual-based; can differ from cash |
| Operating Cash Flow = NI + D&A − ΔWorking Capital | Cash from operations (indirect method) | Core 03, AC, FP&A | Approximation; check actual cash flow statement |
| FCFF = EBIT(1−t) + D&A − Capex − ΔWC | Cash available to all capital providers | DCF, IB, PE, RE | Requires reliable forecasts of all inputs |
| FCFE = FCFF − Interest(1−t) + Net Borrowing | Cash available to equity holders | Equity valuation | Depends on financing assumptions |
| Retained Earnings_end = RE_begin + NI − Dividends | Equity roll-forward | Core 03, AC | Simple; ignores other comprehensive income |

---

## 3. Ratios & Credit

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| Current Ratio = Current Assets / Current Liabilities | Short-term liquidity | CB, AC | Inventory may not be liquid |
| Quick Ratio = (CA − Inventory) / CL | Stricter liquidity | CB | Still a point-in-time snapshot |
| Debt / Equity = Total Debt / Shareholders' Equity | Leverage | CB, IB, AC | Book values may misstate economic leverage |
| Interest Cover = EBIT / Interest Expense | Ability to pay interest | CB, IB | Earnings-based; cash may differ |
| DSCR = Cash Available for Debt Service / Debt Service | Loan repayment capacity | CB | Cash flow forecast dependent |
| Expected Loss = PD × LGD × EAD | Average credit loss | RM, AI, CB | Assumes independence; crises correlate |
| Combined Ratio = Loss Ratio + Expense Ratio | Insurance underwriting profitability | AI | >100% = underwriting loss (before investment income) |

---

## 4. Valuation & Corporate Finance

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| EV = Equity Value + Debt − Cash | Enterprise value | IB, ER, PE, RE | Cash netted because it's non-operating |
| Equity Value = EV − Net Debt | Value to shareholders | IB, ER | Depends on debt/cash definitions |
| EV/EBITDA = EV / EBITDA | Relative valuation multiple | IB, ER, PE | EBITDA ignores capex and WC |
| P/E = Price / EPS | Price per dollar of earnings | IB, ER | Distorted by earnings quality |
| WACC = (E/V × Re) + (D/V × Rd × (1−t)) | Cost of capital | Core 05, IB DCF, FP&A | Re via CAPM is an estimate; weights change |
| CAPM: Re = Rf + β × ERP | Cost of equity | Core 05, WACC | Single-factor; β estimated with error |
| Terminal Value (Gordon) = FCF × (1+g) / (WACC − g) | Value beyond forecast | DCF | Highly sensitive to g and WACC; g must be < WACC |
| Terminal Value (Exit Multiple) = EBITDA_final × Multiple | Value at exit | LBO, IB | Multiple assumption drives result |
| Accretion/Dilution = Pro-forma EPS − Standalone EPS | Merger EPS effect | IB | EPS ≠ value; check price paid |

---

## 5. Portfolio & Markets

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| Portfolio Return = Σ w_i × r_i | Weighted average of asset returns | QF, ER, PM | Weights must sum to 1 |
| Portfolio σ² = wᵀ Σ w | Portfolio variance from covariance matrix | QF, ER | Needs accurate covariance estimates |
| Beta = Cov(r_i, r_m) / Var(r_m) | Sensitivity to market | QF, ER, CAPM | Estimated beta is noisy |
| Sharpe = (R_p − R_f) / σ_p | Return per unit of total risk | QF, ER | Ignores tail risk; can be gamed |
| Treynor = (R_p − R_f) / β_p | Return per unit of market risk | QF | Only systematic risk; ignores idiosyncratic |
| VaR (historical) = α-quantile of P&L distribution | Loss not exceeded with confidence α | QF, RM | Ignores tail beyond α; not coherent |
| ES (Expected Shortfall) = Mean of losses beyond VaR | Average loss in the tail | QF, RM | Better tail measure; harder to estimate |
| Duration ≈ −(1/P) × dP/dy | Price sensitivity to yield | ST, QF | Approximation for small yield changes |
| Black-Scholes call = S₀N(d₁) − Ke^(−rT)N(d₂) | European call price | QF | Assumes GBM, constant vol/rates, no dividends |

---

## 6. Real Estate

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| NOI = Gross Income − Vacancy − Operating Expenses | Net operating income | RE | Excludes debt service and capex |
| Value = NOI / Cap Rate | Direct capitalisation | RE | Cap rate assumption drives value |
| DSCR = NOI / Debt Service | Loan coverage | CB, RE | Lender-specific requirements |
| Residual Land Value = Completed Value − Costs − Required Profit | Land worth given development | RE | Cost/profit assumptions are judgement |

---

## 7. Actuarial / Insurance

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| Pure Premium = Expected Loss Cost / Exposure | Base premium before loading | AI | Assumes stable loss history |
| Gross Premium = Pure Premium + Expense Loading + Profit + Risk Margin | Price charged to policyholder | AI | Loading requires judgement |
| Loss Ratio = Incurred Losses / Earned Premium | Underwriting cost ratio | AI | Can exceed 100% |
| IBNR = Ultimate Losses − Paid Losses | Claims incurred but not reported | AI | Chain-ladder assumes stable development patterns |
| Life Annuity PV = Σ Payment_t × Survival Prob_t × Discount_t | Value of payments while alive | AI | Mortality table must match population |

---

## 8. Statistics & Quantitative (QF)

| Formula | Meaning | Used in | Limitations |
|---|---|---|---|
| E[X] = Σ x_i × p_i | Expected value | QF, AI | Probability-weighted average |
| Var(X) = Σ (x_i − E[X])² × p_i | Variance | QF | Standard deviation σ = √Var |
| OLS: β = Cov(x,y) / Var(x) | Regression slope | QF, ER | Correlation ≠ causation |
| Annualised σ = Daily σ × √252 | Scaling daily volatility to yearly | QF, ST | Assumes i.i.d. returns; not true in crises |
| Monte Carlo SE = σ / √N | Standard error of simulation | QF | Converges slowly (1/√N) |
| GBM: dS = μS dt + σS dW | Geometric Brownian Motion | QF | Assumes constant drift/volatility |

---

## Implementation note

For every formula: code it in Excel with named cells and in Python with comments showing the source formula. Then compare both implementations on the same inputs — they should match. If they don't, find the error before using the result.
