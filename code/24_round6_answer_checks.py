"""Round 6: checks the numerical answers in interview_qa_round6_practical.md
and practical_concepts_and_numbers_round6.md.
Run: python code/24_round6_answer_checks.py
All randomness uses fixed seeds, and each bootstrap or simulation draws its
sample before resampling, so the printed values are reproducible.
"""
import math
import numpy as np
from scipy import stats


def show(label, value):
    print(f"{label}: {value}")


def r(x, k=4):
    return round(float(x), k)


# 1. Business metrics
show("CAGR 100 -> 150 over 3 years", r((150 / 100) ** (1 / 3) - 1))
show("index 100, +5%, +3%, -2%", r(100 * 1.05 * 1.03 * 0.98, 3))
show("weighted rating (200 x 4.2, 50 x 4.6)", r((200 * 4.2 + 50 * 4.6) / 250, 3))
show("monthly compound growth 120k -> 150k over 11 months", r((150 / 120) ** (1 / 11) - 1))
v = np.array([11, 12, 13, 14, 14, 15, 15, 15, 16, 90.0])
lo, hi = np.percentile(v, [10, 90])
show("session lengths: mean, median", (v.mean(), np.median(v)))
show("  p10, p90", (r(lo, 2), r(hi, 2)))
show("  winsorized mean", r(np.clip(v, lo, hi).mean(), 3))
show("real growth: 6% nominal, 6% inflation", r(1.06 / 1.06 - 1))
show("real growth: 6% nominal, 4% inflation", r(1.06 / 1.04 - 1))
show("HHI 40/30/20/10%", r(0.4 ** 2 + 0.3 ** 2 + 0.2 ** 2 + 0.1 ** 2))
show("geometric mean growth +10%, +20%, -10%", r((1.1 * 1.2 * 0.9) ** (1 / 3) - 1))
show("region share of company growth", (300 - 250) / (1000 - 900))
show("NPS: 500 promoters, 200 detractors of 1000", (500 - 200) / 1000 * 100)
show("orders change when revenue +2%, order value +8%", r(1.02 / 1.08 - 1))
show("funnel 20000, 8000, 2000, 500: step rates, overall",
     (8000 / 20000, 2000 / 8000, 500 / 2000, 500 / 20000))

# 2. Surveys and sampling
show("response rate of delivered, of all sent", (450 / 1200, 450 / 1500))
L = np.array([20, 30, 50, 120, 80])
show("Likert mean, top-2-box", (r((L * np.arange(1, 6)).sum() / L.sum(), 3), (120 + 80) / 300))
show("finite population correction N=1000, n=100 / n=800",
     (r(np.sqrt((1000 - 100) / 999), 4), r(np.sqrt((1000 - 800) / 999), 4)))
show("stratified mean", r(0.5 * 60 + 0.3 * 45 + 0.2 * 30, 2))
N, S = np.array([5000, 3000, 2000]), np.array([10, 20, 30])
show("proportional allocation", (600 * N / N.sum()).tolist())
show("Neyman allocation", np.round(600 * N * S / (N * S).sum(), 1).tolist())
deff = 1 + (25 - 1) * 0.05
show("design effect, effective n", (deff, r(500 / deff, 1)))
show("reweighted satisfaction / unweighted", (r(0.4 * 4.4 + 0.6 * 3.8, 2), r(0.6 * 4.4 + 0.4 * 3.8, 2)))
show("margin multiplier for doubling n", r(1 / np.sqrt(2), 3))
show("poll margin 45% of 1000", r(1.96 * np.sqrt(0.45 * 0.55 / 1000)))

