"""Chapter 2: common distributions with scipy.stats (pmf/pdf, cdf, quantiles).

Run: python code/02_distributions.py
"""
import numpy as np
from scipy import stats

rng = np.random.default_rng(0)

# Normal and z-scores
print("P(-1<Z<1) =", round(stats.norm.cdf(1) - stats.norm.cdf(-1), 4))
print("z for 97.5th percentile =", round(stats.norm.ppf(0.975), 4))

# Student's t has thicker tails than the normal; converges as df grows
for df in (2, 10, 30, 1000):
    print(f"t({df:>4}) 97.5% quantile = {stats.t.ppf(0.975, df):.3f}")

# Binomial: P(exactly 2 sales in 5 calls, p=0.1) and P(<=2)
print("Binom pmf(2;5,0.1) =", round(stats.binom.pmf(2, 5, 0.1), 4))
print("Binom cdf(2;5,0.1) =", round(stats.binom.cdf(2, 5, 0.1), 4))
# Normal approximation works when n*p and n*(1-p) are both large enough
n, p = 1000, 0.3
exact = stats.binom.cdf(320, n, p)
approx = stats.norm.cdf(320.5, n * p, np.sqrt(n * p * (1 - p)))
print(f"Binomial vs normal approx (n=1000): {exact:.4f} vs {approx:.4f}")

# Poisson (events per interval), exponential (time between events), Weibull (changing rate)
lam = 2.0
print("Poisson P(X=0; lam=2) =", round(stats.poisson.pmf(0, lam), 4))
print("Exponential mean wait (rate 0.2/min) =", stats.expon(scale=1 / 0.2).mean(), "min")
w = stats.weibull_min(c=1.5, scale=5000)  # c>1: failure rate rises with age
print("Weibull P(failure before 2000h) =", round(w.cdf(2000), 4))

# Chi-square and F reference distributions (critical values)
print("chi2(df=3) 95% critical =", round(stats.chi2.ppf(0.95, 3), 3))
print("F(3, 16) 95% critical   =", round(stats.f.ppf(0.95, 3, 16), 3))

# Long tails: QQ-style check via skewness/kurtosis of normal vs t(3) samples
z = rng.normal(size=5000)
t3 = rng.standard_t(3, size=5000)
print(f"excess kurtosis normal={stats.kurtosis(z):.2f}, t(3)={stats.kurtosis(t3):.2f}")
(osm, osr), (slope, intercept, r) = stats.probplot(z, dist="norm")
print(f"QQ-plot correlation for normal sample r={r:.4f}")
