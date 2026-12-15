"""Descriptive statistics extras: five-number summary with fences, skewness, covariance.

Based on the Krish Naik stats notes in yash9614/Nrish_Karik_SataDience (Stats/), re-worked with my own numbers.
Run: python code/11_descriptive_five_number_skew.py
"""
import numpy as np
from scipy import stats

data = np.array([1, 2, 2, 2, 3, 3, 4, 5, 5, 5, 6, 6, 6, 6, 7, 8, 8, 9, 27])
n = len(data)

# Percentile position using the (n+1) convention from the notes: position = p/100 * (n+1)
def pct_pos(p):
    return p / 100 * (n + 1)

q1, med, q3 = np.percentile(data, [25, 50, 75], method="weibull")  # 'weibull' = (n+1)p rule
iqr = q3 - q1
lower_fence, upper_fence = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"positions: Q1 at {pct_pos(25):.0f}th, Q3 at {pct_pos(75):.0f}th value (sorted)")
print(f"five-number summary: min={data.min()}, Q1={q1}, median={med}, Q3={q3}, max={data.max()}")
print(f"IQR={iqr}, fences=[{lower_fence}, {upper_fence}], outliers={data[(data < lower_fence) | (data > upper_fence)].tolist()}")
assert (q1, med, q3, lower_fence, upper_fence) == (3, 5, 7, -3, 13)

# Percentile rank of a value: (# values below x) / n * 100
x = 6
print(f"percentile rank of {x}: {np.sum(data < x) / n * 100:.1f}")

# Skewness: compare mean vs median and quartile gaps
rng = np.random.default_rng(0)
samples = {"symmetric (normal)": rng.normal(50, 10, 5000),
           "right-skewed (lognormal)": rng.lognormal(3, 0.6, 5000),
           "left-skewed (100 - lognormal)": 100 - rng.lognormal(3, 0.6, 5000)}
for name, s in samples.items():
    a, m, b = np.percentile(s, [25, 50, 75])
    print(f"{name:30s} skew={stats.skew(s):+.2f} mean-median={s.mean() - np.median(s):+.2f} "
          f"(Q3-Q2)-(Q2-Q1)={(b - m) - (m - a):+.2f}")

# Covariance and correlation: hours studied vs exam score
hours = np.array([2, 3, 4, 5, 6])
score = np.array([50, 60, 70, 80, 90])
cov = np.sum((hours - hours.mean()) * (score - score.mean())) / (len(hours) - 1)
print(f"\ncov(hours, score) = {cov}  (np.cov: {np.cov(hours, score)[0, 1]})")
print(f"Pearson r = {stats.pearsonr(hours, score).statistic:.3f}; cov(x, x) = var(x) = {np.cov(hours, hours)[0, 1]}")
assert cov == 25.0
# Covariance depends on units, correlation does not
print(f"cov with score in 0-1 scale = {np.cov(hours, score / 100)[0, 1]:.2f}, r unchanged = {stats.pearsonr(hours, score / 100).statistic:.3f}")
