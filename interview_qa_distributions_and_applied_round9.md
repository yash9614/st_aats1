# Statistics Interview Questions: Distributions, Inference & Applied Scenarios (Round 9)

> **45 focused interview questions** synthesizing practical scenarios and common traps from [krishnaik06/The-Grand-Complete-Data-Science-Materials — Complete Statistics](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics) (*Final Stats Intrerview Q&A.pdf*, *Stats_Practicals.ipynb*, *Hypothesis_Testing.ipynb*, *stats1–5.pdf*) and *Practical Statistics for Data Scientists* (2nd ed.). Rewritten in my own words with crisp formulas, intuition, and **Trap to avoid** callouts. Numerical checks are in [code/29_round9_interview_checks.py](code/29_round9_interview_checks.py).
>
> **Companion guides:** [distributions_practical_examples.md](distributions_practical_examples.md) · [distributions.md](distributions.md) · [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md)

---

## A. Distributions & Parameter Intuition (1–12)

1. **When should you model counts with Binomial, Poisson, or Negative Binomial?**
   - **Binomial($n, p$):** fixed number of independent trials $n$, bounded in $[0, n]$, $\text{Var} = np(1-p) < \text{Mean}$.
   - **Poisson($\lambda$):** unbounded rare events in fixed time/space at a constant rate, $\text{Var} = \text{Mean} = \lambda$.
   - **Negative Binomial:** count data with **overdispersion** ($\text{Var} > \text{Mean}$), or trials until the $r$-th success.
   - *Trap to avoid:* Fitting Poisson regression when sample variance is 5× the mean—standard errors will be wildly too narrow.

2. **When does the Poisson approximation to Binomial($n, p$) break down, and when does the Normal approximation break down?**
   - Poisson($\lambda=np$) works when $n$ is large and $p$ is small (e.g., $n=200, p=0.02 \implies \lambda=4$ gives $P(X>10)=0.00284$ vs exact Binomial $0.00253$).
   - Normal($np, np(1-p)$) requires both $np \ge 10$ and $n(1-p) \ge 10$; at $np=4$, the Normal tail ($0.00051$) understates the true tail by ~5×.

3. **When does sampling without replacement require Hypergeometric instead of Binomial?**
   - Whenever the sampling fraction $n/N$ exceeds ~5–10%. Drawing $n=10$ from $N=25$ boards with $K=5$ defects gives $P(X=0)=0.0565$ (Hypergeometric) vs $0.1074$ (Binomial)—nearly a 2× error—and shrinks variance by the finite-population factor $\frac{N-n}{N-1}=0.625$.

4. **Explain the memoryless property of the Geometric and Exponential distributions.**
   - Past waiting does not change future waiting: $P(T > s + t \mid T > s) = P(T > t)$. For Exponential($\lambda=0.2$/min), having waited 5 minutes without a call leaves the probability of waiting 10 more minutes equal to $e^{-2} \approx 0.1353$.
   - *Trap to avoid:* Assuming hardware wear-out is memoryless—aging parts have increasing hazard and need a **Weibull** ($\beta > 1$) model.

5. **What is the famous SciPy pitfall with `scipy.stats.expon`?**
   - The first positional argument of `stats.expon(a)` is `loc` (shift), **not** rate $\lambda$! `stats.expon(0.2)` has mean $1.2$, whereas rate $\lambda=0.2$ requires `stats.expon(scale=1/0.2)` (mean $5.0$).

6. **How are Poisson, Exponential, and Gamma distributions linked?**
   - For a Poisson process at rate $\lambda$: the **count** of events in time $t$ is $\text{Poisson}(\lambda t)$; the **wait** for the 1st event is $\text{Exponential}(\text{scale}=1/\lambda)$; the **wait** for the $k$-th event is $\text{Gamma}(\text{shape}=k, \text{scale}=1/\lambda)$.

7. **How do you interpret the Weibull shape parameter $\beta$ and scale $\eta$?**
   - $\beta < 1$: decreasing failure rate (infant mortality); $\beta = 1$: constant rate (Exponential); $\beta > 1$: increasing rate (wear-out). At $t = \eta$, survival $S(\eta) = e^{-1} \approx 36.8\%$ for every $\beta$.

8. **What distinguishes Log-Normal from Pareto / Power-Law distributions?**
   - Both are positive and right-skewed, but Pareto has a much heavier tail: $P(X>x)=(x_m/x)^\alpha$ is a **straight line on a log-log survival plot**, whereas Log-Normal bends downward and becomes Normal after $\ln(X)$.
   - *Trap to avoid:* Reading a Log-Normal's $(\mu, \sigma)$ as the mean and SD of $X$—they are the mean and SD of $\ln(X)$.

