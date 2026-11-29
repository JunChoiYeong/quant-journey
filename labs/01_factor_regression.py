# %% [markdown]
# # Lab 01 - Factor regression: CAPM to Fama-French 5
#
# **Econometric idea:** OLS with heteroskedasticity- and autocorrelation-consistent
# (HAC / Newey-West) standard errors, plus rolling estimation.
#
# **Investing question:** How much of a stock's return is explained by common
# risk factors, and is there any alpha left?
#
# Model: r_i - r_f = alpha + b_mkt (Mkt-RF) + b_smb SMB + b_hml HML + b_rmw RMW + b_cma CMA + e

# %%
import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.api as sm
from statsmodels.regression.rolling import RollingOLS

from quantlab.data import ff_factors, monthly_returns, prices

TICKER = "AAPL"   # change me
START = "2005-01-01"

ff = ff_factors()                              # monthly, decimals
ret = monthly_returns(prices([TICKER], START))
df = ret.join(ff, how="inner")
df["excess"] = df[TICKER] - df["RF"]
print(f"{len(df)} months: {df.index[0]:%Y-%m} to {df.index[-1]:%Y-%m}")

# %% [markdown]
# ## 1. CAPM: default OLS vs HAC standard errors

# %%
X_capm = sm.add_constant(df[["Mkt-RF"]])
ols = sm.OLS(df["excess"], X_capm).fit()
hac = sm.OLS(df["excess"], X_capm).fit(cov_type="HAC", cov_kwds={"maxlags": 6})

comparison = pd.DataFrame({
    "coef": ols.params,
    "se_OLS": ols.bse,
    "se_HAC": hac.bse,
    "t_OLS": ols.tvalues,
    "t_HAC": hac.tvalues,
})
print(comparison.round(4))
print(f"Annualized alpha: {hac.params['const'] * 12:.2%}")

# %% [markdown]
# ## 2. Fama-French 5 factors

# %%
factors = ["Mkt-RF", "SMB", "HML", "RMW", "CMA"]
ff5 = sm.OLS(df["excess"], sm.add_constant(df[factors])).fit(
    cov_type="HAC", cov_kwds={"maxlags": 6}
)
print(ff5.summary())

# %% [markdown]
# ## 3. Rolling 36-month beta: is risk exposure stable?

# %%
roll = RollingOLS(df["excess"], X_capm, window=36).fit()
ax = roll.params["Mkt-RF"].plot(title=f"{TICKER}: 36-month rolling market beta", figsize=(9, 4))
ax.axhline(1.0, ls="--", lw=1, color="grey")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Exercises (write answers in journal/)
# 1. Why do HAC standard errors differ from OLS ones here? Which assumption fails?
# 2. Try `maxlags` = 1, 6, 12. How sensitive is the alpha t-stat?
# 3. Add the momentum factor (`ff_factors("F-F_Momentum_Factor")`). Does alpha change?
# 4. Run the same model on 10 stocks. With 10 tests, how many "significant" alphas
#    would you expect by pure chance at 5%? (Hint: multiple testing.)
# 5. Bootstrap the alpha (block bootstrap, block = 6 months) and compare its CI to HAC.
