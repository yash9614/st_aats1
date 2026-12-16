"""Round 4 worked examples, part 2: experiments, significance tests and regression
(Practical Statistics for Data Scientists, 2nd ed., chapters 3-4).
Run: python code/21_worked_examples_inference.py
"""
import itertools
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

def hdr(s): print("\n== " + s)

# 1) Two-proportion z-test for an A/B test + CI for the lift
hdr("1 A/B two-proportion test")
nA, xA, nB, xB = 5000, 210, 5000, 260
pA, pB = xA / nA, xB / nB
pp = (xA + xB) / (nA + nB)
z = (pB - pA) / np.sqrt(pp * (1 - pp) * (1 / nA + 1 / nB))
p = 2 * stats.norm.sf(abs(z))
se_unpooled = np.sqrt(pA * (1 - pA) / nA + pB * (1 - pB) / nB)
print(f"pA={pA:.4f}, pB={pB:.4f}, diff={pB-pA:.4f} (relative lift {(pB/pA-1)*100:.1f}%), z={z:.3f}, p={p:.4f}")
print(f"95% CI for difference: ({pB-pA-1.96*se_unpooled:.4f}, {pB-pA+1.96*se_unpooled:.4f})")

# 2) Sample size for that A/B test
hdr("2 sample size / power")
es = proportion_effectsize(0.052, 0.042)
n_per_arm = NormalIndPower().solve_power(es, power=0.8, alpha=0.05, alternative="two-sided")
print(f"detect 4.2% -> 5.2% conversion, 80% power, alpha 0.05: n per arm = {np.ceil(n_per_arm):.0f}")
es2 = proportion_effectsize(0.047, 0.042)
print(f"detect 4.2% -> 4.7%: n per arm = {np.ceil(NormalIndPower().solve_power(es2, power=0.8, alpha=0.05)):.0f}")

# 3) Exhaustive vs random permutation test (small samples)
hdr("3 permutation test")
a = np.array([12, 15, 14, 18]); b = np.array([9, 11, 13, 10])
obs = a.mean() - b.mean()
pool = np.concatenate([a, b])
diffs = []
for idx in itertools.combinations(range(8), 4):
    ga = pool[list(idx)]; gb = np.delete(pool, list(idx))
    diffs.append(ga.mean() - gb.mean())
diffs = np.array(diffs)
p_ex = np.mean(np.abs(diffs) >= abs(obs) - 1e-12)
rng = np.random.default_rng(0)
rand = []
for _ in range(5000):
    s = rng.permutation(pool); rand.append(s[:4].mean() - s[4:].mean())
p_rand = (np.sum(np.abs(rand) >= abs(obs) - 1e-12) + 1) / 5001
print(f"observed diff={obs}, exhaustive splits={len(diffs)} (C(8,4)=70), two-sided p={p_ex:.4f}; random permutation p={p_rand:.4f}")

# 4) Multiple testing: family-wise error and corrections
hdr("4 multiple testing")
for m in (1, 5, 20, 100):
    print(f"{m:3d} independent tests at 0.05: P(at least one false positive)={1-0.95**m:.3f}; Bonferroni per-test alpha={0.05/m:.5f}")
pvals = np.array([0.001, 0.008, 0.020, 0.041, 0.045, 0.09, 0.30, 0.55])
m = len(pvals)
bonf = np.minimum(pvals * m, 1)
order = np.argsort(pvals)
holm = np.empty(m); run = 0
for rank, i in enumerate(order):
    run = max(run, (m - rank) * pvals[i]); holm[i] = min(run, 1)
bh = np.empty(m); prev = 1
for rank in range(m - 1, -1, -1):
    i = order[rank]; prev = min(prev, pvals[i] * m / (rank + 1)); bh[i] = prev
print(pd.DataFrame({"p": pvals, "bonferroni": bonf.round(3), "holm": holm.round(3), "BH(FDR)": bh.round(3)}).to_string())

# 5) One-way ANOVA with effect size, two-way ANOVA variance components
hdr("5 ANOVA")
g = {"A": [23, 25, 21, 24, 22], "B": [28, 30, 27, 29, 26], "C": [24, 26, 25, 23, 27]}
F, pF = stats.f_oneway(*g.values())
allv = np.concatenate(list(g.values())); grand = allv.mean()
ssb = sum(len(v) * (np.mean(v) - grand) ** 2 for v in g.values()); sst = ((allv - grand) ** 2).sum()
print(f"F={F:.2f}, p={pF:.5f}, eta^2 = SSB/SST = {ssb/sst:.3f}")
tk = stats.tukey_hsd(*g.values())
print(f"Tukey p-values: A-B {tk.pvalue[0,1]:.4f}, A-C {tk.pvalue[0,2]:.4f}, B-C {tk.pvalue[1,2]:.4f}")

# 6) Chi-square test by resampling vs theory, and Fisher's exact
hdr("6 chi-square")
obs_t = np.array([[14, 6], [5, 15]])
chi2, p_theory, dof, exp = stats.chi2_contingency(obs_t, correction=False)
rows = np.array([0] * 20 + [1] * 20)
cols = np.array([0] * 14 + [1] * 6 + [0] * 5 + [1] * 15)
rng = np.random.default_rng(3)
cnt = 0; B = 10000
for _ in range(B):
    c = rng.permutation(cols)
    t = np.array([[np.sum((rows == 0) & (c == 0)), np.sum((rows == 0) & (c == 1))],
                  [np.sum((rows == 1) & (c == 0)), np.sum((rows == 1) & (c == 1))]])
    cnt += stats.chi2_contingency(t, correction=False)[0] >= chi2 - 1e-12
