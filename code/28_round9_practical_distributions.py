"""Round 9 checks: 14 practical probability distribution examples (PSDS Ch. 2 & Complete Statistics).

Deterministic. Run from the repository root:
    python code/28_round9_practical_distributions.py
"""
import numpy as np
from scipy import stats
from sklearn.datasets import load_iris

FAILS = []


def check(name, got, want, tol=5e-4, rtol=1e-4):
    ok = np.allclose(np.asarray(got, dtype=float), np.asarray(want, dtype=float), atol=tol, rtol=rtol)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: {np.round(got, 5)} (note: {want})")
    if not ok:
        FAILS.append(name)


# 1. Clinical Trial Drug Relief Times (Normal + normality checks)
mu, sd = 3.40, 0.60
check("1. Normal z(3.0)", (3.0 - mu) / sd, -0.6667)
check("1. Normal P(T<=3.0)", stats.norm.cdf((3.0 - mu) / sd), 0.2525)
check("1. Normal 90th pct", stats.norm.ppf(0.90, loc=mu, scale=sd), 4.1689)
rng = np.random.default_rng(42)
relief = rng.normal(mu, sd, size=30)
check("1. Relief sample mean", relief.mean(), 3.4101)
check("1. Relief sample SD", relief.std(ddof=1), 0.4660)
sw = stats.shapiro(relief)
check("1. Shapiro W", sw.statistic, 0.9651)
check("1. Shapiro p", sw.pvalue, 0.4161)
check("1. D'Agostino p", stats.normaltest(relief).pvalue, 0.3757)
ad = stats.anderson(relief, dist="norm", method="interpolate")
check("1. Anderson-Darling stat", ad.statistic, 0.3221)
check("1. Anderson-Darling p", ad.pvalue, 0.1500)
check("1. Q-Q R^2", stats.probplot(relief, dist="norm")[1][2] ** 2, 0.9683)

# 2. Light Bulb Factory Defects (Binomial vs Poisson vs Normal + Chi-Square GOF)
n, p = 200, 0.02
lam = n * p
check("2. Binomial P(X>10)", stats.binom.sf(10, n, p), 0.002531, tol=1e-5)
check("2. Poisson P(X>10)", stats.poisson.sf(10, lam), 0.002840, tol=1e-5)
check("2. Normal(cc) P(X>10.5)", stats.norm.sf(10.5, loc=lam, scale=np.sqrt(n * p * (1 - p))), 0.000514, tol=1e-5)
obs = np.array([10, 14, 19, 20, 15, 11, 11])
probs = np.array([
    stats.poisson.cdf(1, lam),
    stats.poisson.pmf(2, lam),
    stats.poisson.pmf(3, lam),
    stats.poisson.pmf(4, lam),
    stats.poisson.pmf(5, lam),
    stats.poisson.pmf(6, lam),
    stats.poisson.sf(6, lam),
])
exp = 100 * probs
chi2_gof, p_gof = stats.chisquare(obs, f_exp=exp)
check("2. Poisson GOF chi2", chi2_gof, 0.1903)
check("2. Poisson GOF p", p_gof, 0.9999)

# 3. Zero Sales in 200 Clicks (PSDS Ch. 2)
check("3. P(0 sales in 200 clicks)", stats.binom.pmf(0, 200, 0.02), 0.0176)
n_95 = int(np.ceil(np.log(0.05) / np.log(0.98)))
check("3. Clicks for 95% >=1 sale", n_95, 149, tol=0)
check("3. P(>=1 sale in 149 clicks)", 1 - 0.98 ** n_95, 0.9507)

# 4. Geometric & Negative Binomial
pg = 0.15
check("4. Geom mean", 1 / pg, 6.6667)
check("4. Geom P(X<=5)", stats.geom.cdf(5, pg), 0.5563)
check("4. Geom memoryless P(X>8|X>3)", stats.geom.sf(8, pg) / stats.geom.sf(3, pg), stats.geom.sf(5, pg))
check("4. NegBin mean trials (r=3)", 3 / pg, 20.0)
check("4. NegBin var (r=3)", 3 * (1 - pg) / (pg ** 2), 113.3333, tol=1e-2)
check("4. NegBin P(<=15 trials)", stats.nbinom.cdf(12, 3, pg), 0.3958)

# 5. Hypergeometric vs Binomial (Small-Lot QA)
N_lot, K_def, n_draw = 25, 5, 10
check("5. Hypergeom P(X=0)", stats.hypergeom.pmf(0, N_lot, K_def, n_draw), 0.0565)
check("5. Binom P(X=0)", stats.binom.pmf(0, n_draw, K_def / N_lot), 0.1074)
check("5. Hypergeom P(X>=3)", stats.hypergeom.sf(2, N_lot, K_def, n_draw), 0.3012)
check("5. Binom P(X>=3)", stats.binom.sf(2, n_draw, K_def / N_lot), 0.3222)
check("5. Hypergeom var", stats.hypergeom.var(N_lot, K_def, n_draw), 1.0)
check("5. Binom var", stats.binom.var(n_draw, K_def / N_lot), 1.6)

# 6. Exponential & Memorylessness + SciPy pitfall
scale = 1 / 0.2
check("6. Expon P(T>10)", stats.expon.sf(10, scale=scale), 0.1353)
check("6. Expon median", stats.expon.median(scale=scale), 3.4657)
check("6. Expon memoryless", stats.expon.sf(15, scale=scale) / stats.expon.sf(5, scale=scale), 0.1353)
check("6. SciPy pitfall expon(0.2).mean()", stats.expon(0.2).mean(), 1.2)

