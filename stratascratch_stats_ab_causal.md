# StrataScratch Statistics, A/B Testing & Causal Inference Questions

> Industry-style conceptual questions with explanations and numerical worked examples.  
> Complements the existing interview Q&A and casebook materials in this repository.

## A/B Testing and Experimentation

**1) How do you design and analyze a standard A/B test?**

Define a clear primary metric and guardrails, run a power analysis for sample size, randomize at the appropriate unit (usually user), check for Sample Ratio Mismatch, then analyze with a two-proportion z-test or regression (optionally with CUPED). Ship only if the primary metric improves with statistical and practical significance and guardrails are not harmed.

**Worked example.** Baseline conversion 10%, MDE 1 percentage point (relative lift 10%), power 80%, $\alpha=0.05$. Approximate sample size per variant is about 14,000 users. After the test: Control 1,420 / 14,000 = 10.14%, Treatment 1,610 / 14,000 = 11.50%. Pooled $\hat p \approx 0.1082$.  
$$z = \frac{0.1150 - 0.1014}{\sqrt{0.1082 \times 0.8918 \times (1/14000 + 1/14000)}} \approx 3.72$$  
$p \approx 0.0002$. Significant improvement.

**2) How do you handle network effects in an A/B test on a social platform?**

Network effects violate the independence assumption (SUTVA). Prefer cluster randomization (friend groups, rooms, markets), ego-network randomization, or geo/switchback experiments. Adjust power calculations for the design effect and be explicit about residual interference risk.

**3) What is Sample Ratio Mismatch and how do you check it?**

SRM occurs when the observed split differs significantly from the intended split. Perform a chi-square test on expected versus observed counts. A very small p-value (commonly < 0.001) indicates a bug; stop the experiment and investigate logging, filtering, or bucketing.

**Worked example.** Intended 50/50, observed Control 10,200 and Treatment 9,800 (total 20,000). Expected 10,000 each.  
$$\chi^2 = \frac{(10200-10000)^2}{10000} + \frac{(9800-10000)^2}{10000} = 8$$  
$p \approx 0.0047$. Investigate.

**4) How do you compute average messages per assigned user when some users send zero messages?**

Use intent-to-treat: include all randomized users in the denominator. Users with zero messages contribute zero. Do not drop non-messagers.

**5) Explain CUPED and when it helps.**

Controlled-experiment Using Pre-Experiment Data reduces variance by adjusting the metric with a highly correlated pre-experiment covariate. It increases power without changing the point estimate asymptotically. Most useful for metrics with high pre-post correlation (e.g., revenue, session length).

## Hypothesis Testing and Inference

**6) When do you use a paired t-test versus an unpaired t-test?**

Use paired when observations are naturally matched (before/after, same user, matched pairs). Compute differences and run a one-sample t-test on them. This removes between-subject variance and increases power.

**Worked example.** Five users, before/after scores: differences = [2, 3, 1, 4, 2]. Mean difference $\bar d = 2.4$, $s_d \approx 1.14$, $n=5$.  
$$t = \frac{2.4}{1.14 / \sqrt{5}} \approx 4.71$$  
df = 4, $p < 0.01$.

**7) How do Bonferroni and Holm corrections differ?**

Both control family-wise error rate. Bonferroni rejects if $p < \alpha / m$ (conservative). Holm is sequential and more powerful while still controlling FWER. Prefer pre-registration of a primary metric plus FDR control for secondary metrics in practice.

**8) Explain Bayes’ rule in the context of a rare-event detector.**

Even high sensitivity and specificity can yield low positive predictive value when the base rate is low.  
$$P(\text{event}|\text{alert}) = \frac{\text{sensitivity} \times \text{base rate}}{\text{sensitivity} \times \text{base rate} + \text{FPR} \times (1 - \text{base rate})}$$

**Worked example.** Sensitivity 95%, FPR 5%, base rate 1%.  
$$PPV = \frac{0.95 \times 0.01}{0.95 \times 0.01 + 0.05 \times 0.99} \approx 0.161$$  
Only 16% of alerts are true positives.

**9) Describe the Beta–Binomial posterior update.**

Beta is conjugate to binomial. Prior $\text{Beta}(\alpha, \beta)$ updated with $s$ successes and $f$ failures becomes $\text{Beta}(\alpha + s, \beta + f)$. Posterior mean is $(\alpha + s) / (\alpha + \beta + s + f)$.

**10) What is the difference between sample and population variance?**

Population variance divides by $N$; sample variance divides by $n-1$ (Bessel’s correction) to produce an unbiased estimator of the population variance.

## Robust Statistics and Time Series

**11) How does Median Absolute Deviation detect outliers?**

$$\text{MAD} = \text{median}(|X_i - \text{median}(X)|)$$  
Modified Z-score $\approx 0.6745 \times (X_i - \text{median}) / \text{MAD}$. Flag absolute values greater than 3.5. More robust than mean $\pm$ 3 SD on skewed data.

**12) What is a Winsorized mean and when is it useful?**

Replace extreme values (e.g., beyond the 5th and 95th percentiles) with the percentile values themselves, then compute the mean. Reduces outlier influence while retaining more data than a pure trimmed mean. Useful for skewed business metrics such as revenue or session length.

**13) Explain autocorrelation at lag $k$.**

$$\rho_k = \frac{\text{Cov}(X_t, X_{t-k})}{\text{Var}(X_t)}$$  
Significant residual autocorrelation indicates the model has not captured temporal structure. Inspect ACF plots when diagnosing time-series models.

**14) Describe simple exponential smoothing.**

$$S_t = \alpha X_t + (1 - \alpha) S_{t-1}$$  
Higher $\alpha$ reacts faster to recent changes. Foundation of Holt-Winters and many production forecasting systems.

## Advanced A/B Testing and Causal Inference

**15) What is the difference between intent-to-treat and per-protocol analysis?**

Intent-to-treat analyzes users according to the variant they were randomized to, regardless of compliance. Per-protocol analyzes only those who followed the protocol. ITT preserves randomization and is the standard primary analysis; per-protocol can introduce selection bias.

**16) How would you estimate the effect of a feature that only some users in the treatment group actually used?**

This is a compliance / encouragement design. The ITT estimate is conservative. To estimate the effect on compliers, use instrumental variables (treatment assignment as instrument for actual usage) or principal stratification. Report both ITT and the local average treatment effect when appropriate.

**17) Explain the difference between confounding and selection bias in causal inference.**

Confounding is a common cause of treatment and outcome that is not controlled. Selection bias arises from conditioning on a collider or from non-random sample selection. Both can bias causal estimates; DAGs help distinguish them.

**18) When would you use difference-in-differences?**

When you have pre- and post-period data for treated and control units and the parallel trends assumption is plausible. The estimator is the difference in changes over time between the two groups. Useful when randomization is not possible (policy changes, feature rollouts by region).

**19) What is a propensity score and how is it used?**

The propensity score is the probability of receiving treatment given covariates. Matching, weighting, or stratification on the propensity score can balance covariates and reduce confounding under the assumption of no unmeasured confounders.

**20) How do you communicate uncertainty and practical significance to non-technical stakeholders?**

Report the point estimate, confidence interval, and practical impact in business units (e.g., “expected +0.8 percentage points in conversion, 95% CI [0.3, 1.3], roughly +$120k monthly revenue”). Distinguish statistical significance from business importance and mention any key assumptions or risks.
