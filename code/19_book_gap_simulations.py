"""Practical Statistics for Data Scientists: simulations for concepts that are easy to state but worth seeing.

Vast search effect + target shuffling, regression to the mean, sampling designs (SRS vs stratified vs cluster vs
systematic), weighted median, failure-rate estimation (Poisson / exponential), and two-way ANOVA with interaction.
Run: python code/19_book_gap_simulations.py
"""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

rng = np.random.default_rng(11)

# 1) Vast search effect: test 200 random "features" against a random outcome
y = rng.normal(size=100)
X = rng.normal(size=(100, 200))
r = np.array([stats.pearsonr(X[:, j], y).statistic for j in range(200)])
p = np.array([stats.pearsonr(X[:, j], y).pvalue for j in range(200)])
print(f"vast search: {np.sum(p < 0.05)} of 200 pure-noise features 'significant' at 0.05; best |r|={np.abs(r).max():.3f}")
# Target shuffling: compare the best |r| with the best |r| after shuffling the target many times
null_best = [max(abs(stats.pearsonr(X[:, j], rng.permutation(y)).statistic) for j in range(200)) for _ in range(100)]
print(f"target shuffling: share of shuffles whose best |r| beats ours = {np.mean(np.array(null_best) >= np.abs(r).max()):.2f} (so the 'discovery' is noise)")

# 2) Regression to the mean: skill + luck; top 10% in season 1 regress in season 2
skill = rng.normal(0, 1, 5000)
s1 = skill + rng.normal(0, 1, 5000); s2 = skill + rng.normal(0, 1, 5000)
top = s1 > np.quantile(s1, 0.9)
print(f"\nregression to the mean: top-10% mean season1={s1[top].mean():.2f}, season2={s2[top].mean():.2f} (expected ≈ half, since skill share = 0.5)")

# 3) Sampling designs: estimate a population mean with n=200
regions = np.repeat(np.arange(4), [10000, 6000, 3000, 1000])
pop = np.choose(regions, [50, 70, 90, 150]) + rng.normal(0, 10, regions.size)
# 200 clusters (e.g. stores) of 100 people; people in the same store are alike (same region)
pop_by_cluster = pop  # pop is ordered by region, so consecutive blocks of 100 are homogeneous clusters
def srs(): return rng.choice(pop, 200, replace=False).mean()
def stratified():
    est = 0.0
    for g in range(4):
        sub = pop[regions == g]; n_g = round(200 * sub.size / pop.size)
        est += sub.size / pop.size * rng.choice(sub, n_g, replace=False).mean()
    return est
def cluster():                                                         # 2 random clusters, all members
    cs = rng.choice(200, 2, replace=False)
    return np.concatenate([pop_by_cluster[c*100:(c+1)*100] for c in cs]).mean()
def systematic():
    k = pop.size // 200; start = rng.integers(k); return pop[start::k][:200].mean()
print(f"\ntrue mean={pop.mean():.2f}")
for name, fn in (("simple random", srs), ("stratified", stratified), ("cluster (2 clusters)", cluster), ("systematic (sorted list!)", systematic)):
    est = np.array([fn() for _ in range(2000)])
    print(f"{name:26s} mean est={est.mean():7.2f}  SE={est.std():.2f}")
print("  stratified < SRS SE; homogeneous clusters inflate the SE; systematic on a sorted list acts like implicit stratification")

# 4) Weighted median (e.g. state murder rate weighted by population)
rate = np.array([5.7, 2.8, 4.7, 5.6, 4.4, 2.8, 2.4, 5.8, 5.8, 5.7])
popn = np.array([4.8, 0.7, 6.4, 2.9, 37.3, 5.0, 3.6, 0.9, 18.8, 9.7])  # millions (illustrative)
order = np.argsort(rate); cw = np.cumsum(popn[order])
wmed = rate[order][np.searchsorted(cw, cw[-1] / 2)]
print(f"\nmedian rate={np.median(rate)}, weighted median={wmed}, mean={rate.mean():.2f}, weighted mean={np.average(rate, weights=popn):.2f}")

# 5) Estimating a failure rate: 3 failures in 1,200 device-hours
k_fail, hours = 3, 1200
lam_hat = k_fail / hours
lo = stats.chi2.ppf(0.025, 2 * k_fail) / (2 * hours); hi = stats.chi2.ppf(0.975, 2 * (k_fail + 1)) / (2 * hours)
print(f"\nfailure rate={lam_hat*1000:.2f} per 1000h, exact 95% CI=({lo*1000:.2f}, {hi*1000:.2f}); MTBF={1/lam_hat:.0f}h")
print(f"P(no failure in next 100h) = exp(-lam*100) = {np.exp(-lam_hat*100):.3f}")
# With zero failures, the 'rule of three': 95% upper bound ≈ 3 / exposure
print(f"0 failures in 1200h -> 95% upper bound ≈ {3/1200*1000:.2f} per 1000h (exact {stats.chi2.ppf(0.95, 2)/(2*1200)*1000:.2f})")

# 6) Two-way ANOVA with interaction: page design x device
rows = []
for design in ("A", "B"):
    for device in ("desktop", "mobile"):
        mu = 60 + (8 if design == "B" else 0) + (-5 if device == "mobile" else 0) + (10 if (design, device) == ("B", "mobile") else 0)
        rows += [(design, device, v) for v in rng.normal(mu, 6, 25)]
d = pd.DataFrame(rows, columns=["design", "device", "time"])
print("\n" + anova_lm(smf.ols("time ~ C(design) * C(device)", d).fit(), typ=2).round(4).to_string())
print(d.groupby(["design", "device"]).time.mean().unstack().round(1).to_string())
