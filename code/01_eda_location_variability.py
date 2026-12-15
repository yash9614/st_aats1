"""Chapter 1 (EDA): location and variability estimates, robust vs non-robust.

Run: python code/01_eda_location_variability.py
"""
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(42)
# Skewed "population-like" data plus two extreme values
x = np.concatenate([rng.lognormal(mean=1.5, sigma=0.6, size=48), [60.0, 85.0]])

summary = {
    "mean": np.mean(x),
    "median": np.median(x),
    "trimmed_mean_10pct": stats.trim_mean(x, 0.10),  # drops 10% from each end
    "weighted_mean": np.average(x, weights=rng.integers(1, 5, size=x.size)),
    "std (n-1)": np.std(x, ddof=1),
    "mean_abs_dev": np.mean(np.abs(x - x.mean())),
    "MAD (median abs dev, raw)": stats.median_abs_deviation(x),
    "MAD (scaled to sigma)": stats.median_abs_deviation(x, scale="normal"),
    "IQR": np.percentile(x, 75) - np.percentile(x, 25),
}
for k, v in summary.items():
    print(f"{k:28s} {v:8.3f}")

# Frequency table (binned) and percentiles, like a text histogram
s = pd.Series(x)
bins = pd.cut(s, bins=6)
print("\nFrequency table:")
print(bins.value_counts(sort=False).to_string())
print("\nPercentiles:", s.quantile([0.05, 0.25, 0.5, 0.75, 0.95]).round(2).to_dict())

# Correlation: Pearson vs Spearman (rank-based, robust to outliers)
a = rng.normal(size=200)
b = 0.6 * a + rng.normal(scale=0.8, size=200)
b[:3] += 15  # a few outliers
print(f"\nPearson r  = {stats.pearsonr(a, b).statistic:.3f}")
print(f"Spearman rho = {stats.spearmanr(a, b).statistic:.3f}")

# Expected value of a categorical outcome (book's subscription example idea)
values = np.array([300, 50, 0])
probs = np.array([0.05, 0.15, 0.80])
print(f"\nExpected value per signup = {np.dot(values, probs):.2f}")
assert abs(np.dot(values, probs) - 22.5) < 1e-9
