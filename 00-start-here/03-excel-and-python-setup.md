# Excel & Python Setup (free tools only)

> You need a spreadsheet and Python. Both have free options that are fully sufficient for this curriculum.

## Option A — Spreadsheet

**Pick one:**

- **Microsoft Excel** (if you have it) — the industry standard; all Excel exercises assume Excel functions.
- **LibreOffice Calc** (free) — https://www.libreoffice.org/ — nearly identical functions for this curriculum.
- **Google Sheets** (free, browser) — https://sheets.google.com/ — good for sharing; note that some array formulas differ slightly.

**Setup checklist:**

- [ ] Install/open your spreadsheet app.
- [ ] Learn these first: cell references, `SUM`, `AVERAGE`, `IF`, `XLOOKUP`/`VLOOKUP`, `NPV`, `IRR`, `PMT`, `FV`, `PV`, conditional formatting, and charts.
- [ ] Create a folder `finance-work/excel/` for your models.

## Option B — Python

**Recommended: Anaconda or Miniconda** (free) — https://www.anaconda.com/download

```bash
# Verify installation
python --version
pip --version

# Install the finance data stack
pip install numpy pandas matplotlib seaborn yfinance openpyxl
```

**Alternative: plain Python** — https://www.python.org/downloads/ — then run the same `pip install` command.

**Verify it works:**

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
print("Setup OK:", np.__version__, pd.__version__)
```

Create a folder `finance-work/python/` for notebooks and scripts. Use Jupyter Notebook (bundled with Anaconda) or VS Code (free).

## Free learning resources for setup

- **freeCodeCamp — Data Analysis with Python** (access: A, last_verified: 2026-12-07)
  - Course: https://www.freecodecamp.org/learn/data-analysis-with-python/
  - YouTube: https://www.youtube.com/watch?v=r-uOLxNrNk8
  - Covers NumPy, Pandas, visualisation, and SQL — exactly what Core 07 needs.

- **Khan Academy — Computing / Python** (access: B, last_verified: 2026-12-07)
  - Site: https://www.khanacademy.org/
  - Use only if you have never programmed before.

## Checkpoint

You are ready when you can: open a spreadsheet, enter a formula, make a chart, and save it; and run the Python verification snippet above without errors.

*Next: [Learning method →](04-learning-method.md)*