# 7. Gamma (Wait for 5th event)
g = stats.gamma(a=5, scale=5)
check("7. Gamma mean", g.mean(), 25.0)
check("7. Gamma SD", g.std(), 11.1803)
check("7. Gamma P(T<=15)", g.cdf(15), 0.1847)

# 8. Weibull (PSDS Ch. 2: beta=1.5, eta=5000)
w = stats.weibull_min(c=1.5, scale=5000)
check("8. Weibull S(2000)", w.sf(2000), 0.7765)
check("8. Weibull S(5000)", w.sf(5000), 0.3679)
check("8. Weibull median", w.median(), 3916.10, tol=0.1)
check("8. Weibull mean", w.mean(), 4513.73, tol=0.1)
for b_, s1000, med in [(0.7, 0.7232, 2962.0), (1.0, 0.8187, 3465.7), (2.5, 0.9823, 4318.2)]:
    wb = stats.weibull_min(c=b_, scale=5000)
    check(f"8. Weibull beta={b_} S(1000)", wb.sf(1000), s1000)
    check(f"8. Weibull beta={b_} median", wb.median(), med, tol=0.2)

# 9. Zero Failures in n=300 (Rule of Three)
n0 = 300
check("9. Exact binomial 95% UB", 1 - 0.05 ** (1 / n0), 0.00994, tol=1e-5)
check("9. Rule of Three", 3 / n0, 0.01000, tol=1e-5)
check("9. Poisson exact 95% UB", stats.chi2.ppf(0.95, 2) / (2 * n0), 0.00999, tol=1e-5)

# 10. Log-Normal & Transformations (Page Load Times)
rng2 = np.random.default_rng(123)
loads = rng2.lognormal(mean=1.0, sigma=0.55, size=80)
check("10. Raw skew", stats.skew(loads), 1.197, tol=1e-3)
check("10. Raw SW p", stats.shapiro(loads).pvalue, 1.01e-5, tol=1e-6, rtol=1e-2)
check("10. Raw Q-Q R^2", stats.probplot(loads, dist="norm")[1][2] ** 2, 0.8958)
log_loads = np.log(loads)
check("10. Log SW p", stats.shapiro(log_loads).pvalue, 0.3829)
check("10. Log Q-Q R^2", stats.probplot(log_loads, dist="norm")[1][2] ** 2, 0.9840)
bc_loads, bc_lam = stats.boxcox(loads)
check("10. Box-Cox lambda", bc_lam, 0.000, tol=1e-3)
check("10. Box-Cox SW p", stats.shapiro(bc_loads).pvalue, 0.3829)
yj_loads, yj_lam = stats.yeojohnson(loads)
check("10. Yeo-Johnson lambda", yj_lam, -0.375, tol=1e-3)
check("10. Yeo-Johnson SW p", stats.shapiro(yj_loads).pvalue, 0.3472)

# 11. Beta-Binomial Updating
a1, b1 = 2 + 14, 18 + 86
check("11. Posterior mean", a1 / (a1 + b1), 0.1333)
check("11. Posterior 95% CrI", stats.beta.ppf([0.025, 0.975], a1, b1), [0.0788, 0.1994])

# 12. Student's t vs Normal
z975 = stats.norm.ppf(0.975)
for df_, t_val, tail3 in [(4, 2.776, 0.0399), (10, 2.228, 0.0133), (30, 2.042, 0.0054), (100, 1.984, 0.0034)]:
    check(f"12. t({df_}) 97.5%", stats.t.ppf(0.975, df_), t_val, tol=1e-3)
    check(f"12. t({df_}) P(|T|>3)", 2 * stats.t.sf(3, df_), tail3)
check("12. Normal P(|Z|>3)", 2 * stats.norm.sf(3), 0.0027)

# 13. Chi-Square Variance CI & Iris One-Way ANOVA
s2, n_v = 16.0, 20
df_v = n_v - 1
ci_var = [df_v * s2 / stats.chi2.ppf(0.975, df_v), df_v * s2 / stats.chi2.ppf(0.025, df_v)]
check("13. 95% CI for sigma^2", ci_var, [9.25, 34.13], tol=1e-2)
check("13. 95% CI for sigma", np.sqrt(ci_var), [3.04, 5.84], tol=1e-2)
iris = load_iris()
pw = iris.data[:, 3]
grps = [pw[iris.target == c] for c in (0, 1, 2)]
F_ir, p_ir = stats.f_oneway(*grps)
kw_ir, p_kw = stats.kruskal(*grps)
check("13. Iris petal_width means", [g.mean() for g in grps], [0.246, 1.326, 2.026], tol=1e-3)
check("13. Iris ANOVA F", F_ir, 960.01, tol=0.05)
check("13. Iris KW H", kw_ir, 131.19, tol=0.05)
assert p_ir < 1e-80 and p_kw < 1e-25

# 14. Large-n Normality Trap
rng3 = np.random.default_rng(7)
big_t = stats.t.rvs(df=20, size=5000, random_state=rng3)
check("14. Large-n t(20) Q-Q R^2", stats.probplot(big_t, dist="norm")[1][2] ** 2, 0.9989)
check("14. Large-n t(20) SW p", stats.shapiro(big_t).pvalue, 0.0020, tol=5e-4)

print()
if FAILS:
    raise SystemExit(f"{len(FAILS)} checks failed: {FAILS}")
print("All Round 9 practical distribution checks passed.")
