"""Uniform, log-normal, Pareto/power-law, and transformations (log, Box-Cox, Yeo-Johnson) toward normality.

Topics from Stats/8-Uniform, 9-Log Normal, 10-Power Law, 11-Pareto in yash9614/Nrish_Karik_SataDience.
Run: python code/13_distributions_transformations.py
"""
import numpy as np
from scipy import stats
from sklearn.preprocessing import PowerTransformer

rng = np.random.default_rng(7)

# Continuous uniform U(a, b): candies sold per day uniformly between 10 and 40
a, b = 10, 40
U = stats.uniform(loc=a, scale=b - a)
print(f"U(10,40): mean={U.mean()}, var={U.var():.2f} (=(b-a)^2/12={(b-a)**2/12:.2f}), "
      f"P(15<=X<=30)={U.cdf(30) - U.cdf(15):.3f}, P(X>=20)={1 - U.cdf(20):.3f}")
# Discrete uniform: fair die
die = stats.randint(1, 7)
print(f"die: mean={die.mean()}, var={die.var():.3f} (=(n^2-1)/12 with n=6)")

# Bernoulli(p=0.6): mean p, var p(1-p), median/mode
B = stats.bernoulli(0.6)
print(f"Bernoulli(0.6): mean={B.mean()}, var={B.var():.2f}, median={B.median()}")

def qq_r(x):
    """Correlation of a normal QQ-plot: close to 1 means close to normal."""
    return stats.probplot(x, dist="norm")[1][2]

# Log-normal: log(X) is normal
x = rng.lognormal(mean=10, sigma=0.8, size=5000)  # e.g. incomes
print(f"\nlognormal: skew={stats.skew(x):.2f}, QQ r={qq_r(x):.3f}; log(x): skew={stats.skew(np.log(x)):.2f}, QQ r={qq_r(np.log(x)):.3f}")

# Pareto (power law, 80/20 pattern): alpha=1.16 gives roughly 80/20
alpha = 1.16
w = (rng.pareto(alpha, 100_000) + 1) * 1000
w_sorted = np.sort(w)[::-1]
top20_share = w_sorted[: len(w) // 5].sum() / w.sum()
print(f"Pareto(alpha={alpha}): top 20% hold {top20_share:.0%} of the total (heavy tail; finite-sample estimate)")
# Power law looks linear on a log-log survival plot
vals = np.sort(w)
surv = 1 - np.arange(len(vals)) / len(vals)
slope = np.polyfit(np.log(vals[:-10]), np.log(surv[:-10]), 1)[0]
print(f"log-log survival slope ≈ {slope:.2f} (theory: -alpha = {-alpha})")

# Box-Cox (positive data) and Yeo-Johnson (any sign) transformations
bc, lam = stats.boxcox(x)
print(f"\nBox-Cox lambda={lam:.3f} (≈0 means log), QQ r after={qq_r(bc):.3f}")
pt = PowerTransformer(method="yeo-johnson")
yj = pt.fit_transform((x - x.mean()).reshape(-1, 1)).ravel()
print(f"Yeo-Johnson on centred data (has negatives): skew {stats.skew(x):.2f} -> {stats.skew(yj):.2f}")

# PDF is the derivative (slope) of the CDF
xs = 1.0
h = 1e-5
num_slope = (stats.norm.cdf(xs + h) - stats.norm.cdf(xs - h)) / (2 * h)
print(f"\nnormal: pdf(1)={stats.norm.pdf(xs):.5f}, slope of cdf at 1={num_slope:.5f}")
assert abs(num_slope - stats.norm.pdf(xs)) < 1e-6
