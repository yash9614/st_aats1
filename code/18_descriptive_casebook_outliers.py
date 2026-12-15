"""Descriptive statistics casebook: comparing groups, outliers (z-score masking vs IQR), log transform,
kurtosis, coefficient of variation, and Simpson's paradox.

Use cases adapted from krishnaik06/The-Grand-Complete-Data-Science-Materials, "Complete Statistics"
(Final Stats Intrerview Q&A.pdf, Stats_Practicals.ipynb, stats1.pdf); numbers recomputed.
Run: python code/18_descriptive_casebook_outliers.py
"""
import numpy as np
import pandas as pd
from scipy import stats

# 1) Regional monthly sales: mean, population vs sample SD, coefficient of variation
sales = {"North": [12, 15, 14, 13, 17, 19, 20], "South": [22, 21, 20, 23, 25, 26, 28], "West": [32, 30, 31, 29, 30, 33, 35]}
print("region  mean   pop_var  pop_sd  sample_sd  CV")
for r, v in sales.items():
    v = np.array(v, float)
    print(f"{r:6s} {v.mean():6.2f} {v.var():8.2f} {v.std():7.2f} {v.std(ddof=1):9.2f}  {v.std(ddof=1)/v.mean():.3f}")
north = np.array(sales["North"], float)
assert round(north.var(), 2) == 7.92  # (the source PDF reports 8.96, which is a slip)

# 2) Hospital recovery times: median, range, IQR (quartile method matters for small n)
rec = {"A": [5, 6, 4, 5, 7, 5, 6], "B": [7, 8, 7, 9, 8, 7, 9], "C": [5, 7, 6, 5, 6, 6, 5]}
for g, v in rec.items():
    q_lin = np.percentile(v, [25, 75])                       # numpy default (linear)
    q_n1 = np.percentile(v, [25, 75], method="weibull")      # (n+1)p rule used in many textbooks
    print(f"group {g}: median={np.median(v)}, range={max(v)-min(v)}, IQR linear={q_lin[1]-q_lin[0]}, IQR (n+1)={q_n1[1]-q_n1[0]}")

# 3) Page-load times with one server glitch
load = np.array([3, 2.5, 2.8, 3.1, 15])
print(f"\nload mean with outlier={load.mean():.2f}, without={load[:-1].mean():.3f}, median={np.median(load)}")
print(f"skew raw={stats.skew(load):.2f}, skew of ln(x)={stats.skew(np.log(load)):.2f}"
      " -> a log transform barely helps with ONE gross outlier; investigate it (glitch?) and report the median")

# 4) Outliers: z-score vs IQR on the dataset from Stats_Practicals.ipynb
data = np.array([11, 10, 12, 14, 12, 15, 14, 13, 15, 102, 12, 14, 17, 19, 107, 10, 13, 12, 14, 12, 108,
                 12, 11, 14, 13, 15, 10, 15, 12, 10, 14, 13, 15, 10])
z = (data - data.mean()) / data.std()
z_out = data[np.abs(z) > 3]
q1, q3 = np.percentile(data, [25, 75]); iqr = q3 - q1
iqr_out = data[(data < q1 - 1.5 * iqr) | (data > q3 + 1.5 * iqr)]
med = np.median(data); mad = stats.median_abs_deviation(data, scale="normal")
mz_out = data[np.abs((data - med) / mad) > 3.5]
clean = data[data < 50]
print(f"\nmean/SD with outliers = {data.mean():.1f}/{data.std():.1f}; without = {clean.mean():.1f}/{clean.std():.1f}")
print(f"z>3 flags {sorted(z_out.tolist())}, but their z-scores are only {np.round(np.sort(z[np.abs(z) > 3]), 2).tolist()}")
print("  (masking: the outliers inflate the SD that judges them; one or two more and z>3 would miss them)")
more = np.append(data, [104, 106, 105])
zm = (more - more.mean()) / more.std()
print(f"  with 3 more large values, z>3 flags {int(np.sum(np.abs(zm) > 3))} of 6 large values")
print(f"IQR fences [{q1 - 1.5*iqr}, {q3 + 1.5*iqr}] flag {sorted(iqr_out.tolist())}")
print(f"robust (median/MAD) z>3.5 flags {sorted(mz_out.tolist())}")
assert set(iqr_out) == {102, 107, 108}

# 5) Kurtosis (tailedness) vs skewness
rng = np.random.default_rng(0)
for name, x in {"normal": rng.normal(size=20000), "uniform": rng.uniform(size=20000),
                "t(5)": rng.standard_t(5, 20000), "exponential": rng.exponential(size=20000)}.items():
    print(f"{name:12s} skew={stats.skew(x):+.2f} excess kurtosis={stats.kurtosis(x):+.2f}")

# 6) Mean vs median sensitivity (stats1.pdf style): adding 100 to [1,2,2,3,4,5]
small = np.array([1, 2, 2, 3, 4, 5]); big = np.append(small, 100)
print(f"\nmean {small.mean():.2f} -> {big.mean():.2f}; median {np.median(small)} -> {np.median(big)}")

# 7) Simpson's paradox: treatment looks worse overall but better in every subgroup
df = pd.DataFrame({
    "group": ["mild", "mild", "severe", "severe"],
    "treatment": ["new", "old", "new", "old"],
    "recovered": [81, 234, 192, 55], "patients": [87, 270, 263, 80]})
df["rate"] = df.recovered / df.patients
print("\n" + df.to_string(index=False))
overall = df.groupby("treatment")[["recovered", "patients"]].sum()
overall["rate"] = overall.recovered / overall.patients
print(overall.round(3).to_string())
sub = df.pivot(index="group", columns="treatment", values="rate")
assert (sub["new"] > sub["old"]).all() and overall.loc["new", "rate"] < overall.loc["old", "rate"]
print("-> 'new' wins in every severity group yet loses overall, because it was given mostly to severe cases (confounder).")