# 3. Estimation
k = 25
show("exact Poisson 95% CI for 25", (r(stats.chi2.ppf(0.025, 2 * k) / 2, 2), r(stats.chi2.ppf(0.975, 2 * k + 2) / 2, 2)))
se = np.sqrt(10 ** 2 / 100 + 12 ** 2 / 100)
show("CI difference of means 52 vs 48", (r(4 - 1.96 * se, 2), r(4 + 1.96 * se, 2)))
x = np.array([5.1, 4.8, 6.2, 5.5, 7.0, 4.9, 5.3, 6.8, 5.0, 12.4, 5.7, 4.6])
rng = np.random.default_rng(42)
boots = [np.median(rng.choice(x, len(x))) for _ in range(10000)]
show("bootstrap median CI (seed 42)", (np.median(x), np.percentile(boots, [2.5, 97.5]).round(2).tolist()))
rng = np.random.default_rng(7)
rev = rng.lognormal(3, 0.6, 2000)
ses = rng.poisson(4, 2000) + 1
show("ratio of totals vs average of per-user ratios (seed 7)", (r(rev.sum() / ses.sum(), 2), r(np.mean(rev / ses), 2)))
idx = [rng.integers(0, 2000, 2000) for _ in range(4000)]
bs = [rev[i].sum() / ses[i].sum() for i in idx]
show("  bootstrap CI for ratio of totals", np.percentile(bs, [2.5, 97.5]).round(3).tolist())
show("cluster-adjusted SE 2.0, deff 1.5", r(2.0 * np.sqrt(1.5), 3))
sp = np.sqrt((9 * 16 + 9 * 25) / 18)
d = 3 / sp
J = 1 - 3 / (4 * 18 - 9)
show("Cohen's d, Hedges' g", (r(d, 3), r(d * J, 3)))
show("n for half-width 5, SD 40", math.ceil((1.96 * 40 / 5) ** 2))
fz = np.arctanh(0.30)
se_z = 1 / np.sqrt(97)
show("Fisher z CI for r=0.30, n=100", np.tanh(fz + np.array([-1, 1]) * 1.96 * se_z).round(3).tolist())

# 4. Experiments
zc = stats.norm.ppf(0.975) + stats.norm.ppf(0.8)
show("n per arm, 10% vs 12%", math.ceil(zc ** 2 * (0.1 * 0.9 + 0.12 * 0.88) / 0.02 ** 2))
show("MDE, 5000 per arm, baseline 10%", r(zc * np.sqrt(2 * 0.1 * 0.9 / 5000)))
show("SE difference 50/50 vs 90/10 of 20000",
     (r(np.sqrt(0.09 / 10000 + 0.1056 / 10000), 5), r(np.sqrt(0.09 / 18000 + 0.1056 / 2000), 5)))
show("Poisson 130 vs 100: z, P(X>=130)", (3.0, r(stats.poisson.sf(129, 100))))
se_u = np.sqrt(0.048 * 0.952 / 10000 + 0.054 * 0.946 / 10000)
show("CI absolute difference 480 vs 540 of 10000", (r(0.006 - 1.96 * se_u, 5), r(0.006 + 1.96 * se_u, 5)))
pooled = 1020 / 20000
zp = 0.006 / np.sqrt(pooled * (1 - pooled) * 2 / 10000)
show("pooled z, two-sided p", (r(zp, 3), r(2 * stats.norm.sf(zp))))
se_rr = np.sqrt(1 / 480 - 1 / 10000 + 1 / 540 - 1 / 10000)
show("CI for rate ratio 1.125", np.exp(np.log(1.125) + np.array([-1, 1]) * 1.96 * se_rr).round(3).tolist())
show("five tests: P(any false positive), Bonferroni", (r(1 - 0.95 ** 5), 0.01))
p = np.array([0.005, 0.011, 0.02, 0.04, 0.13])
holm, run = [], 0
for i, pv in enumerate(p):
    run = max(run, min(1, (5 - i) * pv))
    holm.append(r(run))
show("Holm adjusted p-values", holm)
show("annual value: 2% relative of 5%, 2M visitors, 45 margin", 0.02 * 0.05 * 2_000_000 * 45)
rng = np.random.default_rng(123)
A = rng.beta(1 + 480, 1 + 10000 - 480, 400000)
B = rng.beta(1 + 540, 1 + 10000 - 540, 400000)
show("Bayesian P(treatment > control), seed 123", r((B > A).mean(), 3))

# 5. Comparing groups
show("McNemar 20 vs 8: chi-square, p, exact binomial p",
     (r(144 / 28, 3), r(stats.chi2.sf(144 / 28, 1)), r(stats.binomtest(8, 28, 0.5).pvalue)))
