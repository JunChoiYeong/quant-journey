# %% [markdown]
# # Phase 0 - Week 4: Probability, statistics and optimization
#
# SOLUTIONS. Try the exercise file in phase0/ first; peek only after a real attempt.
#
# Goal: build intuition by simulation. Why do standard errors shrink with
# sqrt(n)? Why are returns "fat-tailed"? How does maximum likelihood work?
# How do you find the minimum-variance portfolio with a Lagrangian?
#
# Run:  python phase0/week4_probability_optimization.py

# %%
import numpy as np

# %% [markdown]
# ## Exercises

# %%
def portfolio_variance(w: np.ndarray, Sigma: np.ndarray) -> float:
    """Var(w'r) = w' Sigma w."""
    return float(w @ Sigma @ w)


def sample_kurtosis(x: np.ndarray) -> float:
    """Fourth standardized moment E[(x-mu)^4] / sigma^4 (NOT excess). Normal = 3.
    Use population moments (divide by n)."""
    x = np.asarray(x, dtype=float)
    d = x - x.mean()
    return float((d**4).mean() / (d**2).mean() ** 2)


def clt_sample_means(n: int, reps: int, rng: np.random.Generator) -> np.ndarray:
    """Draw `reps` samples of size n from an Exponential(1) distribution
    (very skewed) and return the `reps` sample means.
    Hint: rng.exponential(1.0, size=(reps, n)).mean(axis=1)"""
    return rng.exponential(1.0, size=(reps, n)).mean(axis=1)


def normal_loglik(x: np.ndarray, mu: float, sigma: float) -> float:
    """Log-likelihood of iid N(mu, sigma^2):
    -n/2 * ln(2 pi sigma^2) - sum((x - mu)^2) / (2 sigma^2)"""
    x = np.asarray(x, dtype=float)
    return float(-0.5 * len(x) * np.log(2 * np.pi * sigma**2) - ((x - mu) ** 2).sum() / (2 * sigma**2))


def normal_mle(x: np.ndarray) -> tuple[float, float]:
    """Closed-form MLE: mu_hat = mean, sigma_hat = sqrt(mean squared deviation)
    (divide by n, not n-1)."""
    x = np.asarray(x, dtype=float)
    mu = x.mean()
    return float(mu), float(np.sqrt(((x - mu) ** 2).mean()))


def min_variance_weights(Sigma: np.ndarray) -> np.ndarray:
    """Fully invested minimum-variance portfolio.
    Lagrangian: min w'Sigma w  s.t. 1'w = 1  =>  w = Sigma^-1 1 / (1' Sigma^-1 1).
    Use np.linalg.solve."""
    ones = np.ones(len(Sigma))
    a = np.linalg.solve(Sigma, ones)
    return a / a.sum()


# %% [markdown]
# ## Self-checks

# %%
def run_checks() -> None:
    rng = np.random.default_rng(42)
    vols = np.array([0.20, 0.30])
    rho = 0.4
    Sigma2 = np.array([[vols[0]**2, rho * vols[0] * vols[1]], [rho * vols[0] * vols[1], vols[1]**2]])
    w2 = np.array([0.6, 0.4])
    Sigma4 = np.array([[0.04, 0.006, 0.010, 0.002],
                       [0.006, 0.09, 0.012, 0.004],
                       [0.010, 0.012, 0.0625, 0.003],
                       [0.002, 0.004, 0.003, 0.01]])
    x = rng.normal(0.05, 0.2, 5000)
    means = clt_sample_means(50, 20000, np.random.default_rng(3))
    skew = lambda v: float(((v - v.mean())**3).mean() / v.std()**3)

    checks = {
        "w'Sigma w matches the two-asset formula":
            lambda: np.isclose(portfolio_variance(w2, Sigma2),
                               (w2[0]*vols[0])**2 + (w2[1]*vols[1])**2 + 2*w2[0]*w2[1]*rho*vols[0]*vols[1]),
        "diversification: portfolio vol < weighted average vol":
            lambda: np.sqrt(portfolio_variance(w2, Sigma2)) < w2 @ vols,
        "kurtosis of a normal sample is about 3":
            lambda: abs(sample_kurtosis(rng.normal(size=200_000)) - 3) < 0.1,
        "Student-t(5) has fat tails (kurtosis well above 3)":
            lambda: sample_kurtosis(rng.standard_t(5, size=200_000)) > 4,
        "CLT: mean of sample means is about 1":
            lambda: abs(means.mean() - 1) < 0.01,
        "CLT: std of sample means is about 1/sqrt(50)":
            lambda: abs(means.std() - 1 / np.sqrt(50)) < 0.005,
        "CLT: sample means are far less skewed than the data (skew 2)":
            lambda: skew(means) < 0.5,
        "MLE beats nearby parameter values":
            lambda: all(normal_loglik(x, *normal_mle(x)) >= normal_loglik(x, m, s)
                        for m, s in [(normal_mle(x)[0] + 0.01, normal_mle(x)[1]),
                                     (normal_mle(x)[0], normal_mle(x)[1] * 1.05),
                                     (normal_mle(x)[0], normal_mle(x)[1] * 0.95)]),
        "min-variance weights sum to 1":
            lambda: np.isclose(min_variance_weights(Sigma4).sum(), 1),
        "min-variance beats equal weight":
            lambda: portfolio_variance(min_variance_weights(Sigma4), Sigma4) <= portfolio_variance(np.full(4, 0.25), Sigma4),
        "first-order condition: Sigma w is the same for every asset":
            lambda: np.allclose(Sigma4 @ min_variance_weights(Sigma4), (Sigma4 @ min_variance_weights(Sigma4))[0]),
    }
    for name, fn in checks.items():
        try:
            print(("PASS  " if fn() else "FAIL  ") + name)
        except NotImplementedError:
            print("TODO  " + name)
        except Exception as e:
            print(f"ERROR {name}: {type(e).__name__}: {e}")


if __name__ == "__main__":
    run_checks()

# %% [markdown]
# ## Journal questions
# 1. The std of the sample mean fell like 1/sqrt(n). Connect this to why a
#    backtest on 3 years of data can "prove" almost nothing about a 0.3 Sharpe strategy.
# 2. Daily stock returns have kurtosis of 5-20. What does that imply for a VaR
#    computed with a normal distribution?
# 3. Why does the min-variance portfolio put the most weight on the 4th asset?