9. **Why does Student's $t$ have heavier tails than the Normal, and why does that matter for finance and small samples?**
   - Estimating $\sigma$ by $s$ adds extra uncertainty, inflating extreme quantiles: at $df=4$, $P(\lvert T \rvert > 3) = 3.99\%$ vs $0.27\%$ for Normal (**14.8×** more likely). Financial returns exhibit similar heavy tails ("black swans" in PSDS Ch. 2).

10. **Why is the Beta distribution the natural prior for a conversion rate $p$?**
    - Its support is $(0, 1)$, and it is **conjugate** to Binomial: a $\text{Beta}(\alpha, \beta)$ prior updated with $k$ successes and $n-k$ failures gives $\text{Beta}(\alpha+k, \beta+n-k)$ in closed form without MCMC.

11. **What do the Chi-Square and $F$ distributions represent as sampling distributions?**
    - $\chi^2_k$ is the sum of $k$ squared independent $N(0,1)$ variables (used for variance CIs and count-table goodness-of-fit/independence).
    - $F_{d_1,d_2}$ is the ratio of two scaled independent $\chi^2$ variables (used in ANOVA and regression overall significance).

12. **Why is a confidence interval for population variance $\sigma^2$ asymmetric?**
    - Because $(n-1)s^2/\sigma^2 \sim \chi^2_{n-1}$, and the $\chi^2$ distribution is right-skewed rather than symmetric around the point estimate.

---

## B. Normality Checks, Q-Q Plots & Transformations (13–19)

13. **A Shapiro-Wilk test on $n=5{,}000$ observations returns $p = 0.002$, yet the Q-Q plot has $R^2 = 0.9989$. Is the data unusable for linear regression or a t-test?**
    - No. At large $n$, formal normality tests have enormous power and reject trivial, harmless departures from normality (e.g., $t_{20}$ with excess kurtosis $0.27$). Inspect the Q-Q plot and remember the CLT protects means and OLS coefficients at large $n$.

14. **Why shouldn't you plug sample $(\bar x, s)$ into `scipy.stats.kstest(x, 'norm', ...)`?**
    - The standard Kolmogorov-Smirnov test assumes parameters are known *a priori*. Estimating $(\bar x, s)$ from the same data makes the test fit closer than expected, yielding overly conservative (inflated) p-values. Use Shapiro-Wilk, Anderson-Darling, or Lilliefors instead.

15. **How do you diagnose skewness and tail weight from a normal Q-Q plot?**
    - Straight diagonal: normal. Concave-up (both ends above the line): right skew. Concave-down: left skew. S-shape curving away in opposite directions at the ends: heavy tails. Flattening at the ends: light tails.

16. **When should you use Log, Box-Cox, or Yeo-Johnson transformations?**
    - **Log ($\ln x$):** positive, right-skewed multiplicative data (incomes, latencies); interpretable as percentage changes.
    - **Box-Cox:** positive data ($x>0$) when you want MLE to pick the best power $\lambda$ ($\lambda=0$ recovers $\ln x$).
    - **Yeo-Johnson:** extends Box-Cox to datasets containing **zeros or negative values**.

