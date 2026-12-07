"""
IB-C Worked Example: Sell-Side Valuation + Merger Model (Acme Corp - SYNTHETIC DATA)

All data is synthetic, created for educational purposes only.
Not real financial data. Not investment advice.

Builds:
1. 5-year DCF valuation
2. Trading comps cross-check
3. Merger model (accretion/dilution)
4. Sensitivity analysis
"""

import csv


def load_csv(path):
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


# ============================================================
# 1. LOAD DATASET
# ============================================================

acme_rows = load_csv("dataset_acme.csv")
peer_rows = load_csv("dataset_peers.csv")

acme = acme_rows[0]

# Parse Acme financials ($ millions unless noted)
revenue = float(acme["revenue"])          # 500.0
ebit = float(acme["ebit"])                # 75.0
depreciation = float(acme["depreciation"]) # 25.0
capex = float(acme["capex"])              # 40.0
change_wc = float(acme["change_wc"])      # 5.0
tax_rate = float(acme["tax_rate"])        # 0.25
shares_out = float(acme["shares_out"])    # 100.0m
price_per_share = float(acme["price_per_share"])  # $45.0
total_debt = float(acme["total_debt"])    # $150.0m
cash = float(acme["cash"])                # $30.0m

net_debt = total_debt - cash  # $120.0m

# ============================================================
# 2. DCF VALUATION
# ============================================================

# Assumptions (stated explicitly)
revenue_growth_y1_5 = 0.06       # 6% annual growth Years 1-5
terminal_growth = 0.025          # 2.5% terminal growth
wacc = 0.10                      # 10% WACC (from Damodaran inputs: beta ~1.1, ERP ~5.5%, rf ~4%)
forecast_years = 5

print("=" * 60)
print("DCF VALUATION — Acme Corp (SYNTHETIC)")
print("=" * 60)

# Build forecast
fcff_list = []
for year in range(1, forecast_years + 1):
    rev = revenue * (1 + revenue_growth_y1_5) ** year
    # Assume EBIT margin stays constant at current level (ebit/revenue = 15%)
    ebit_margin = ebit / revenue  # 15%
    ebit_y = rev * ebit_margin
    nopat = ebit_y * (1 - tax_rate)
    # D&A grows with revenue
    da_y = depreciation * (1 + revenue_growth_y1_5) ** year
    # Capex grows with revenue
    capex_y = capex * (1 + revenue_growth_y1_5) ** year
    # Working capital change grows with revenue
    wc_y = change_wc * (1 + revenue_growth_y1_5) ** year
    fcff = nopat + da_y - capex_y - wc_y
    fcff_list.append((year, rev, ebit_y, nopat, da_y, capex_y, wc_y, fcff))
    df = 1 / (1 + wacc) ** year
    pv = fcff * df
    print(f"Year {year}: Rev={rev:8.1f}  EBIT={ebit_y:7.1f}  NOPAT={nopat:7.1f}  "
          f"FCFF={fcff:7.1f}  DF={df:.4f}  PV={pv:7.1f}")

# Sum of PV of FCFF
pv_fcff = sum(fcff * (1 / (1 + wacc) ** year) for year, *_ in fcff_list)
print(f"\nPV of FCFF (Years 1-5): ${pv_fcff:.1f}m")

# Terminal value (Gordon Growth)
last_fcff = fcff_list[-1][7]
terminal_value = last_fcff * (1 + terminal_growth) / (wacc - terminal_growth)
pv_tv = terminal_value / (1 + wacc) ** forecast_years
print(f"Terminal Value (Gordon Growth): ${terminal_value:.1f}m")
print(f"PV of Terminal Value: ${pv_tv:.1f}m")

enterprise_value = pv_fcff + pv_tv
equity_value = enterprise_value - net_debt
equity_value_per_share = equity_value / shares_out

print(f"\nEnterprise Value: ${enterprise_value:.1f}m")
print(f"Less: Net Debt:   ${net_debt:.1f}m")
print(f"Equity Value:     ${equity_value:.1f}m")
print(f"Shares Outstanding: {shares_out:.0f}m")
print(f"Implied Value per Share: ${equity_value_per_share:.2f}")
print(f"Current Share Price: ${price_per_share:.2f}")
upside = (equity_value_per_share / price_per_share - 1) * 100
print(f"Upside/(Downside): {upside:+.1f}%")

# ============================================================
# 3. TRADING COMPS
# ============================================================

print("\n" + "=" * 60)
print("TRADING COMPS — Peer Group (SYNTHETIC)")
print("=" * 60)

ev_ebitdas = []
ev_revenues = []
pes = []

for peer in peer_rows:
    ev_ebitda = float(peer["ev_ebitda"])
    ev_rev = float(peer["ev_revenue"])
    pe = float(peer["pe_ratio"])
    ev_ebitdas.append(ev_ebitda)
    ev_revenues.append(ev_rev)
    pes.append(pe)
    print(f"{peer['ticker']}: EV/EBITDA={ev_ebitda}x  EV/Rev={ev_rev}x  P/E={pe}x")