print(f"chi2={chi2:.3f}, df={dof}, expected={exp.round(2).tolist()}, theory p={p_theory:.4f}, resampling p={cnt/B:.4f}, "
      f"Fisher p={stats.fisher_exact(obs_t)[1]:.4f}")

# 7) Degrees of freedom: why n-1
hdr("7 degrees of freedom")
rng = np.random.default_rng(5)
samples = rng.normal(0, 1, size=(200000, 5))
dev = samples - samples.mean(axis=1, keepdims=True)
print(f"n=5: mean of sum of squared deviations = {(dev**2).sum(axis=1).mean():.3f} (= n-1 = 4, not n)")

# 8) Simple regression by hand: slope, intercept, R^2, SE, CI vs prediction interval
hdr("8 simple regression")
xh = np.array([1, 2, 3, 4, 5, 6, 7, 8], float)
yh = np.array([2.1, 3.9, 6.2, 7.8, 10.1, 11.9, 14.2, 15.8])
b1 = ((xh - xh.mean()) * (yh - yh.mean())).sum() / ((xh - xh.mean()) ** 2).sum()
b0 = yh.mean() - b1 * xh.mean()
fit = b0 + b1 * xh; res = yh - fit
r2 = 1 - (res ** 2).sum() / ((yh - yh.mean()) ** 2).sum()
print(f"slope={b1:.4f}, intercept={b0:.4f}, R^2={r2:.4f}, RMSE={np.sqrt((res**2).mean()):.4f}")
m_ = sm.OLS(yh, sm.add_constant(xh)).fit()
pr = m_.get_prediction(np.array([[1, 4.5], [1, 12]])).summary_frame(alpha=0.05)
for xv, row in zip((4.5, 12), pr.itertuples()):
    print(f"x={xv}: predicted={row.mean:.2f}, 95% CI for mean=({row.mean_ci_lower:.2f}, {row.mean_ci_upper:.2f}), "
          f"95% prediction interval=({row.obs_ci_lower:.2f}, {row.obs_ci_upper:.2f})")
print("x=12 is outside the training range 1..8 -> extrapolation")

# 9) Correlated predictors: sign flip (suppression)
hdr("9 correlated predictors")
rng = np.random.default_rng(9)
size = rng.normal(1800, 400, 300)
bedrooms = np.round(size / 450 + rng.normal(0, 0.35, 300)).clip(1, 6)
price = 50 + 0.20 * size - 12 * bedrooms + rng.normal(0, 15, 300)
d = pd.DataFrame({"price": price, "size": size, "bedrooms": bedrooms})
print(f"corr(size, bedrooms)={np.corrcoef(size, bedrooms)[0,1]:.3f}")
print("simple (bedrooms only):", smf.ols("price ~ bedrooms", d).fit().params.round(2).to_dict())
mm = smf.ols("price ~ size + bedrooms", d).fit()
print("multiple:", mm.params.round(2).to_dict())
Xv = sm.add_constant(d[["size", "bedrooms"]])
print("VIF:", {c: round(variance_inflation_factor(Xv.values, i), 2) for i, c in enumerate(Xv.columns) if c != "const"})

# 10) Confounding: omitted variable
hdr("10 confounding")
rng = np.random.default_rng(2)
loc = rng.integers(0, 2, 400)                       # 1 = expensive neighbourhood
sqft = rng.normal(1500, 300, 400) + 400 * loc
price = 100 + 0.1 * sqft + 150 * loc + rng.normal(0, 20, 400)
dc = pd.DataFrame({"price": price, "sqft": sqft, "loc": loc})
print("without location:", smf.ols("price ~ sqft", dc).fit().params.round(4).to_dict())
print("with location:   ", smf.ols("price ~ sqft + loc", dc).fit().params.round(4).to_dict())

# 11) Weighted regression: rows that stand for groups
hdr("11 weighted regression")
dw = pd.DataFrame({"x": [1, 2, 3, 4, 5, 6], "ybar": [2.2, 3.8, 6.5, 7.9, 10.6, 11.8], "count": [50, 40, 30, 10, 5, 2]})
ols = smf.ols("ybar ~ x", dw).fit()
wls = smf.wls("ybar ~ x", dw, weights=dw["count"]).fit()
print(f"OLS slope={ols.params['x']:.4f}; WLS (weights = group size) slope={wls.params['x']:.4f}")

# 12) Heteroskedasticity and robust (HC3) standard errors
hdr("12 heteroskedasticity")
rng = np.random.default_rng(8)
xh2 = rng.uniform(1, 10, 200)
yh2 = 3 + 2 * xh2 + rng.normal(0, 0.6 * xh2, 200)
mh = sm.OLS(yh2, sm.add_constant(xh2)).fit()
bp = sm.stats.diagnostic.het_breuschpagan(mh.resid, mh.model.exog)
print(f"slope SE classical={mh.bse[1]:.4f}, HC3 robust={mh.get_robustcov_results('HC3').bse[1]:.4f}; Breusch-Pagan p={bp[1]:.2e}")
