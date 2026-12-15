"""Worked z-test and t-test examples (one- and two-tailed), with critical values and p-values.

Examples follow the style of the Krish Naik notes (Stats/3-Z+test.pdf, 4.0-student t, 6.0-z vs t), numbers are my own.
Run: python code/12_z_t_tests_worked_examples.py
"""
import numpy as np
from scipy import stats
from statsmodels.stats.weightstats import ztest

# Example 1 (two-tailed z-test): mean height claimed 168 cm; sample n=36, xbar=169.5, sigma=3.9 (known)
mu0, xbar, sigma, n, alpha = 168, 169.5, 3.9, 36, 0.05
z = (xbar - mu0) / (sigma / np.sqrt(n))
p = 2 * (1 - stats.norm.cdf(abs(z)))
crit = stats.norm.ppf(1 - alpha / 2)
print(f"Ex1: z={z:.2f}, critical=±{crit:.2f}, p={p:.4f} -> {'reject' if p < alpha else 'fail to reject'} H0")
assert round(z, 2) == 2.31

# Example 2 (one-tailed, left): bulbs claimed to last 5 years; n=40, xbar=4.8, sigma=0.5, alpha=0.02
mu0, xbar, sigma, n, alpha = 5, 4.8, 0.5, 40, 0.02
z = (xbar - mu0) / (sigma / np.sqrt(n))
p = stats.norm.cdf(z)
print(f"Ex2: z={z:.2f}, critical={stats.norm.ppf(alpha):.2f}, p={p:.4f} -> {'reject' if p < alpha else 'fail to reject'} H0")

# Example 3 (one-sample t-test, sigma unknown, n<30): 12 delivery times, claim mean = 30 min
times = np.array([31, 29, 35, 33, 30, 34, 32, 36, 28, 33, 34, 31])
t = stats.ttest_1samp(times, 30)
print(f"Ex3: t={t.statistic:.2f}, df={len(times)-1}, p={t.pvalue:.4f}, t-crit=±{stats.t.ppf(0.975, len(times)-1):.3f}")

# Example 4: z-test on raw data with statsmodels (large sample)
rng = np.random.default_rng(1)
sample = rng.normal(101.2, 15, 200)
zs, pz = ztest(sample, value=100)
print(f"Ex4: statsmodels ztest z={zs:.2f}, p={pz:.4f} -> {'reject' if pz < 0.05 else 'fail to reject'} H0 (mu=100)")

# Example 5: paired t-test (before/after training) and two-sample Welch t-test
before = np.array([62, 70, 58, 65, 72, 68, 60, 66])
after = before + np.array([4, 3, 6, 2, 5, 1, 4, 3])
print(f"Ex5: paired t p={stats.ttest_rel(after, before).pvalue:.5f}; "
      f"Welch p={stats.ttest_ind(after, before, equal_var=False).pvalue:.4f} (ignores pairing, much weaker)")

# Decision rule: z when sigma known and n >= 30, otherwise t (t -> z as df grows)
for df in (5, 30, 100):
    print(f"t crit (df={df:3d}) = {stats.t.ppf(0.975, df):.3f} vs z = 1.960")

# Point estimate vs interval estimate
ci = stats.t.interval(0.95, len(times) - 1, loc=times.mean(), scale=stats.sem(times))
print(f"point estimate={times.mean():.2f}, 95% CI=({ci[0]:.2f}, {ci[1]:.2f})")
