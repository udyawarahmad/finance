# Equity Research & Asset Management — Curriculum

> 12 sequenced modules building on the Core. Each module: outcomes → free video → notes → worked example → practice → checkpoint → mini-project. All video resources are Access A (fully open, no account).

## Module ER-1 — Company Analysis & Business Model

**Outcomes:** Analyse a business model and competitive position; identify revenue drivers, margins, capital intensity, cash conversion; state key risks.

**Core free video course:** Finance Theory I (15.401) — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select relevant sessions from the index.

**Notes:** Start with the business: what does it sell, to whom, why do customers stay? Then the numbers: revenue drivers, margins, capital intensity, cash conversion. Forecasts must show drivers (volume, price, mix), not just growth rates. Every thesis needs a "what would change my mind" section.

**Worked example:** Retailer: revenue = stores × sales per store. If sales/store flat but store count +10%, revenue +10% — is that sustainable? Margins tell you if growth is profitable.

**Practice:** Write a 1-page company teardown (business, drivers, risks). *Solution: falsifiable thesis stated.*

**Checkpoint — Move on when you can…** write a teardown a PM could act on.

**Mini-project:** Company teardown (feeds ER-C).

## Module ER-2 — Three-Year Earnings Forecasting

**Outcomes:** Build a driver-based 3-year forecast (revenue, EBIT, tax, shares); base/bull/bear cases; link to historical filings.

**Core free video course:** Finance Theory I (15.401) — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select relevant sessions from the index.

**Notes:** History first — forecast must tie to reported figures. Drivers: volume, price, mix for revenue; margin path for costs. Tax rate, share count, dilution. Show base/bull/bear — never a single number.

**Worked example:** Revenue Year 1 $100m, base +10%, bull +20%, bear +0%. EBIT margin 15% → base EBIT $16.5m Year 3 (compounded).

**Practice:** Forecast next-year revenue for a retailer given units, price, store count. *Solution: units × price × stores, sensitivity on each.*

**Checkpoint — Move on when you can…** build a 3-year forecast tied to filings, with scenarios.

**Mini-project:** Earnings model (feeds ER-P1/ER-C).

## Module ER-3 — Valuation: DCF & Multiples

**Outcomes:** Value a listed company with DCF and trading comps; derive implied return; state buy/hold/sell logic.

**Core free video course:** Finance Theory I (15.401) — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select relevant sessions from the index..

**Notes:** Fair value vs price = upside potential, not total return. DCF for intrinsic value; multiples (P/E, EV/EBITDA, EV/Revenue) for market-relative. Price upside = (fair value / price) − 1. Total expected return over a horizon = price upside + expected dividends/distributions, annualised if needed. Always show what growth/margin the current price already assumes — that is the real debate.

**Worked example:** Price implies 25× earnings; peers trade at 18×. To buy, you must believe earnings grow faster, margins expand, or risk falls — name which.

**Practice:** Value a company with DCF + comps; show overlap range. *Solution: defensible zone, not a point.*

**Checkpoint — Move on when you can…** produce valuation + implied return + falsifiable thesis in under 4 hours.

**Mini-project:** Valuation summary (feeds ER-P2/ER-C).

## Module ER-4 — Investment Philosophies & Styles

**Outcomes:** Explain value, growth, GARP, momentum, quality; match style to thesis; know your circle of competence.

**Core free video course:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select probability and statistics lectures from the index.

**Notes:** Value = buy below intrinsic value. Growth = pay for expansion. GARP = growth at reasonable price. Momentum = trend following. Quality = durable advantages. No style wins all the time — know which environment suits yours.

**Worked example:** A 30× P/E growth stock vs 10× P/E value stock: different questions. Growth: can it sustain? Value: is it cheap enough?

**Practice:** Classify 5 stocks by style; state the key question for each. *Solution: style + key question per stock.*

**Checkpoint — Move on when you can…** explain styles and pick one with reasoning.

**Mini-project:** Style note (standalone).

## Module ER-5 — Portfolio Construction & Risk

