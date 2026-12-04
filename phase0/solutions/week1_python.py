# %% [markdown]
# # Phase 0 - Week 1: Python, numpy and pandas for return data
#
# SOLUTIONS. Try the exercise file in phase0/ first; peek only after a real attempt.
#
# Fill in every function marked TODO, then run this file:
#     python phase0/week1_python.py
# Each check prints PASS, FAIL or TODO. Aim for all PASS by Friday.
# No internet needed: prices are simulated so results are reproducible.

# %%
import numpy as np
import pandas as pd


def make_prices(seed: int = 0, n: int = 756, mu: float = 0.08, sigma: float = 0.20,
                s0: float = 100.0) -> pd.Series:
    """Simulated daily prices (geometric Brownian motion), ~3 years of business days."""
    rng = np.random.default_rng(seed)
    dt = 1 / 252
    r = rng.normal((mu - 0.5 * sigma**2) * dt, sigma * np.sqrt(dt), n)
    idx = pd.bdate_range("2023-01-02", periods=n)
    return pd.Series(s0 * np.exp(np.cumsum(r)), index=idx, name="PX")


# %% [markdown]
# ## Exercises

# %%
def simple_returns(px: pd.Series) -> pd.Series:
    """r_t = P_t / P_{t-1} - 1, first NaN dropped. Hint: .pct_change()"""
    return px.pct_change().dropna()


def log_returns(px: pd.Series) -> pd.Series:
    """r_t = ln(P_t) - ln(P_{t-1}), first NaN dropped. Hint: np.log(px).diff()"""
    return np.log(px).diff().dropna()


def annualized_vol(r: pd.Series, periods: int = 252) -> float:
    """Sample standard deviation (ddof=1) scaled by sqrt(periods per year)."""
    return float(r.std(ddof=1) * np.sqrt(periods))


def annualized_return(px: pd.Series, periods: int = 252) -> float:
    """Compound annual growth rate: (P_end / P_start) ** (1 / years) - 1,
    where years = (number of observations - 1) / periods."""
    years = (len(px) - 1) / periods
    return float((px.iloc[-1] / px.iloc[0]) ** (1 / years) - 1)


def max_drawdown(px: pd.Series) -> float:
    """Worst peak-to-trough fall, as a negative number. Hint: px / px.cummax() - 1"""
    return float((px / px.cummax() - 1).min())


def monthly_returns(px: pd.Series) -> pd.Series:
    """Month-end to month-end simple returns. Hint: .resample("ME").last()"""
    return px.resample("ME").last().pct_change().dropna()


def sharpe_ratio(r: pd.Series, rf_annual: float = 0.0, periods: int = 252) -> float:
    """Annualized Sharpe: mean(excess) / std(excess) * sqrt(periods),
    where excess = r - rf_annual / periods."""
    ex = r - rf_annual / periods
    return float(ex.mean() / ex.std(ddof=1) * np.sqrt(periods))


def rolling_vol(r: pd.Series, window: int = 21, periods: int = 252) -> pd.Series:
    """Rolling annualized volatility over `window` days. Hint: .rolling(window).std()"""
    return r.rolling(window).std() * np.sqrt(periods)


# %% [markdown]
# ## Self-checks

# %%
def run_checks() -> None:
    px = make_prices()
    checks = {
        "log return = log(1 + simple return)":
            lambda: np.allclose(np.log1p(simple_returns(px)), log_returns(px)),
        "annualized vol close to the true 20%":
            lambda: abs(annualized_vol(log_returns(px)) - 0.20) < 0.02,
        "CAGR reproduces the total return":
            lambda: np.isclose((1 + annualized_return(px)) ** ((len(px) - 1) / 252), px.iloc[-1] / px.iloc[0]),
        "max drawdown is between -100% and 0":
            lambda: -1 < max_drawdown(px) <= 0,
        "max drawdown of a rising series is 0":
            lambda: max_drawdown(pd.Series([1.0, 2, 3, 4])) == 0,
        "about 36 monthly returns":
            lambda: 30 <= len(monthly_returns(px)) <= 40,
        "Sharpe = (mean / std) * sqrt(252) when rf = 0":
            lambda: np.isclose(sharpe_ratio(simple_returns(px)),
                               simple_returns(px).mean() / simple_returns(px).std() * np.sqrt(252)),
        "rolling vol has NaNs only in the warm-up window":
            lambda: rolling_vol(simple_returns(px)).isna().sum() == 20,
    }
    for name, fn in checks.items():
        try:
            print(("PASS  " if fn() else "FAIL  ") + name)
        except NotImplementedError:
            print("TODO  " + name)
        except Exception as e:  # show the bug, keep going
            print(f"ERROR {name}: {type(e).__name__}: {e}")


if __name__ == "__main__":
    run_checks()

# %% [markdown]
# ## Bonus (needs internet + `pip install -e .`)
# Replace the simulated prices with real data and compare two assets:
#
# ```python
# from quantlab.data import prices
# px = prices(["SPY", "QQQ"], start="2020-01-01")
# for t in px: print(t, annualized_vol(log_returns(px[t])), max_drawdown(px[t]))
# ```
# Journal question: why is QQQ's drawdown deeper even though both are "the US market"?