17. **What bias occurs if you fit a regression on $\ln(y)$ and predict $\hat y = \exp(\widehat{\ln y})$?**
    - Because $\exp$ is convex, $\exp(E[\ln y]) = \text{median}(y) < E[y]$! Under normal errors with residual SD $\sigma$, the unbiased mean prediction requires multiplying by $e^{\sigma^2/2}$ (Duan's smearing estimator if non-normal). For $\sigma=0.6$, omitting $e^{0.18}\approx 1.197$ underpredicts the mean by ~16.5%!

18. **Why is it wrong to compute a "PMF" of continuous page-load times?**
    - A continuous variable has $P(X=x)=0$ at any single point and is described by a **PDF** (area = probability). Counting rounded timestamps like `2.7 s` only yields an empirical discrete distribution of the rounded bins.

19. **How do skewness and excess kurtosis differ?**
    - **Skewness** measures asymmetry (3rd standardized moment; 0 for symmetric). **Excess kurtosis** measures tail heaviness / outlier propensity relative to a Normal (4th standardized moment minus 3; $>0$ leptokurtic/heavy-tailed, $<0$ platykurtic/light-tailed).

---

## C. Sampling, CLT, Bootstrap & Confidence Intervals (20–26)

20. **When does the Central Limit Theorem fail?**
    - When the population has **infinite variance** (e.g., Cauchy, or Pareto with $\alpha \le 2$), or when observations are strongly dependent (e.g., unmodeled time-series autocorrelation). Even with finite variance, heavy skew (like Bernoulli($0.01$)) makes convergence much slower than $n=30$.

21. **What is the difference between Standard Deviation (SD) and Standard Error (SE)?**
    - **SD ($s$)** measures the spread of individual observations and does *not* shrink as $n$ grows. **SE ($s/\sqrt{n}$)** measures the uncertainty of a sample statistic (like $\bar x$) and shrinks by $1/\sqrt{n}$ (4× data halves SE).

22. **When does the nonparametric bootstrap fail?**
    - On tiny samples (resampling cannot invent missing support), biased/non-random samples, extreme order statistics (maximum/minimum), and dependent time-series data unless block-bootstrapped.

23. **How do you correctly interpret a 95% confidence interval?**
    - If we repeated the sampling and CI procedure many times, 95% of the resulting intervals would contain the fixed true parameter $\mu$.
    - *Trap to avoid:* Saying "there is a 95% probability that $\mu$ lies inside *this* computed interval" (that describes a Bayesian credible interval, not a frequentist CI).

24. **You observe 0 failures in $n=300$ server-days. What is the 95% upper bound on the failure rate?**
    - By the **Rule of Three** (PSDS Ch. 2), $p_{\text{upper}} \approx 3/n = 3/300 = 1.00\%$, which closely matches the exact binomial bound $1 - 0.05^{1/300} = 0.994\%$.

25. **Why can a small random sample beat a massive convenience sample?**
    - Bias does not vanish as $n \to \infty$ (e.g., the 1936 *Literary Digest* poll with 10M biased responses vs Gallup's 2,000 scientific sample in PSDS Ch. 2). Large $n$ only shrinks variance, giving a very precise wrong answer.

26. **How do stratified and cluster sampling affect standard error differently?**
    - **Stratified** (SRS inside every homogeneous stratum) *reduces* SE by removing between-stratum variance. **Cluster** (randomly sampling whole groups) *increases* SE because units within a cluster tend to be correlated.

---

## D. Hypothesis Testing, Power, Multiple Testing & Pitfalls (27–34)

27. **Why should code print "Fail to reject $H_0$" instead of "Accept $H_0$" (as seen in some tutorial notebooks)?**
    - A high p-value only means the data do not provide strong enough evidence against $H_0$—often due to low power / small $n$—not proof that $H_0$ is true.

28. **Statistical significance vs practical significance?**
    - With $n=1{,}000{,}000$, a $0.01\%$ conversion lift can yield $p < 0.001$ while being commercially worthless. Always report the **effect size** and its **confidence interval** alongside the p-value.

29. **Why is Welch's t-test preferred over Student's pooled two-sample t-test by default?**
    - Welch's t-test (`equal_var=False`) does not assume equal group variances, loses almost no power when variances are equal, and avoids severe Type I error inflation when variances and sample sizes both differ.

30. **Why does ignoring pairing in before/after data destroy statistical power?**
    - A two-sample test lumps between-subject variability into the error term; a paired t-test subtracts each subject's baseline, isolating the within-subject change.

31. **Why use one-way ANOVA instead of running all pairwise t-tests across $k$ groups?**
    - Running $\binom{k}{2}$ tests at $\alpha=0.05$ inflates the family-wise false-positive rate (for $k=5$, 10 tests give up to ~40% FWER). Run ANOVA first (or Kruskal-Wallis if skewed/heteroskedastic), then use Tukey HSD or Holm-Bonferroni for pairwise comparisons.

32. **When should you replace a Chi-Square test of independence with Fisher's Exact Test?**
    - Whenever expected cell counts fall below 5 (small samples or sparse contingency tables), where the $\chi^2$ asymptotic approximation becomes inaccurate.

33. **Bonferroni vs Benjamini-Hochberg (FDR) for multiple testing?**
    - **Bonferroni** ($\alpha/m$) controls Family-Wise Error Rate (chance of *any* false positive) — strict, best for confirmatory trials. **Benjamini-Hochberg** controls False Discovery Rate (expected share of false positives among discoveries) — higher power, best for exploratory/feature/genomics screening.

34. **What increases statistical power ($1-\beta$)?**
    - Larger sample size $n$, larger true effect size, lower outcome variance (e.g., via pairing or CUPED), or a larger $\alpha$ (which trades off higher Type I error).

---

## E. A/B Testing, Bayes & Causal Traps (35–40)

35. **Why does "peeking" at an A/B test every day and stopping as soon as $p < 0.05$ inflate false positives?**
    - Repeatedly testing the same accumulating data gives the noise many chances to cross $\pm 1.96$, inflating a nominal 5% false-positive rate to 20–30%+. Fix sample size in advance or use group-sequential / always-valid p-values.

36. **What is a Sample Ratio Mismatch (SRM), and how do you test for it?**
    - SRM occurs when observed traffic split deviates from the intended allocation (e.g., $5{,}150$ vs $4{,}850$ on a 50/50 split of $10{,}000$ users gives $\chi^2 = 9.00, p = 0.0027$). SRM signals a logging, bot-filtering, or bucketing bug—do not trust the test metrics until it is fixed.

37. **How does CUPED reduce variance in A/B tests?**
    - Using a pre-experiment covariate $X$ correlated with post-experiment outcome $Y$ (correlation $\rho$), adjusting $Y_{\text{cv}} = Y - \theta(X - \bar X)$ reduces variance by a factor of $1 - \rho^2$. With $\rho = 0.7$, variance drops by **49%**, cutting required sample size nearly in half.

38. **Explain the base-rate fallacy with a quick Bayes check.**
    - Even a 99%-sensitive, 95%-specific test for a 1%-prevalence disease yields $P(\text{disease}\mid +) \approx 16.7\%$, because 5% false positives across the 99% healthy population outnumber the true positives by 5-to-1.

39. **What is Simpson's paradox, and how do you resolve it?**
    - A trend that appears in every subgroup reverses when the groups are pooled, caused by a confounding variable with unequal group sizes. Resolve it using domain/causal knowledge: stratify by confounders, not by mediators or colliders.

40. **How can regression to the mean fool a business team?**
    - Selecting only the worst-performing stores (or highest-error days) and applying an intervention makes them look like they improved afterward simply because extreme random noise tends to revert toward the average. Always use a randomized control group.

---

## F. Applied Scenarios from Complete Statistics & PSDS (41–45)

41. **Why is a Z-score outlier rule ($\lvert z \rvert > 3$) vulnerable to masking on datasets like *Stats_Practicals.ipynb* (`10–19` plus `102, 107, 108`)?**
    - **Masking:** extreme values inflate both the sample mean and SD. In *Stats_Practicals.ipynb*, `102, 107, 108` barely clear $3$ ($z = 3.06, 3.25, 3.29$); adding just one more extreme value (`110`) pulls the maximum z-score down to **$2.88 < 3$**, causing the Z-score rule to miss **all four** outliers! Use **IQR fences** ($[7.5, 19.5]$ here) or **Modified Z-score** (median & MAD) instead.

42. **In the 3-region monthly sales dataset (*Final Stats Intrerview Q&A.pdf*: North mean $15.71$, South $23.57$, West $31.43$), how do you compare consistency across regions with different sales scales?**
    - Compare both sample SD ($3.04, 2.88, 2.07$) and **Coefficient of Variation** ($\text{CV} = s/\bar x$: North $19.3\%$, South $12.2\%$, West $6.6\%$). West is both highest-selling and most consistent on both absolute and relative scales; whenever scales differ widely, CV is essential.

43. **In a clinical trial of drug relief times, how would you check if data are Normal and estimate the share relieved within 3 hours?**
    - Plot a histogram + Q-Q plot, run Shapiro-Wilk / Anderson-Darling (for $n \le 5000$), then standardize $z = (3.0 - \bar x)/s$ (or use $t$ / bootstrap for the CI of the proportion) rather than eyeballing a histogram alone.

44. **A factory logs daily defective bulbs ($n=200$, $p=0.02$). Should you use Binomial, Poisson, or Normal to compute $P(\text{defects} > 5\%)$, and how do you verify fit?**
    - Use **exact Binomial** ($0.00253$) since $n$ is fixed; **Poisson($\lambda=4$)** ($0.00284$) is a solid approximation, while **Normal** ($0.00051$) fails badly in the skewed tail ($np=4<10$). Verify goodness-of-fit across days with a **Chi-Square GOF** test (grouping tail bins so every expected count $\ge 5$).

45. **On the Iris `petal_width` dataset (*Hypothesis_Testing.ipynb*), one-way ANOVA gives $F=960.01, p=4.17\times 10^{-85}$, yet the three species have different variances ($s = 0.105, 0.198, 0.275$). What should you check next?**
    - Confirm the finding with **Welch's ANOVA** or non-parametric **Kruskal-Wallis** ($H=131.19, p=3.26\times 10^{-29}$), and run post-hoc pairwise comparisons (Games-Howell for unequal variances, or Tukey HSD / Mann-Whitney with Holm correction) to identify which pairs differ.

---

[README](README.md) · [ROADMAP](ROADMAP.md) · [Practical Distribution Examples](distributions_practical_examples.md) · [code/29](code/29_round9_interview_checks.py)