**Outcomes:** Build a small portfolio; measure return, volatility, correlation; explain position sizing and diversification.

**Core free video course:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Watch Lectures 2 (Linear Algebra), 3 (Probability), 6 (Regression), 7 (VaR), 9 (Volatility) from the index.

**Notes:** Portfolio return is weighted average; risk depends on correlation. Size positions by conviction × risk, not conviction alone. VaR is a loss threshold at a stated confidence level and horizon (e.g., 1-day 95% VaR = loss not expected to be exceeded 95% of the time) — losses beyond VaR are possible; expected shortfall measures the average loss beyond VaR. Useful but never the whole story. Rebalance on thesis changes, not noise.

**Worked example:** Stock X (σ=20%, E[R]=10%) and Stock Y (σ=15%, E[R]=8%), ρ=0.3, equal weights. Portfolio σ² = 0.25×0.04 + 0.25×0.0225 + 2×0.25×0.3×0.20×0.15 = 0.01 + 0.005625 + 0.0045 = 0.020125 → σ_p ≈ 14.2%. That is below both 20% and 15% — diversification benefit. Caveat: if volatilities differ widely (e.g., 5% vs 30%), an equal-weight portfolio can still sit between them, not below both. Correlation < 1 helps but does not guarantee a portfolio below every component.

**Practice:** Combine two stocks in Python; show portfolio σ vs singles. *Solution: σ_p with formula; state whether below both components and why/not.*

**Checkpoint — Move on when you can…** build and risk-analyse a 5-stock portfolio with written rationale per position.

**Mini-project:** Portfolio sheet (feeds ER-P3/ER-C).

## Module ER-6 — Industry Analysis & Competitive Strategy

