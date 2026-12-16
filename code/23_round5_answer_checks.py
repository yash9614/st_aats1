"""Round 5: checks the numerical answers in interview_qa_round5.md.
Run: python code/23_round5_answer_checks.py
"""
import math
import numpy as np
from scipy import stats

def show(label, value):
    print(f"{label}: {value}")

# Probability
show("P(A or B) with P(A)=0.5, P(B)=0.4, P(both)=0.2", round(0.5 + 0.4 - 0.2, 3))
show("P(at least one six in 2 dice rolls)", round(1 - (5 / 6) ** 2, 4))
show("Birthday: P(shared birthday) n=23", round(1 - math.prod((365 - i) / 365 for i in range(23)), 4))
show("Bayes: prevalence 1%, sensitivity 99%, specificity 95% -> P(disease|+)",
     round(0.99 * 0.01 / (0.99 * 0.01 + 0.05 * 0.99), 4))
show("Two children, at least one boy -> P(both boys)", "1/3")
show("Monty Hall switch win prob", "2/3")

# Expectation and variance
show("E[X] for die", round(np.mean([1, 2, 3, 4, 5, 6]), 3))
show("Var(X) for die", round(np.mean(np.square(np.array([1, 2, 3, 4, 5, 6]) - 3.5)), 4))
show("Var(2X+3) when Var(X)=4", 4 * 4)
show("Var(X+Y), Var(X)=3, Var(Y)=5, Cov=1", 3 + 5 + 2 * 1)
show("Var(X-Y), same", 3 + 5 - 2 * 1)

# Descriptive
x = np.array([4, 8, 6, 5, 3, 7, 9])
show("mean of 4,8,6,5,3,7,9", x.mean())
show("median", np.median(x))
show("sample variance", round(x.var(ddof=1), 4))
show("sample SD", round(x.std(ddof=1), 4))
p = np.array([5, 15, 25, 35, 45, 55, 65, 75])
show("percentile rank of 35 among 5..75 (share strictly below)", (p < 35).mean())
g = np.array([1, 2, 4, 8])
show("geometric mean of 1,2,4,8", round(stats.gmean(g), 4))
show("harmonic mean of speeds 40 and 60", round(stats.hmean([40, 60]), 4))

# Distributions
show("Binomial n=10 p=0.5: P(X=5)", round(stats.binom.pmf(5, 10, 0.5), 4))
show("Geometric p=0.2 (trials until first success): mean, P(first success on 3rd)",
     (1 / 0.2, round(0.8 ** 2 * 0.2, 4)))
show("Hypergeometric: 5 defective in 50, draw 10, P(exactly 2)", round(stats.hypergeom.pmf(2, 50, 5, 10), 4))
show("Normal: P(X > mu + 1.5 sigma)", round(stats.norm.sf(1.5), 4))
show("Normal 90th percentile z", round(stats.norm.ppf(0.9), 4))
show("Sum of two independent Poisson(2) and Poisson(3): P(total = 0)", round(np.exp(-5), 4))

# Estimation and inference
show("SE for s=12, n=36", 12 / 6)
show("95% CI mean: xbar=50, s=8, n=64 (z)", (round(50 - 1.96 * 1, 2), round(50 + 1.96 * 1, 2)))
show("95% CI proportion: 120/400", tuple(round(v, 4) for v in
     (0.3 - 1.96 * np.sqrt(0.3 * 0.7 / 400), 0.3 + 1.96 * np.sqrt(0.3 * 0.7 / 400))))
n_needed = (1.96 * 0.5 / 0.03) ** 2
show("n for margin 3% at 95%, p=0.5", math.ceil(n_needed))
show("t critical df=10 two-sided 5%", round(stats.t.ppf(0.975, 10), 3))

# Tests
show("one-sample t: xbar=104, mu0=100, s=15, n=25 -> t", round((104 - 100) / (15 / 5), 3))
show("  p two-sided df=24", round(2 * stats.t.sf(abs((104 - 100) / 3), 24), 4))
show("paired: differences 2,3,1,4,0 -> t",
     round(np.mean([2, 3, 1, 4, 0]) / (np.std([2, 3, 1, 4, 0], ddof=1) / np.sqrt(5)), 3))
show("Cohen's d: means 52 vs 48, pooled SD 10", (52 - 48) / 10)
show("chi-square GOF: observed 30,20,50 vs expected equal thirds of 100",
     round(sum((o - 100 / 3) ** 2 / (100 / 3) for o in (30, 20, 50)), 3))
show("  p df=2", round(stats.chisquare([30, 20, 50]).pvalue, 4))
show("odds ratio from 2x2 [[30,10],[20,40]]", round((30 * 40) / (10 * 20), 3))
show("relative risk (30/40) / (20/60)", round((30 / 40) / (20 / 60), 3))

# Correlation and regression
show("r=0.6 -> r^2", 0.36)
show("slope = r * sy/sx with r=0.5, sy=10, sx=2", 0.5 * 10 / 2)
show("logistic: coefficient 0.693 -> odds ratio", round(np.exp(0.693), 3))
show("logistic: log-odds 0 -> probability", 0.5)
show("logistic: odds 4 -> probability", 4 / 5)

# Bayesian
a0, b0, s_, n_ = 1, 1, 8, 10
show("Beta(1,1) prior + 8 successes in 10 -> posterior mean", round((a0 + s_) / (a0 + b0 + n_), 4))
show("  posterior", f"Beta({a0 + s_}, {b0 + n_ - s_})")

# Python-style answers
rng = np.random.default_rng(0)
show("numpy percentile linear vs weibull for [1,2,3,4], 25%",
     (np.percentile([1, 2, 3, 4], 25), np.percentile([1, 2, 3, 4], 25, method="weibull")))
d = rng.normal(0, 1, 50)   # draw the sample first, then bootstrap from it
show("bootstrap SE of mean (n=50 normal), seed 0",
     round(np.std([rng.choice(d, 50).mean() for _ in range(2000)], ddof=1), 4))
show("  formula s/sqrt(n)", round(d.std(ddof=1) / np.sqrt(50), 4))
show("SRM chi-square 10400 vs 9600", (10400 - 10000) ** 2 / 10000 * 2)
show("probability 0.25 -> odds, log-odds", (round(0.25/0.75, 3), round(np.log(0.25/0.75), 3)))
