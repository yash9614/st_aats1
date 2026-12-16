"""Round 4 worked examples, part 1: descriptive statistics, distributions and sampling
(Practical Statistics for Data Scientists, 2nd ed., chapters 1-2). Numbers are written out step by step in
worked_examples_book_round4.md.
Run: python code/20_worked_examples_descriptive.py
"""
import numpy as np
import pandas as pd
from scipy import stats

def hdr(s): print("\n== " + s)

# 1) Location estimates: mean, 10% trimmed mean, median, weighted mean / median
hdr("1 location estimates")
sales = np.array([120, 135, 128, 140, 132, 125, 138, 130, 145, 900], float)
s_sorted = np.sort(sales)
trim = s_sorted[1:-1]                        # drop 1 of 10 at each end = 10%
print(f"mean={sales.mean():.1f}  median={np.median(sales)}  10% trimmed mean={trim.mean():.3f}")
pop = np.array([0.7, 2.1, 3.0, 5.8, 6.4, 9.7, 12.9, 19.4, 29.0, 39.5])   # state populations (millions, illustrative)
rate = np.array([3.1, 2.0, 4.4, 5.7, 3.6, 5.3, 6.8, 4.0, 7.1, 5.6])
print(f"mean rate={rate.mean():.2f}  weighted mean={np.average(rate, weights=pop):.2f}")
o = np.argsort(rate); cw = np.cumsum(pop[o]) / pop.sum()
wmed = rate[o][np.searchsorted(cw, 0.5)]
print(f"median rate={np.median(rate)}  weighted median={wmed}  (cumulative weights {np.round(cw, 3).tolist()})")
assert round(sales.mean(), 1) == 209.3 and trim.mean() == 134.125

# 2) Variability: SD, MAD (and 1.4826*MAD), IQR, range
hdr("2 variability")
x = np.array([23, 25, 27, 24, 26, 25, 28, 22, 24, 60], float)
sd = x.std(ddof=1); mad = np.median(np.abs(x - np.median(x)))
q1, q3 = np.percentile(x, [25, 75])
print(f"mean={x.mean():.1f} SD={sd:.2f} median={np.median(x)} MAD={mad} 1.4826*MAD={1.4826*mad:.2f} "
      f"IQR={q3-q1} range={x.max()-x.min()}")

# 3) Frequency table and the effect of bin width
hdr("3 frequency table")
ages = np.array([19, 22, 23, 25, 27, 28, 29, 31, 33, 34, 35, 36, 38, 41, 43, 45, 48, 52, 57, 63])
for bins in ([0, 25, 35, 45, 70], [0, 20, 30, 40, 50, 60, 70]):
    cnt, edges = np.histogram(ages, bins=bins)
    print(f"bins {bins}: counts {cnt.tolist()}")

# 4) Correlation caveats: linear vs monotone vs outlier
hdr("4 correlation")
xa = np.linspace(-3, 3, 13); ya = xa ** 2
print(f"parabola: Pearson r={stats.pearsonr(xa, ya)[0]:.3f}, Spearman rho={stats.spearmanr(xa, ya)[0]:.3f} (both miss the U shape)")
xb = np.arange(1, 11); yb = 2 * xb + np.array([0, 1, -1, 0.5, -0.5, 0, 1, -1, 0.5, 0])
yb_out = yb.copy(); yb_out[-1] = -15
print(f"clean: r={stats.pearsonr(xb, yb)[0]:.3f}; one point moved to -15: r={stats.pearsonr(xb, yb_out)[0]:.3f}, "
      f"Spearman rho={stats.spearmanr(xb, yb_out)[0]:.3f}")

# 5) Expected value of an offer
hdr("5 expected value")
vals = np.array([300, 50, 0]); probs = np.array([0.05, 0.15, 0.80])
print(f"EV = {np.sum(vals*probs):.2f}")