med_ev_ebitda = sorted(ev_ebitdas)[len(ev_ebitdas) // 2]
med_ev_rev = sorted(ev_revenues)[len(ev_revenues) // 2]

print(f"\nMedian EV/EBITDA: {med_ev_ebitda}x")
print(f"Median EV/Revenue: {med_ev_rev}x")

# Comps-based EV using EBITDA
ebitda = ebit + depreciation  # 75 + 25 = 100
ev_comps_ebitda = ebitda * med_ev_ebitda
print(f"\nEBITDA: ${ebitda:.1f}m × {med_ev_ebitda}x = ${ev_comps_ebitda:.1f}m (EV via EV/EBITDA)")
ev_comps_rev = revenue * med_ev_rev
print(f"Revenue: ${revenue:.1f}m × {med_ev_rev}x = ${ev_comps_rev:.1f}m (EV via EV/Revenue)")

# Use EV/EBITDA as primary (more reliable for profitable company)
ev_comps = ev_comps_ebitda
equity_comps = ev_comps - net_debt
per_share_comps = equity_comps / shares_out
print(f"Comps-implied Equity Value: ${equity_comps:.1f}m")
print(f"Comps-implied Value per Share: ${per_share_comps:.2f}")

# ============================================================
# 4. VALUATION SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("VALUATION SUMMARY")
print("=" * 60)
print(f"DCF-implied value per share:    ${equity_value_per_share:.2f}")
print(f"Comps-implied value per share:  ${per_share_comps:.2f}")
print(f"Average:                        ${(equity_value_per_share + per_share_comps) / 2:.2f}")
print(f"Current price:                  ${price_per_share:.2f}")
print(f"Valuation range: ${min(equity_value_per_share, per_share_comps):.2f} – "
      f"${max(equity_value_per_share, per_share_comps):.2f}")

# ============================================================
# 5. MERGER MODEL (ACCRETION/DILUTION)
# ============================================================

print("\n" + "=" * 60)
print("MERGER MODEL — Acme as Acquirer (SYNTHETIC)")
print("=" * 60)

# Target: Acme itself (for illustration, acquiring a similar-sized target)
target_earnings = 10.0   # $10m earnings
target_pe = 15.0
target_ev = target_earnings * target_pe  # $150m
acquirer_eps = 2.00
acquirer_pe = 20.0
acquirer_earnings = 200.0  # $200m (EPS × shares)

print(f"Acquirer: EPS=${acquirer_eps}, P/E={acquirer_pe}x, Earnings=${acquirer_earnings}m")
print(f"Target: Earnings=${target_earnings}m, P/E={target_pe}x, EV=${target_ev}m")

debt_rate = 0.06
tax = 0.25

# Scenario 1: All-cash
print("\n--- Scenario 1: All-Cash ($150m cash) ---")
combined_earnings_cash = acquirer_earnings + target_earnings  # No interest cost
proforma_eps_cash = combined_earnings_cash / shares_out
accretion_cash = (proforma_eps_cash / acquirer_eps - 1) * 100
print(f"Combined earnings: ${combined_earnings_cash}m")
print(f"Pro-forma EPS: ${proforma_eps_cash:.2f}")
print(f"Accretion/(Dilution): {accretion_cash:+.1f}%")

# Scenario 2: All-debt at 6%
print("\n--- Scenario 2: All-Debt at 6% ($150m debt) ---")
interest_cost = target_ev * debt_rate
after_tax_interest = interest_cost * (1 - tax)
combined_earnings_debt = acquirer_earnings + target_earnings - after_tax_interest
proforma_eps_debt = combined_earnings_debt / shares_out
accretion_debt = (proforma_eps_debt / acquirer_eps - 1) * 100
print(f"Interest cost: ${interest_cost:.1f}m (after-tax: ${after_tax_interest:.1f}m)")
print(f"Combined earnings: ${combined_earnings_debt:.1f}m")
print(f"Pro-forma EPS: ${proforma_eps_debt:.2f}")
print(f"Accretion/(Dilution): {accretion_debt:+.1f}%")

# Scenario 3: 50/50 cash/debt
print("\n--- Scenario 3: 50/50 Cash/Debt ($75m each) ---")
interest_cost_50 = 75.0 * debt_rate
after_tax_interest_50 = interest_cost_50 * (1 - tax)
# Cash earns negligible interest (assume 0 for simplicity)
combined_earnings_50 = acquirer_earnings + target_earnings - after_tax_interest_50
proforma_eps_50 = combined_earnings_50 / shares_out
accretion_50 = (proforma_eps_50 / acquirer_eps - 1) * 100
print(f"Interest cost: ${interest_cost_50:.1f}m (after-tax: ${after_tax_interest_50:.1f}m)")
print(f"Combined earnings: ${combined_earnings_50:.1f}m")
print(f"Pro-forma EPS: ${proforma_eps_50:.2f}")
print(f"Accretion/(Dilution): {accretion_50:+.1f}%")

print("\n" + "=" * 60)
print("END OF WORKED EXAMPLE — ALL DATA SYNTHETIC")
print("=" * 60)
