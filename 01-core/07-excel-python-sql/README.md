# Core 07 — Excel, Python & SQL

## 1. Purpose and learning outcomes

**Purpose:** Build the modelling toolkit every track uses. By the end you will move fluently between spreadsheets, Python, and SQL — and know which tool fits which job.

By the end of this module you can:

- [ ] Build a clean, auditable Excel model (inputs, calculations, outputs separated; no hard-coded totals).
- [ ] Use core Excel functions: SUM, AVERAGE, IF, XLOOKUP/VLOOKUP, NPV, IRR, PMT, FV, PV, charts, and data tables.
- [ ] Clean and analyse data in Python with NumPy, Pandas, and Matplotlib/Seaborn.
- [ ] Write basic SQL: SELECT, WHERE, JOIN, GROUP BY, ORDER BY.
- [ ] Reproduce an analysis in both Excel and Python and explain any differences.

## 2. Prerequisites and estimated hours

- **Prerequisites:** Core 01–06. Setup completed in [00-start-here](../../00-start-here/03-excel-and-python-setup.md).
- **Estimated hours:** 20–25 (video 8 hrs + notes 3 hrs + practice 7 hrs + mini-project 5 hrs)
- **Suggested pace:** 2–3 weeks at ~10 hrs/week.

## 3. Core free video course

**Primary course:**

- **Data Analysis with Python** — freeCodeCamp
  - Course page: https://www.freecodecamp.org/learn/data-analysis-with-python/
  - YouTube full course: https://www.youtube.com/watch?v=r-uOLxNrNk8
  - access: A
  - last_verified: 2026-12-07
  - Complete the NumPy, Pandas, and visualisation sections. The SQL reading section supports the SQL part below.

**Supplementary:**

- **Topics in Mathematics with Applications in Finance (18.S096) — Lecture Videos index** — MIT OpenCourseWare
  - URL: https://ocw.mit.edu/courses/mathematics/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/resources/lecture-videos/
  - access: A
  - last_verified: 2026-12-07
  - Revisit the case-study data files as Python practice data.

## 4. Original notes

### 4.1 Intuition

- **Excel** is for structured models with assumptions you can audit cell by cell. Bankers and FP&A live here. Its strength is transparency; its weakness is scale and reproducibility.
- **Python** is for data at scale: cleaning, joining, charting, and repeating analyses. Its strength is power and reproducibility; its weakness is that assumptions hide in code.
- **SQL** is for asking questions of databases: "show me all rows where X, grouped by Y." Finance data (prices, filings, transactions) lives in databases.

Professional rule: **model in Excel when the logic must be inspected; analyse in Python when the data is large or repetitive; query in SQL when data lives in a database.** Many workflows use all three.

### 4.2 Formulas / Syntax essentials

**Excel (key functions):**

- `=SUM(range)`, `=AVERAGE(range)`, `=IF(condition, a, b)`
- `=XLOOKUP(value, lookup_range, return_range)` (or `VLOOKUP`)
- `=NPV(rate, values)`, `=IRR(values)`, `=PMT(rate, nper, pv)`, `=FV(rate, nper, pmt, pv)`, `=PV(rate, nper, pmt, fv)`

**Python (Pandas essentials):**

```python
import pandas as pd
df = pd.read_csv("data.csv")
df = df.dropna().drop_duplicates()
df = df.sort_values(["ticker", "date"])
df["return"] = df.groupby("ticker")["price"].pct_change()
summary = df.groupby("ticker")["return"].agg(["mean", "std"])
```

> **Why:** Always sort before calculating grouped changes. `pct_change()` compares each row with the row directly above it, so unsorted data can mix tickers and produce wrong returns.

**SQL essentials:**

```sql
SELECT ticker, AVG(close) AS avg_close
FROM prices
WHERE date >= '2024-01-01'
GROUP BY ticker
ORDER BY avg_close DESC;
```

### 4.3 Worked example

**Task:** Given monthly prices, compute monthly returns and average return in all three tools.

- **Excel:** `Return_t = Price_t/Price_{t−1} − 1` in column B; `=AVERAGE(B2:B13)` for the mean.
- **Python:** `df["return"] = df["price"].pct_change(); df["return"].mean()`.
- **SQL (SQLite example):** `SELECT AVG(ret) FROM (SELECT 1.0 * close / LAG(close) OVER (ORDER BY date) - 1 AS ret FROM prices);`

All three should agree. If they do not, you have a bug — usually a missing row, wrong sort order, or off-by-one in the lag.

### 4.4 Common mistakes

- **Hard-coding numbers inside formulas.** Put assumptions in input cells; formulas reference them.
- **Copying formulas with wrong anchors.** Use `$` for fixed rows/columns; check after fill.
- **Silent data loss in Python.** `dropna()` without checking how many rows vanished.
- **SQL without ORDER BY.** Row order is not guaranteed. Always sort when order matters.
- **No version control / no saved inputs.** Save the raw data file and the model separately. Reproducibility is professionalism.

## 5. Practice

### 5.1 Problems (with solutions)

**P1.** In Excel, what does `=NPV(0.1, B2:B6)` compute? What is missing?
*Solution: PV of B2:B6 at 10%. Missing the initial outflow (usually in B1) — NPV = −B1 + NPV(0.1, B2:B6).*

**P2.** In Pandas, how do you get the mean return by ticker?
*Solution: `df.groupby("ticker")["return"].mean()`.*

**P3.** Write SQL to list tickers with average close above 100.
*Solution: `SELECT ticker, AVG(close) AS a FROM prices GROUP BY ticker HAVING AVG(close) > 100;`*

**P4.** Why is `pct_change()` preferred over manual division for returns?
*Solution: It handles the first-row NaN correctly and is less error-prone than manual indexing.*

**P5.** Your Excel and Python means differ by 0.3%. Name two likely causes.
*Solution: Different row counts (missing data), different return definitions (simple vs log), or unsorted data.*

### 5.2 Excel / Python exercises (with solutions)

**Excel:** Build a 3-year forecast model (revenue → EBIT → net income → cash) with an inputs sheet, calculation sheet, and checks (balance check = 0). *Solution: all totals are formulas; inputs are blue/shaded; checks use `=IF(ABS(check)<0.01,"OK","ERROR")`.*

**Python:** Load a CSV of prices, compute returns, annualised volatility (`std × √252` for daily), and a price chart. *Solution:*

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("prices.csv", parse_dates=["date"])
df["return"] = df["price"].pct_change()
print("Annualised vol:", df["return"].std() * (252 ** 0.5))
plt.plot(df["date"], df["price"]); plt.title("Price"); plt.show()
```

## 6. Checkpoint — "Move on when you can…"

Move on when you can:

- Build an auditable Excel model with separated inputs and checks, without notes.
- Clean data, compute returns/statistics, and chart results in Python.
- Write SELECT/GROUP BY/JOIN queries that answer a stated question.

## 7. Mini-project

**Deliverable:** A "Toolkit Demo" (Excel + Python notebook): one dataset analysed both ways — Excel model + Python notebook + SQL queries — with a 1-page note on when you would use each tool.

**Rubric:** Excel model auditable (30%), Python correct and readable (30%), SQL correct (20%), tool-choice note sound (20%).

**Capstone link:** Every capstone requires this toolkit. This demo becomes your capstone starter template.
