# %% [markdown]
# # Lab 02 - Macro regimes: yield curve, labor market, credit stress
#
# **Econometric idea:** binary-choice models (probit) and forecasting at a horizon.
#
# **Investing question:** What is the model-implied probability of a US recession
# 12 months from now, and how stressed are financial conditions?
#
# Reference: Estrella & Mishkin (1998), "Predicting U.S. Recessions: Financial
# Variables as Leading Indicators".

# %%
import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.api as sm

from quantlab.data import fred

SERIES = {
    "T10Y3M": "10y minus 3m Treasury spread (pp)",
    "UNRATE": "Unemployment rate (%)",
    "CPIAUCSL": "CPI index",
    "FEDFUNDS": "Effective fed funds rate (%)",
    "BAMLH0A0HYM2": "High-yield OAS (pp)",
    "NFCI": "Chicago Fed financial conditions (0 = average)",
    "USREC": "NBER recession indicator",
}
raw = fred(list(SERIES), start="1980-01-01")
m = raw.resample("ME").mean()

# %% [markdown]
# ## 1. Build regime indicators

# %%
m["infl_yoy"] = m["CPIAUCSL"].pct_change(12, fill_method=None) * 100
u3 = m["UNRATE"].rolling(3).mean()
m["sahm"] = u3 - u3.rolling(12).min().shift(1)        # Sahm (2019)
m["real_ff"] = m["FEDFUNDS"] - m["infl_yoy"]
hy = m["BAMLH0A0HYM2"]
m["hy_z"] = (hy - hy.expanding(60).mean()) / hy.expanding(60).std()  # no look-ahead

latest = m[["T10Y3M", "sahm", "infl_yoy", "real_ff", "hy_z", "NFCI"]].dropna(how="all").ffill().iloc[-1]
print("Latest readings:\n", latest.round(2))

# %% [markdown]
# ## 2. Recession probit: P(recession in 12 months | term spread today)

# %%
H = 12
m["rec_ahead"] = m["USREC"].shift(-H)
est = m[["T10Y3M", "rec_ahead"]].dropna()
probit = sm.Probit(est["rec_ahead"], sm.add_constant(est[["T10Y3M"]])).fit(disp=False)
print(probit.summary())

spread_now = m["T10Y3M"].dropna()
prob = probit.predict(sm.add_constant(spread_now.to_frame()))
print(f"\nModel-implied P(recession in {H}m), latest month: {prob.iloc[-1]:.1%}")

# %%
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(prob.index + pd.DateOffset(months=H), prob, label=f"P(recession), plotted {H}m forward")
ax.fill_between(m.index, 0, m["USREC"], color="grey", alpha=0.3, label="NBER recession")
ax.set_ylim(0, 1)
ax.legend()
ax.set_title("Yield-curve recession probit")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Exercises
# 1. The fit above uses the full sample (in-sample). Re-estimate it with an
#    expanding window so each month's probability uses only past data. How much worse is it?
# 2. Add `sahm` and `hy_z` as regressors. Compare pseudo-R2 and out-of-sample Brier scores.
# 3. Why is inference here fragile? (Count the recessions in your sample.)
# 4. NBER dates are announced with long delays. How does that affect a real-time model?
# 5. Fit `sm.tsa.MarkovRegression` with 2 regimes on monthly S&P 500 returns and
#    compare its regime probabilities to this probit.