**Outcomes:** Map an industry (Porter's five forces); identify structural attractiveness; assess company position within it.

**Core free video course:** Finance Theory I (15.401) — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select relevant sessions from the index.

**Notes:** Five forces: threat of entry, rivalry, supplier power, buyer power, substitutes. Attractive industries have high barriers, weak suppliers/buyers, few substitutes. Position: cost leader, differentiator, or niche — and is it sustainable?

**Worked example:** Airline industry: high rivalry, powerful suppliers (fuel, labour), weak pricing → structurally unattractive. Software: high margins, low capital → attractive but contested.

**Practice:** Apply five forces to one industry. *Solution: rate each force high/medium/low with evidence.*

**Checkpoint — Move on when you can…** assess industry attractiveness and company position.

**Mini-project:** Industry note (feeds ER-C).

## Module ER-7 — Earnings Quality & Red Flags

**Outcomes:** Assess earnings quality; spot red flags (revenue recognition, channel stuffing, aggressive capitalisation); adjust forecasts.

**Core free video course:** AccountingWorkbook — Tony Bell (free workbook + video walkthroughs)
  - URL: https://accountingworkbook.com/
  - access: A
  - last_verified: 2026-12-07
  - Watch statement walkthroughs and ratio-analysis sessions..

**Notes:** Earnings ≠ cash. Red flags: rising receivables vs revenue, inventory build, one-off gains, changing estimates, related-party transactions. Adjust forecasts for quality; never take reported EPS at face value.

**Worked example:** Revenue +20%, receivables +35% → revenue may not be collected. Adjust quality downward.

**Practice:** Screen 10-K for 3 red flags. *Solution: each flag evidenced from filing.*

**Checkpoint — Move on when you can…** assess earnings quality and adjust forecasts.

**Mini-project:** Quality screen (feeds ER-C).

## Module ER-8 — Financial Statement Deep Dive

**Outcomes:** Read a 10-K/annual report; extract segment data; understand notes and MD&A.

**Core free video course:** AccountingWorkbook — Tony Bell (free workbook + video walkthroughs)
  - URL: https://accountingworkbook.com/
  - access: A
  - last_verified: 2026-12-07
  - Watch statement walkthroughs and ratio-analysis sessions..

**Notes:** MD&A = management's view (read critically). Segment data reveals where profit comes from. Notes contain accounting policies, contingencies, related parties. Filings are the primary source; news is secondary.

**Worked example:** Company reports consolidated profit but segment note shows one loss-making division dragging group margin. Dig deeper.

**Practice:** Extract segment revenue/profit for a company. *Solution: segments listed, profit drivers noted.*

**Checkpoint — Move on when you can…** navigate a 10-K and find segment data.

**Mini-project:** Filing extract (feeds ER-C).

## Module ER-9 — Rating Logic & Price Targets

**Outcomes:** Assign Buy/Hold/Sell with implied return vs hurdle; set and justify a price target; state what would change the call.

**Core free video course:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select probability and statistics lectures from the index.

**Notes:** Rating = implied return vs required return (hurdle). Price target = fair value at a date — state the assumptions (multiple, growth) behind it. Price targets are estimates, not promises. Update on new information.

**Worked example:** Fair value $100, current $80, hurdle 10% → price upside = (100/80) − 1 = 25%. With no dividends expected, total return ≈ 25% > 10% hurdle → Buy. Price target $100 in 12 months (assumes 18× forward earnings). If a 3% dividend yield is expected, total return ≈ 28%.

**Practice:** Assign rating + price target + "changes my mind" triggers. *Solution: rating follows from numbers.*

**Checkpoint — Move on when you can…** justify rating and target in writing.

**Mini-project:** Rating note (feeds ER-C).

## Module ER-10 — Client Communication: Initiation Reports

**Outcomes:** Write a clear initiation report; structure (business, industry, financials, valuation, risks, rating); present to a PM.

**Core free video course:** Financial Markets — Lecture 1: Introduction and What this Course Will Do for You — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-1
  - access: A
  - last_verified: 2026-12-07
**Core free video course:** Financial Markets — Lecture 2: The Universal Principle of Risk Management: Pooling and the Hedging of Risks — Yale Open Courses, Prof. Robert Shiller
  - URL: https://oyc.yale.edu/economics/econ-252-11/lecture-2
  - access: A
  - last_verified: 2026-12-07

**Notes:** Report = investment story, not data dump. Lead with recommendation and why. Every number must tie to the model. Risks section must be honest — what could go wrong and how much it could cost.

**Worked example:** Initiation: Buy, target $100. Thesis: margin expansion. Risk: input cost inflation. If input costs rise >10%, thesis breaks — state it.

**Practice:** Write a 2-page initiation summary. *Solution: recommendation first, numbers tie, risks honest.*

**Checkpoint — Move on when you can…** present a stock to a PM in 5 minutes.

**Mini-project:** Initiation summary (feeds ER-C).

## Module ER-11 — Performance Attribution & Review

**Outcomes:** Attribute portfolio returns (allocation vs selection); review past calls; maintain an investment journal.

**Core free video course:** Topics in Mathematics with Applications in Finance (18.S096) — MIT OpenCourseWare, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select probability and regression lectures from the index.

**Notes:** Attribution = allocation (which assets) + selection (which stocks) + interaction. Review calls honestly: right for the right reasons vs right for the wrong reasons (luck). Journaling prevents hindsight bias.

**Worked example: Portfolio +10%: allocation +3%, selection +6%, interaction +1%. Selection drove it — was skill or luck? Journal tells.

**Practice:** Attribute a 3-stock portfolio. *Solution: split allocation/selection.*

**Checkpoint — Move on when you can…** attribute returns and review calls honestly.

**Mini-project:** Attribution note (standalone).

## Module ER-12 — Capstones

**Outcomes:** Deliver the initiation report + portfolio recommendation capstone; defend under questioning.

**Core free video course:** Finance Theory I (15.401) — MIT OpenCourseWare, Prof. Andrew Lo, Lecture Videos index
  - URL: https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Select relevant sessions from the index..

**Checkpoint — Move on when you can…** defend forecasts, valuation, rating, and portfolio weight.

**Mini-project:** Capstone ER-C (see projects.md).
