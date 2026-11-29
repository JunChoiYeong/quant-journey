# %% [markdown]
# # Lab 04 - Policy uncertainty and sentiment vs future returns
#
# **Econometric idea:** predictive regressions, overlapping observations,
# persistent regressors (Stambaugh bias), and out-of-sample R2.
#
# **Investing question:** Does high economic policy uncertainty (EPU) or weak
# consumer sentiment predict higher future stock returns (a risk premium),
# or is that an in-sample illusion?
#
# References: Baker, Bloom & Davis (2016); Welch & Goyal (2008);
# Campbell & Thompson (2008); Stambaugh (1999).

# %%
import numpy as np
import pandas as pd
import statsmodels.api as sm

from quantlab.data import ff_factors, fred

ff = ff_factors("F-F_Research_Data_Factors")
macro = fred(["USEPUINDXM", "UMCSENT"], start="1985-01-01").resample("ME").mean()

df = ff[["Mkt-RF"]].join(macro, how="inner")
df["log_epu"] = np.log(df["USEPUINDXM"])
df["sent"] = df["UMCSENT"]

# %% [markdown]
# ## 1. In-sample: next-H-month excess return on today's signal
# Overlapping H-month returns create autocorrelated errors by construction,
# so use HAC with at least H-1 lags.

# %%
H = 12
df["fwd_ret"] = df["Mkt-RF"].rolling(H).sum().shift(-H)

for signal in ["log_epu", "sent"]:
    d = df[[signal, "fwd_ret"]].dropna()
    res = sm.OLS(d["fwd_ret"], sm.add_constant(d[[signal]])).fit(
        cov_type="HAC", cov_kwds={"maxlags": H + 6}
    )
    rho = d[signal].autocorr(1)
    print(f"{signal:8s} beta={res.params[signal]: .4f}  t(HAC)={res.tvalues[signal]: .2f}  "
          f"R2={res.rsquared:.3f}  AR(1) of signal={rho:.2f}")

# %% [markdown]
# A regressor with AR(1) close to 1 biases the slope and inflates t-stats in
# small samples (Stambaugh 1999). Treat in-sample significance with suspicion.
#
# ## 2. Out-of-sample R2 vs the historical-mean benchmark (Campbell-Thompson)

# %%
def oos_r2(data: pd.DataFrame, signal: str, min_train: int = 120) -> float:
    d = data[[signal, "fwd_ret"]].dropna()
    preds, bench, actual = [], [], []
    for t in range(min_train, len(d)):
        # only use rows whose H-month outcome was known at time t
        train = d.iloc[: t - H + 1]
        fit = sm.OLS(train["fwd_ret"], sm.add_constant(train[[signal]])).fit()
        x_t = d[signal].iloc[t]
        preds.append(fit.params["const"] + fit.params[signal] * x_t)
        bench.append(train["fwd_ret"].mean())
        actual.append(d["fwd_ret"].iloc[t])
    preds, bench, actual = map(np.array, (preds, bench, actual))
    return 1 - np.sum((actual - preds) ** 2) / np.sum((actual - bench) ** 2)


for signal in ["log_epu", "sent"]:
    print(f"OOS R2 ({signal}): {oos_r2(df, signal):.3f}   (> 0 beats the historical mean)")

# %% [markdown]
# ## Exercises
# 1. Change H to 1, 3, 6, 12. How do in-sample R2 and t-stats move? Why do long horizons look better?
# 2. Replace levels with shocks: residuals from an AR(1) of log EPU. Does the story change?
# 3. Download the Geopolitical Risk index (matteoiacoviello.com/gpr.htm) and repeat.
# 4. Event study: pick 10 dated policy announcements (tariffs, export controls, FOMC surprises)
#    and compute cumulative abnormal returns for exposed vs unexposed sectors.
