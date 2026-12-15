"""Inferential statistics casebook: z, t, proportion, chi-square, ANOVA (by hand vs scipy), regression, A/B.

Problems adapted from krishnaik06/The-Grand-Complete-Data-Science-Materials, "Complete Statistics" folder
(Final Stats Intrerview Q&A.pdf, stats2-5.pdf, Hypothesis_Testing.ipynb). Numbers recomputed; see
stats_casebook_worked_problems.md for the corrections made to the source.
Run: python code/17_casebook_inferential_tests.py
"""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.proportion import proportions_ztest

def verdict(p, alpha=0.05):
    return "reject H0" if p < alpha else "fail to reject H0"

# 1) Two-tailed z-test: claimed mean 52, n=100, xbar=54, s=10 (n large, so z is fine)
z = (54 - 52) / (10 / np.sqrt(100))
p_two = 2 * stats.norm.sf(abs(z))
print(f"1) z={z:.2f}, two-tailed p={p_two:.4f} -> {verdict(p_two)} (one-tailed p would be {stats.norm.sf(z):.4f})")
assert round(z, 2) == 2.0 and round(p_two, 4) == 0.0455

# 2) Confidence intervals: exam scores, xbar=520
lo, hi = stats.norm.interval(0.95, loc=520, scale=100 / np.sqrt(25))
print(f"2a) 95% z-CI (sigma=100 known, n=25): ({lo:.1f}, {hi:.1f})")
assert (round(lo, 1), round(hi, 1)) == (480.8, 559.2)
tlo, thi = stats.t.interval(0.95, df=24, loc=520, scale=80 / np.sqrt(25))
print(f"2b) 95% t-CI (s=80, n=25, df=24, t*={stats.t.ppf(0.975, 24):.3f}): ({tlo:.1f}, {thi:.1f})")

# 3) One-proportion z-test: claim 70% own a smartphone; 130 of 200 sampled do
zp, pp = proportions_ztest(count=130, nobs=200, value=0.70, prop_var=0.70)
print(f"3) one-proportion z={zp:.3f}, p={pp:.4f} -> {verdict(pp)}")

# 4) Chi-square goodness of fit: expected age mix 20% / 30% / 50%, observed in n=500
obs = np.array([121, 288, 91])
exp = np.array([0.20, 0.30, 0.50]) * obs.sum()
chi2, p = stats.chisquare(obs, exp)
print(f"4) GOF chi2={chi2:.2f}, df=2, crit={stats.chi2.ppf(0.95, 2):.3f}, p={p:.2e} -> {verdict(p)}")
assert abs(chi2 - ((121-100)**2/100 + (288-150)**2/150 + (91-250)**2/250)) < 1e-9

# 5) Chi-square test of independence on the seaborn 'tips' counts (sex x smoker), by hand vs scipy
tips = pd.DataFrame([[97, 60], [54, 33]], index=["Male", "Female"], columns=["No", "Yes"])
E = np.outer(tips.sum(axis=1), tips.sum(axis=0)) / tips.values.sum()
chi_manual = ((tips.values - E) ** 2 / E).sum()
chi_yates, p_yates, _, _ = stats.chi2_contingency(tips)               # default: Yates correction for 2x2
chi_plain, p_plain, _, _ = stats.chi2_contingency(tips, correction=False)
print(f"5) tips: manual chi2={chi_manual:.4f} == scipy(correction=False) {chi_plain:.4f}; "
      f"scipy default (Yates) {chi_yates:.4f}; p={p_plain:.3f} -> {verdict(p_plain)}")
assert abs(chi_manual - chi_plain) < 1e-12

# 6) Gender x product preference
obs2 = np.array([[30, 20], [25, 25]])
c2, p2, _, _ = stats.chi2_contingency(obs2, correction=False)
print(f"6) gender x product chi2={c2:.3f}, p={p2:.3f} -> {verdict(p2)}")

