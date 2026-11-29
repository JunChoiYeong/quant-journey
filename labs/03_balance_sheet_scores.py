# %% [markdown]
# # Lab 03 - Balance sheet, quantified: Piotroski F, Altman Z'', Sloan accruals
#
# **Econometric idea:** constructing features from raw accounting data, point-in-time.
#
# **Investing question:** Which companies have improving fundamentals and low
# distress risk, measured mechanically rather than by judgment?
#
# Data: SEC EDGAR XBRL company facts (free). Set SEC_USER_AGENT in
# src/quantlab/data.py to your name and email first.
#
# References: Piotroski (2000), Altman (1968; Z'' variant for non-manufacturers),
# Sloan (1996).

# %%
import time

import pandas as pd

from quantlab.data import sec_annual, sec_companyfacts

TICKERS = ["AAPL", "MSFT", "NVDA", "INTC", "F", "KO"]   # extend to 30+ for Phase 3

TAGS = {
    "assets": ["Assets"],
    "cur_assets": ["AssetsCurrent"],
    "cur_liab": ["LiabilitiesCurrent"],
    "equity": ["StockholdersEquity",
               "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    "ret_earn": ["RetainedEarningsAccumulatedDeficit"],
    "ebit": ["OperatingIncomeLoss"],
    "net_income": ["NetIncomeLoss"],
    "cfo": ["NetCashProvidedByUsedInOperatingActivities"],
    "lt_debt": ["LongTermDebtNoncurrent", "LongTermDebt"],
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"],
    "gross_profit": ["GrossProfit"],
}


def fundamentals(ticker: str) -> pd.DataFrame:
    facts = sec_companyfacts(ticker)
    cols = {k: sec_annual(facts, v) for k, v in TAGS.items()}
    cols["shares"] = sec_annual(facts, ["WeightedAverageNumberOfDilutedSharesOutstanding"], unit="shares")
    df = pd.DataFrame(cols).sort_index()
    df = df[df.index >= "2010-01-01"]
    df["liabilities"] = df["assets"] - df["equity"]
    return df


def scores(f: pd.DataFrame) -> pd.DataFrame:
    out = pd.DataFrame(index=f.index)
    ta_lag = f["assets"].shift(1)
    avg_ta = (f["assets"] + ta_lag) / 2

    roa = f["net_income"] / ta_lag
    cfo_ta = f["cfo"] / ta_lag
    lev = f["lt_debt"].fillna(0) / avg_ta
    cur_ratio = f["cur_assets"] / f["cur_liab"]
    gm = f["gross_profit"] / f["revenue"]
    turnover = f["revenue"] / ta_lag

    # Piotroski F-score: 9 binary signals
    signals = pd.DataFrame({
        "F1_roa_pos": roa > 0,
        "F2_cfo_pos": f["cfo"] > 0,
        "F3_roa_up": roa.diff() > 0,
        "F4_cfo_gt_ni": cfo_ta > roa,
        "F5_lev_down": lev.diff() < 0,
        "F6_liquidity_up": cur_ratio.diff() > 0,
        "F7_no_dilution": f["shares"].diff() <= 0,
        "F8_margin_up": gm.diff() > 0,
        "F9_turnover_up": turnover.diff() > 0,
    })
    out["piotroski_F"] = signals.sum(axis=1).where(ta_lag.notna())

    # Altman Z'' (non-manufacturing, book equity version)
    ta = f["assets"]
    out["altman_Z2"] = (
        6.56 * (f["cur_assets"] - f["cur_liab"]) / ta
        + 3.26 * f["ret_earn"] / ta
        + 6.72 * f["ebit"] / ta
        + 1.05 * f["equity"] / f["liabilities"]
    )

    # Sloan accruals: high accruals = lower earnings quality
    out["accruals"] = (f["net_income"] - f["cfo"]) / avg_ta
    out["gross_prof"] = f["gross_profit"] / ta     # Novy-Marx (2013)
    return out


# %%
rows = []
for t in TICKERS:
    try:
        s = scores(fundamentals(t)).dropna(how="all")
        s["ticker"] = t
        rows.append(s)
    except Exception as e:  # missing tags are common; log and move on
        print(f"{t}: {e}")
    time.sleep(0.2)  # be polite to SEC (max 10 requests/second)

panel = pd.concat(rows).reset_index(names="fy_end")
latest = panel.sort_values("fy_end").groupby("ticker").tail(1).set_index("ticker")
print(latest[["fy_end", "piotroski_F", "altman_Z2", "accruals", "gross_prof"]].round(3))

# %% [markdown]
# Rough reading guide: F-score 8-9 strong, 0-2 weak. Altman Z'' above 2.6 "safe",
# below 1.1 "distress" (calibrated on old samples; treat as a ranking, not a verdict).
# Banks and insurers break these ratios; exclude them.
#
# ## Exercises
# 1. Use `series.attrs['filed']` to align each score with its filing date, not the fiscal
#    year end. Why does this matter for a backtest?
# 2. Build a composite quality z-score (cross-sectional, per year) from F, Z'', -accruals, gross_prof.
# 3. Which XBRL tags were missing for which firms? How would you handle missing data without bias?
# 4. Phase 3: on 30+ stocks, sort into terciles by quality and compare next-12-month returns.