show("sign test 16 of 22", r(stats.binomtest(16, 22, 0.5).pvalue))
diffs = [3, 5, -1, 4, 2, 6, -2, 1, 7, 3]
w = stats.wilcoxon(diffs)
show("Wilcoxon signed-rank statistic, p", (float(w.statistic), r(w.pvalue)))
kw = stats.kruskal([5, 7, 6, 8, 9], [3, 4, 5, 6, 4], [8, 9, 10, 7, 11])
show("Kruskal-Wallis H, p", (r(kw.statistic, 3), r(kw.pvalue)))
xs, ys = list(range(1, 9)), [2, 1, 4, 3, 6, 5, 8, 7]
show("Spearman rho, Kendall tau", (r(stats.spearmanr(xs, ys).statistic, 3), r(stats.kendalltau(xs, ys).statistic, 3)))
O = np.array([[50, 30, 20], [20, 40, 40]])
chi, pv, dof, _ = stats.chi2_contingency(O, correction=False)
show("2x3 chi-square, p, Cramer's V", (r(chi, 3), r(pv, 6), r(np.sqrt(chi / O.sum()), 3)))
orr = (30 * 90) / (70 * 10)
se_or = np.sqrt(1 / 30 + 1 / 70 + 1 / 10 + 1 / 90)
show("odds ratio, CI, relative risk", (r(orr, 3), np.exp(np.log(orr) + np.array([-1, 1]) * 1.96 * se_or).round(2).tolist(), 3.0))
show("ARR, RRR, NNT for 20% -> 10%", (0.1, 0.5, 10))

# 6. Regression and causal
lo_ = -1.5 + 0.8 * 2
show("logistic probability, log-odds 0.1", r(1 / (1 + np.exp(-lo_)), 4))
show("log-linear coefficient 0.03 -> percent", r((np.exp(0.03) - 1) * 100, 2))
show("interaction slopes D=0, D=1", (2, 2 + 1.5))
show("SMD tenure", r(0.4 / np.sqrt((1.0 + 1.44) / 2), 3))
show("eta-squared 120/600", 120 / 600)
show("difference-in-differences", (120 - 100) - (110 - 100))
show("residual: 20 - (5 + 1.2 x 10)", 20 - (5 + 12))

# 7. Model evaluation
TP, FP, FN, TN = 30, 10, 20, 40
show("specificity, NPV", (TN / (TN + FP), r(TN / (TN + FN), 3)))
show("precision@5, recall@5", (3 / 5, 3 / 5))
po, pe = 0.80, 0.5 * 0.6 + 0.5 * 0.4
show("Cohen's kappa", r((po - pe) / (1 - pe), 3))
show("MCC", r((TP * TN - FP * FN) / np.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN)), 3))
y, pr = np.array([1, 0, 1, 1]), np.array([0.9, 0.2, 0.6, 0.3])
show("log loss", r(-np.mean(y * np.log(pr) + (1 - y) * np.log(1 - pr)), 3))
show("ECE", r(np.mean([0.02, 0.05, 0.12, 0.05]), 3))
show("cost cutoffs", (30 * 5 + 10 * 50, 10 * 5 + 25 * 50))
show("cost-optimal threshold", r(5 / 55, 3))
show("lift top decile", (40 / 100) / (200 / 1000))
show("precision, recall, F1 check", (TP / (TP + FP), TP / (TP + FN), r(2 * 0.75 * 0.6 / (0.75 + 0.6), 3)))

# 8. Time series and survival
sales = np.array([100, 110, 105, 120, 130, 125, 140.0])
show("3-week moving averages", np.convolve(sales, np.ones(3) / 3, "valid").round(2).tolist())
sm, out = 10.0, [10.0]
for val in [12, 11, 15, 14]:
    sm = 0.5 * val + 0.5 * sm
    out.append(sm)
show("exponential smoothing alpha 0.5", out)
act, fc = np.array([100, 150, 200, 50.0]), np.array([110, 140, 210, 60.0])
show("MAE, RMSE, MAPE", (np.mean(np.abs(act - fc)), r(np.sqrt(np.mean((act - fc) ** 2))), r(np.mean(np.abs(act - fc) / act))))
show("Kaplan-Meier retention at 3 months", r(0.9 * (7 / 9) * (6 / 7), 3))
show("expected lifetime months, retention 0.8", 1 / (1 - 0.8))
show("naive forecast MAE", r(np.mean(np.abs(np.diff([100, 110, 105, 120])))))

# 9. Decisions
show("promotion expected net value", 0.3 * 100000 + 0.7 * 10000 - 20000)
show("always act vs never act expected cost", (0.9 * 200, 0.1 * 1000))
show("fraud check net benefit", r(0.01 * 0.9 * 500 - 2, 2))
show("project B expected value", 0.5 * 120 + 0.5 * -20)
show("coupon net value", r(0.10 * 25 - 3, 2))