# 7) One-way ANOVA by hand vs scipy: three drug doses, 7 patients each (N=21, k=3)
groups = {"0mg": [9, 8, 7, 8, 8, 9, 8], "50mg": [7, 6, 6, 7, 8, 7, 6], "100mg": [4, 3, 2, 3, 4, 3, 2]}
allv = np.concatenate([np.array(g, float) for g in groups.values()]); grand = allv.mean()
ssb = sum(len(g) * (np.mean(g) - grand) ** 2 for g in groups.values())
ssw = sum(((np.array(g) - np.mean(g)) ** 2).sum() for g in groups.values())
k, N = len(groups), len(allv)
F = (ssb / (k - 1)) / (ssw / (N - k))
print(f"7) ANOVA table: SSB={ssb:.2f} (df={k-1}), SSW={ssw:.2f} (df={N-k}), SST={ssb+ssw:.2f}; "
      f"F={F:.2f}, F_crit(2,18)={stats.f.ppf(0.95, 2, 18):.4f}")
Fs, pF = stats.f_oneway(*groups.values())
assert abs(F - Fs) < 1e-9
print(f"   scipy F={Fs:.2f}, p={pF:.2e} -> {verdict(pF)}")

# 8) Fertilizer ANOVA + Tukey HSD post-hoc to find WHICH groups differ
rng = np.random.default_rng(3)
fert = {"A": rng.normal(20, 2, 10), "B": rng.normal(22, 2, 10), "C": rng.normal(25, 2, 10)}
print(f"8) fertilizer ANOVA p={stats.f_oneway(*fert.values()).pvalue:.2e}")
tk = stats.tukey_hsd(*fert.values())
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    print(f"   Tukey {'ABC'[i]} vs {'ABC'[j]}: p={tk.pvalue[i, j]:.4f}")

# 9) Paired t-test: stamina before/after an energy drink (15 people)
before = np.array([40, 42, 38, 45, 41, 39, 44, 43, 40, 37, 46, 42, 41, 39, 44])
after = before + np.array([2, 1, 3, 0, 2, 1, 2, -1, 3, 2, 1, 2, 0, 1, 2])
t, pt = stats.ttest_rel(after, before)
print(f"9) paired t={t:.3f}, df=14, p={pt:.5f} -> {verdict(pt)}")

# 10) Regression: does time on site predict spend? (slope t-test)
time_spent = rng.uniform(1, 30, 100)
spend = 5 + 2.5 * time_spent + rng.normal(0, 12, 100)
ols = sm.OLS(spend, sm.add_constant(time_spent)).fit()
print(f"10) slope={ols.params[1]:.3f} (SE {ols.bse[1]:.3f}), p={ols.pvalues[1]:.2e}, R2={ols.rsquared:.3f} -> {verdict(ols.pvalues[1])}")

# 11) Industry-style A/B test (old vs new page design): Welch t on time, chi-square on purchases
A_time = np.array([3, 5, 4, 6, 5, 5, 6, 4]); B_time = np.array([6, 7, 7, 7, 8, 6, 7, 8])
A_buy = np.array([0, 1, 0, 1, 1, 0, 0, 1]); B_buy = np.array([1, 1, 1, 1, 1, 1, 0, 1])
tw = stats.ttest_ind(B_time, A_time, equal_var=False)
print(f"11) time: meanA={A_time.mean():.2f} sdA={A_time.std(ddof=1):.3f}, meanB={B_time.mean():.2f} sdB={B_time.std(ddof=1):.3f}, "
      f"Welch t={tw.statistic:.2f}, p={tw.pvalue:.5f}")
table = np.array([[np.sum(A_buy == 0), np.sum(A_buy == 1)], [np.sum(B_buy == 0), np.sum(B_buy == 1)]])
cp, pp_, _, _ = stats.chi2_contingency(table, correction=False)
cy, py_, _, _ = stats.chi2_contingency(table)
fe = stats.fisher_exact(table).pvalue
print(f"    purchases {table.tolist()}: chi2={cp:.3f} (p={pp_:.3f}), Yates chi2={cy:.3f} (p={py_:.3f}), Fisher exact p={fe:.3f}")
print("    -> time difference significant; purchase difference not significant with n=16 (expected counts < 5, so prefer Fisher)")
