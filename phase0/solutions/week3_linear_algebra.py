# %% [markdown]
# # Phase 0 - Week 3: Linear algebra for econometrics
#
# SOLUTIONS. Try the exercise file in phase0/ first; peek only after a real attempt.
#
# Goal: see OLS as geometry. A regression is a projection of y onto the
# space spanned by the columns of X; residuals are what is left over and are
# orthogonal (perpendicular) to every regressor.
#
# Run:  python phase0/week3_linear_algebra.py

# %%
import numpy as np


def market_model_data(seed: int = 1, n: int = 500):
    """Simulated daily data: stock = 0.0002 + 1.3 * market + noise."""
    rng = np.random.default_rng(seed)
    mkt = rng.normal(0.0004, 0.01, n)
    stock = 0.0002 + 1.3 * mkt + rng.normal(0, 0.015, n)
    X = np.column_stack([np.ones(n), mkt])   # first column = intercept
    return X, stock, mkt


# %% [markdown]
# ## Exercises

# %%
def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """cos(angle) = a.b / (|a| |b|). Hint: a @ b and np.linalg.norm"""
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def correlation_via_cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Correlation IS the cosine of the angle between de-meaned vectors.
    Implement it using cosine_similarity, not np.corrcoef."""
    return cosine_similarity(a - a.mean(), b - b.mean())


def ols_normal_equations(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Solve (X'X) b = X'y. Use np.linalg.solve, never invert explicitly."""
    return np.linalg.solve(X.T @ X, X.T @ y)


def ols_residuals(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """e = y - X b."""
    return y - X @ ols_normal_equations(X, y)


def hat_matrix(X: np.ndarray) -> np.ndarray:
    """H = X (X'X)^-1 X'. It maps y to fitted values: y_hat = H y."""
    return X @ np.linalg.solve(X.T @ X, X.T)


def ols_r2(X: np.ndarray, y: np.ndarray) -> float:
    """R^2 = 1 - SSR / SST, with SST around the mean of y."""
    e = ols_residuals(X, y)
    return float(1 - e @ e / ((y - y.mean()) @ (y - y.mean())))


def pca_variance_shares(R: np.ndarray) -> np.ndarray:
    """Share of total variance explained by each principal component of the
    CORRELATION matrix of R (columns = assets), largest first.
    Hint: np.corrcoef(R, rowvar=False), np.linalg.eigvalsh (ascending order)."""
    vals = np.linalg.eigvalsh(np.corrcoef(R, rowvar=False))[::-1]
    return vals / vals.sum()


# %% [markdown]
# ## Self-checks

# %%
def run_checks() -> None:
    X, y, mkt = market_model_data()
    rng = np.random.default_rng(7)
    a, b = rng.normal(size=200), rng.normal(size=200) + 0.5 * np.arange(200) / 200

    # one-factor world: 6 assets driven by one common factor
    f = rng.normal(0, 0.01, 1000)
    R = np.column_stack([1.0 * f + rng.normal(0, 0.006, 1000) for _ in range(6)])

    # near-collinear design: x3 is almost x1 + x2
    x1, x2 = rng.normal(size=300), rng.normal(size=300)
    Xc = np.column_stack([np.ones(300), x1, x2, x1 + x2 + rng.normal(0, 1e-6, 300)])

    checks = {
        "correlation = cosine of de-meaned vectors":
            lambda: np.isclose(correlation_via_cosine(a, b), np.corrcoef(a, b)[0, 1]),
        "normal equations match np.linalg.lstsq":
            lambda: np.allclose(ols_normal_equations(X, y), np.linalg.lstsq(X, y, rcond=None)[0]),
        "estimated beta is near the true 1.3":
            lambda: abs(ols_normal_equations(X, y)[1] - 1.3) < 0.2,
        "residuals are orthogonal to every regressor (X'e = 0)":
            lambda: np.allclose(X.T @ ols_residuals(X, y), 0, atol=1e-10),
        "residuals sum to zero when there is an intercept":
            lambda: abs(ols_residuals(X, y).sum()) < 1e-10,
        "hat matrix is idempotent (HH = H) and symmetric":
            lambda: np.allclose(hat_matrix(X) @ hat_matrix(X), hat_matrix(X)) and np.allclose(hat_matrix(X), hat_matrix(X).T),
        "trace(H) = number of regressors":
            lambda: np.isclose(np.trace(hat_matrix(X)), X.shape[1]),
        "R^2 equals squared correlation in a one-regressor model":
            lambda: np.isclose(ols_r2(X, y), np.corrcoef(mkt, y)[0, 1] ** 2),
        "first principal component dominates a one-factor world":
            lambda: pca_variance_shares(R)[0] > 0.6,
        "near-collinearity blows up the condition number":
            lambda: np.linalg.cond(Xc) > 1e5 > np.linalg.cond(X[:, :2]),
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
# 1. Why does "residuals orthogonal to X" guarantee OLS gives the *best* linear fit?
# 2. In finance terms, what does a dominant first principal component mean for diversification?
#    (Look back at the portfolio analysis: one factor explained 62% of five "different" stocks.)
# 3. If two regressors are almost collinear, what happens to their standard errors? Why?
