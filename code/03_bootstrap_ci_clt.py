"""Chapter 2: sampling distribution, CLT, standard error, bootstrap confidence intervals.

Run: python code/03_bootstrap_ci_clt.py
"""
import numpy as np
from scipy import stats

rng = np.random.default_rng(1)
population = rng.exponential(scale=50_000, size=200_000)  # skewed "incomes"

# CLT: means of samples of size n are ~normal with SD = sigma/sqrt(n)
for n in (5, 20, 100):
    means = rng.choice(population, size=(5000, n)).mean(axis=1)
    print(f"n={n:3d}: SD of sample means={means.std():8.0f}  sigma/sqrt(n)={population.std()/np.sqrt(n):8.0f}  skew={stats.skew(means):.2f}")

# One observed sample
sample = rng.choice(population, size=200, replace=False)
se_formula = sample.std(ddof=1) / np.sqrt(sample.size)

# Bootstrap: resample WITH replacement, recompute the statistic
B = 5000
boot_means = np.array([rng.choice(sample, sample.size, replace=True).mean() for _ in range(B)])
boot_medians = np.array([np.median(rng.choice(sample, sample.size, replace=True)) for _ in range(B)])
print(f"\nSE of mean: formula={se_formula:.0f}  bootstrap={boot_means.std(ddof=1):.0f}")
print(f"Bootstrap bias of median = {boot_medians.mean() - np.median(sample):.1f}")

lo, hi = np.percentile(boot_means, [5, 95])
print(f"90% percentile-bootstrap CI for mean: ({lo:.0f}, {hi:.0f})")
t_lo, t_hi = stats.t.interval(0.90, sample.size - 1, loc=sample.mean(), scale=se_formula)
print(f"90% t-interval for mean:              ({t_lo:.0f}, {t_hi:.0f})")

# scipy's built-in bootstrap (BCa) for the median, where no simple formula exists
res = stats.bootstrap((sample,), np.median, confidence_level=0.90, n_resamples=3000, random_state=7)
print(f"90% BCa CI for median: ({res.confidence_interval.low:.0f}, {res.confidence_interval.high:.0f})")

# Coverage check: ~90% of t-intervals from repeated samples contain the true mean
true_mu = population.mean()
hits = 0
for _ in range(1000):
    s = rng.choice(population, 200)
    a, b = stats.t.interval(0.90, 199, loc=s.mean(), scale=s.std(ddof=1) / np.sqrt(200))
    hits += a <= true_mu <= b
print(f"Empirical coverage of 90% t-interval: {hits/1000:.3f}")