# 6) Contingency table: row percentages and an association measure
hdr("6 contingency table")
ct = pd.DataFrame([[120, 30], [60, 90]], index=["web", "app"], columns=["no_buy", "buy"])
pct = ct.div(ct.sum(axis=1), axis=0) * 100
chi2 = stats.chi2_contingency(ct, correction=False)[0]
cramer_v = np.sqrt(chi2 / (ct.values.sum() * (min(ct.shape) - 1)))
print(ct.to_string()); print(pct.round(1).to_string())
print(f"chi2={chi2:.2f}, Cramer's V={cramer_v:.3f}")

# 7) Bootstrap percentile CI for a median (B=5000)
hdr("7 bootstrap median CI")
rng = np.random.default_rng(4)
data = stats.lognorm(s=0.6, scale=50).rvs(size=200, random_state=rng)
boots = np.array([np.median(rng.choice(data, data.size, replace=True)) for _ in range(5000)])
lo, hi = np.percentile(boots, [2.5, 97.5])
print(f"n=200, median={np.median(data):.2f}, bootstrap SE={boots.std(ddof=1):.2f}, 95% percentile CI=({lo:.2f}, {hi:.2f})")
print(f"SE of the mean for comparison: s/sqrt(n)={data.std(ddof=1)/np.sqrt(data.size):.2f}")

# 8) How SE shrinks with n; CI width
hdr("8 SE and sample size")
for n_ in (100, 400, 1600):
    print(f"n={n_:5d}: SE factor 1/sqrt(n)={1/np.sqrt(n_):.4f}")
print("to halve the SE you need 4x the data; to cut it to 1/10 you need 100x")

# 9) Binomial, Poisson, exponential, Weibull
hdr("9 distributions")
print(f"binomial n=20 p=0.3: P(X=6)={stats.binom.pmf(6, 20, 0.3):.4f}, P(X>=10)={stats.binom.sf(9, 20, 0.3):.4f}, "
      f"mean={20*0.3}, sd={np.sqrt(20*0.3*0.7):.3f}")
lam = 4
print(f"Poisson lambda=4: P(X=0)={stats.poisson.pmf(0, lam):.4f}, P(X<=2)={stats.poisson.cdf(2, lam):.4f}, P(X>=8)={stats.poisson.sf(7, lam):.4f}")
print(f"exponential mean wait 1/4 h: P(wait>30 min)={np.exp(-4*0.5):.4f}; memoryless P(wait>1.5h | waited 1h)={np.exp(-4*0.5):.4f}")
for beta in (0.8, 1.0, 2.5):
    print(f"Weibull beta={beta}: P(T>1)={stats.weibull_min.sf(1.0, beta):.3f}, P(T>2)={stats.weibull_min.sf(2.0, beta):.3f}")

# 10) Long tails: normal vs t(3) tail probabilities at 4 SD
hdr("10 long tails")
for name, d, sd_ in (("normal", stats.norm(), 1), ("t(3) (scaled to SD 1)", stats.t(3), np.sqrt(3))):
    print(f"{name}: P(|X| > 4 SD) = {2*d.sf(4*sd_):.5f}")

# 11) Sample bias: non-response simulation
hdr("11 non-response bias")
rng = np.random.default_rng(7)
N = 100000
satisfaction = rng.normal(6, 2, N).clip(0, 10)
respond = rng.random(N) < 1 / (1 + np.exp(-(satisfaction - 6)))   # happy customers answer more often
print(f"true mean={satisfaction.mean():.2f}; mean among respondents={satisfaction[respond].mean():.2f} "
      f"(response rate {respond.mean():.2f}); a bigger sample would not remove this bias")

# 12) CLT: skewness of sample means
hdr("12 CLT")
rng = np.random.default_rng(1)
for n_ in (1, 5, 30, 100):
    means = rng.exponential(1, size=(20000, n_)).mean(axis=1)
    print(f"n={n_:3d}: skewness of sample means={stats.skew(means):.3f}, SD={means.std():.3f} (theory {1/np.sqrt(n_):.3f})")
