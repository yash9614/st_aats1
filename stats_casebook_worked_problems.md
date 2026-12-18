# Statistics Casebook: Worked Problems with Checked Answers

> **Round 3 addition.** The problems below are adapted from the **"Complete Statistics"** folder of
> [krishnaik06/The-Grand-Complete-Data-Science-Materials](https://github.com/krishnaik06/The-Grand-Complete-Data-Science-Materials/tree/main/Complete%20Statistics):
> *Final Stats Intrerview Q&A.pdf*, the live-session notes *stats1–stats5.pdf*, *Stats_Practicals.ipynb* and
> *Hypothesis_Testing.ipynb*. I rewrote them in my own words and **recomputed every number**. Where a source answer was wrong,
> the fix is listed under [Corrections to the source](#corrections-to-the-source). The concepts are cross-referenced to
> *Practical Statistics for Data Scientists* (PSDS), 2nd ed., Chapters 1–3.
>
> Code: [code/17_casebook_inferential_tests.py](code/17_casebook_inferential_tests.py) and
> [code/18_descriptive_casebook_outliers.py](code/18_descriptive_casebook_outliers.py) reproduce every answer, with asserts.

## Contents

1. [How to attack any test question](#how-to-attack-any-test-question)
2. [Descriptive cases](#descriptive-cases)
3. [Outlier detection: z-score masking vs IQR vs robust z](#outlier-detection-z-score-masking-vs-iqr-vs-robust-z)
4. [Confidence intervals (z and t)](#confidence-intervals-z-and-t)
5. [z-tests: mean and proportion](#z-tests-mean-and-proportion)
6. [t-tests: paired and Welch](#t-tests-paired-and-welch)
7. [Chi-square: goodness of fit and independence (with and without Yates)](#chi-square-goodness-of-fit-and-independence)
8. [One-way ANOVA by hand, plus Tukey post-hoc](#one-way-anova-by-hand)
9. [Regression slope test](#regression-slope-test)
10. [An end-to-end A/B case](#an-end-to-end-ab-case)
11. [Simpson's paradox](#simpsons-paradox)
12. [Corrections to the source](#corrections-to-the-source)

---

## How to attack any test question

The live-session notes use a fixed recipe. It works for every problem below:

1. **Define** $H_0$ (no effect / status quo) and $H_1$. Decide **one- or two-tailed** from the wording. "Is different" means two-tailed. "Has increased" or "is at least" means one-tailed.
2. **Choose $\alpha$**, usually 0.05, and the matching **critical value** (for example $z_{0.975}=1.96$, or $z_{0.95}=1.645$ for one tail).
3. **Compute the test statistic.**
4. **Decide.** Reject $H_0$ if the statistic is beyond the critical value, or equivalently if $p<\alpha$. Otherwise **fail to reject** $H_0$. We never "accept" it. The court analogy in the notes: a "not guilty" verdict is not proof of innocence.

```mermaid
flowchart TD
    Q[What are you comparing?] --> M{Means}
    Q --> P{Proportions / counts}
    Q --> R{Relationship}
    M -->|1 sample, sigma known or n≥30| Z1[one-sample z]
    M -->|1 sample, sigma unknown| T1[one-sample t]
    M -->|same subjects twice| TP[paired t]
    M -->|2 independent groups| TW[Welch t]
    M -->|3+ groups| AN[one-way ANOVA → Tukey]
    P -->|1 proportion vs claim| ZP[one-proportion z]
    P -->|observed vs expected mix| GOF[chi-square goodness of fit]
    P -->|two categorical variables| IND[chi-square independence / Fisher if counts small]
    R -->|numeric vs numeric| REG[correlation / regression slope t-test]
```

---

## Descriptive cases

### Case D1: Monthly sales in three regions

Data (units sold, 7 months): North 12, 15, 14, 13, 17, 19, 20 · South 22, 21, 20, 23, 25, 26, 28 · West 32, 30, 31, 29, 30, 33, 35.

| Region | Mean | Population variance $\sigma^2$ | Population SD | Sample SD $s$ | CV $= s/\bar x$ |
|---|---|---|---|---|---|
| North | 15.71 | 7.92 | 2.81 | 3.04 | 0.193 |
| South | 23.57 | 7.10 | 2.66 | 2.88 | 0.122 |
| West | 31.43 | 3.67 | 1.92 | 2.07 | 0.066 |

**Reading.** West sells the most and is the most consistent. North is the most volatile in both absolute and relative terms.

The **coefficient of variation** $\text{CV}=s/\bar x$ is the right way to compare spread when the means differ a lot. It is not in PSDS, but it is a common interview question.

Population vs sample variance:

$$\sigma^2=\frac{1}{N}\sum (x_i-\mu)^2 \qquad s^2=\frac{1}{n-1}\sum (x_i-\bar x)^2$$

### Case D2: Recovery time under three treatments (median, range, IQR)

Data (days): A 5, 6, 4, 5, 7, 5, 6 · B 7, 8, 7, 9, 8, 7, 9 · C 5, 7, 6, 5, 6, 6, 5.

| Group | Median | Range | IQR (numpy linear) | IQR ($(n+1)p$ textbook rule) |
|---|---|---|---|---|
| A | 5 | 3 | 1.0 | 1.0 |
| B | 8 | 2 | 1.5 | 2.0 |
| C | 6 | 2 | 1.0 | 1.0 |

**Reading.** A recovers fastest (typical patient: 5 days). B is slowest. Spreads are similar.

**Lesson.** With small $n$, *quartiles depend on the interpolation rule*. Say which rule you used. PSDS makes the same point about percentiles in Ch. 1.

### Case D3: Page-load times with a glitch

Data (seconds): 3, 2.5, 2.8, 3.1, **15**.

- Mean = 5.28 with the 15 s value and 2.85 without it. The median is 3.0 either way.
- A log transform barely changes the skewness here (1.49 → 1.45). Logs tame *long right tails*, but they do not fix *one gross outlier*. Find out why it happened (a server glitch?), report the **median**, and say how you treated the point.
- **Charts.** A histogram (counts per bin) or a KDE density plot shows the shape of continuous load times. A **PMF** applies only to discrete counts, such as "number of slow loads per hour".

### Case D4: Mean vs median under an outlier (stats1 notes)

For $[1,2,2,3,4,5]$ the mean is 2.83 and the median is 2.5. Append 100 and the mean jumps to 16.71, while the median only moves to 3.

This is why PSDS calls the median **robust** and recommends trimmed means and medians for skewed data.

### Case D5: Areas under the normal curve (IQ)

IQ scores are roughly $N(100, 15^2)$.

- $P(\text{IQ}<85)=P(Z<-1)=0.1587$.
- $P(85<\text{IQ}<130)=P(-1<Z<2)=0.9772-0.1587=0.8186$.

z-score formula:

$$z=\frac{x-\mu}{\sigma}$$

Empirical rule: about 68%, 95% and 99.7% of values lie within 1, 2 and 3 SD. For *any* distribution, **Chebyshev's inequality** guarantees at least $1-1/k^2$ within $k$ SD: 75% within 2 SD and 89% within 3 SD.

---

## Outlier detection: z-score masking vs IQR vs robust z

The dataset in *Stats_Practicals.ipynb* is 31 values between 10 and 19 plus **102, 107, 108**.

| Method | Rule | Flags | Note |
|---|---|---|---|
| z-score | $\lvert z\rvert>3$, with $z=(x-\bar x)/\sigma$ | 102, 107, 108 | but their $z$ are only 3.06–3.29 |
| IQR fences | outside $[Q_1-1.5\,\text{IQR},\ Q_3+1.5\,\text{IQR}]=[7.5, 19.5]$ | 102, 107, 108 | quartiles are barely moved by the outliers |
| Robust (modified) z | $\lvert x-\text{median}\rvert/(1.4826\cdot\text{MAD})>3.5$ | 102, 107, 108 | MAD is robust to the outliers |

**Masking.** The outliers inflate the very mean and SD used to judge them. Here the mean and SD are 21.2 and 26.4 with the outliers, versus 13.0 and 2.1 without them. Add three more values around 105 and the $\lvert z\rvert>3$ rule flags **none** of the six. That is why the IQR and median/MAD rules (PSDS Ch. 1, "Robust estimates") are preferred for screening.

```mermaid
flowchart LR
    A[Suspicious value] --> B{Data roughly symmetric and few outliers?}
    B -->|yes| C[z-score rule, ideally with mean/SD from clean data]
    B -->|no / unsure| D[IQR fences or median-MAD rule]
    C --> E{Explainable error?}
    D --> E
    E -->|yes| F[fix or drop, and document]
    E -->|no| G[keep; use robust stats / transform; report sensitivity]
```

---

## Confidence intervals (z and t)

### Exam-score example (stats4/5 notes)

$\bar x = 520$ and $n=25$.

**(a) Population $\sigma=100$ known → z-interval.**

$$\bar x \pm z_{0.975}\frac{\sigma}{\sqrt n}=520\pm1.96\cdot\frac{100}{5}=520\pm39.2=(480.8,\ 559.2)$$

**(b) Only the sample SD $s=80$ is known → t-interval with $df=24$, $t^*=2.064$.**

$$520\pm2.064\cdot\frac{80}{5}=520\pm33.0=(487.0,\ 553.0)$$

**Interpretation.** If we repeated the sampling many times, 95% of intervals built this way would contain the true mean. It is *not* "a 95% chance the mean lies in this particular interval". PSDS Ch. 2 shows the same idea with bootstrap intervals.

---

## z-tests: mean and proportion

### Case Z1: Is the average still 52?

A supplier claims a mean of 52. A sample has $n=100$, $\bar x=54$ and $s=10$, with $\alpha=0.05$, two-tailed.

$$z=\frac{54-52}{10/\sqrt{100}}=2.00,\qquad p=2\,P(Z>2)=0.0455$$

Since $p<0.05$, **reject** $H_0$.

Note how close the call is. Had the question been one-tailed ("is the mean *higher*?"), $p=0.0228$.

### Case Z2: One-proportion z-test

A survey firm claims 70% of adults own a smartphone. In a sample of 200, 130 do ($\hat p=0.65$).

$$z=\frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}}=\frac{0.65-0.70}{\sqrt{0.7\cdot0.3/200}}=-1.54,\qquad p=0.123$$

**Fail to reject.** A 5-point shortfall is within sampling noise for $n=200$.

Notes:
- The standard error uses $p_0$ under $H_0$.
- The normal approximation needs $np_0\ge10$ and $n(1-p_0)\ge10$.

---

## t-tests: paired and Welch

### Case T1: Paired t-test (energy drink and stamina)

Fifteen people were measured before and after the drink. Work with the differences $d_i$:

$$t=\frac{\bar d}{s_d/\sqrt n},\qquad df=n-1$$

Here $t=4.84$, $df=14$ and $p=0.0003$, so **reject**: stamina rose.

**Why paired?** Each person is their own control, which removes between-person variability. An independent t-test on these data would waste that and lose power.

### Case T2: Welch two-sample t-test

When two independent groups may have unequal variances, use Welch's test:

$$t=\frac{\bar x_1-\bar x_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$$

It uses the Welch–Satterthwaite $df$. It is scipy's `equal_var=False` and the default in R. See [A/B case](#an-end-to-end-ab-case) for numbers.

---

## Chi-square: goodness of fit and independence

### Case C1: Goodness of fit (has the age mix changed?)

Last decade's town population was 20% under 18, 30% aged 18–35 and 50% over 35. A sample of 500 today has 121, 288 and 91.

Expected counts are 100, 150 and 250.

$$\chi^2=\sum\frac{(O-E)^2}{E}=\frac{21^2}{100}+\frac{138^2}{150}+\frac{159^2}{250}=232.5$$

With $df=k-1=2$ the critical value is 5.99, so **reject**: the distribution has shifted.

### Case C2: Independence (sex × smoker, seaborn *tips* counts)

| | Non-smoker | Smoker | Total |
|---|---|---|---|
| Male | 97 | 60 | 157 |
| Female | 54 | 33 | 87 |
| Total | 151 | 93 | 244 |

Expected count for each cell:

$$E_{ij}=\frac{\text{row}_i\cdot\text{col}_j}{N}$$

For Male/Non-smoker, $E=157\cdot151/244=97.16$. Every observed count is almost exactly its expected count, so the statistic is tiny: $\chi^2=0.0019$, $df=1$, $p=0.965$. There is **no association**.

**Yates correction.** `scipy.stats.chi2_contingency` applies Yates' continuity correction **by default for 2×2 tables**:

$$\chi^2_Y=\sum\frac{(\lvert O-E\rvert-0.5)^2}{E}$$

So a hand calculation matches scipy only with `correction=False`. This is a frequent source of "my numbers don't match" questions. With small expected counts (below 5), use **Fisher's exact test** instead (PSDS Ch. 3).

### Case C3: Gender × product preference

The table is $[[30,20],[25,25]]$. Without correction, $\chi^2=1.01$ and $p=0.315$. **No evidence** that preference depends on gender.

---

## One-way ANOVA by hand

The stats5 notes worked an ANOVA table with $k=3$ groups and $N=21$ observations. The numbers below are illustrative: three drug doses (0, 50, 100 mg), 7 patients each, measuring headache score.

- 0 mg: 9, 8, 7, 8, 8, 9, 8
- 50 mg: 7, 6, 6, 7, 8, 7, 6
- 100 mg: 4, 3, 2, 3, 4, 3, 2

Sums of squares:

$$SS_B=\sum_j n_j(\bar x_j-\bar x)^2,\qquad SS_W=\sum_j\sum_i (x_{ij}-\bar x_j)^2,\qquad F=\frac{SS_B/(k-1)}{SS_W/(N-k)}$$

| Source | SS | df | MS | F |
|---|---|---|---|---|
| Between | 98.67 | 2 | 49.33 | **86.3** |
| Within | 10.29 | 18 | 0.571 | |
| Total | 108.95 | 20 | | |

$F_{0.95}(2,18)=3.55$, and $86.3\gg3.55$, so **reject**: at least one dose mean differs. scipy's `f_oneway` gives the same F.

**After a significant ANOVA**, use a post-hoc test such as **Tukey HSD** to find *which* pairs differ while controlling the family-wise error rate (PSDS Ch. 3, "Multiple testing"). In the fertilizer example in code/17, A vs C and B vs C differ but A vs B does not.

**ANOVA family (stats5 notes):**

| Type | Design | Example |
|---|---|---|
| One-way | 1 factor, independent groups | 3 fertilizers → yield |
| Repeated measures | same subjects measured under each condition | the same runners timed on 3 diets |
| Factorial (two-way, …) | 2+ factors, including **interaction** | page design × device → time on page |

A two-way ANOVA with interaction is simulated in [code/19](code/19_book_gap_simulations.py). There, design B helps much more on mobile, so the interaction term is significant.

---

## Regression slope test

**Question:** does time on site predict spend? Fit $\text{spend}=b_0+b_1\cdot\text{time}+e$ with statsmodels OLS and test $H_0: b_1=0$ using

$$t=\frac{\hat b_1}{SE(\hat b_1)}$$

In the simulated data, $\hat b_1=2.56$ (SE 0.15), $p\approx10^{-31}$ and $R^2=0.75$.

**Caveats.**
- This is association, not causation. Engaged visitors may both stay longer and spend more.
- Check the residual plots (PSDS Ch. 4, "Regression diagnostics").

---

## An end-to-end A/B case

This case comes from the "industry" section of the Q&A PDF. Eight users saw the old page (A) and eight saw the new page (B).

| | Time on page (min) | Purchased? |
|---|---|---|
| A | 3, 5, 4, 6, 5, 5, 6, 4 | 0, 1, 0, 1, 1, 0, 0, 1 |
| B | 6, 7, 7, 7, 8, 6, 7, 8 | 1, 1, 1, 1, 1, 1, 0, 1 |

1. **Engagement.** A has mean 4.75 and $s$ 1.035. B has mean 7.00 and $s$ 0.756. Welch $t=4.97$, $p=0.0003$, so B keeps people longer.
2. **Conversion.** A converts 4/8 and B converts 7/8, giving the table $[[4,4],[1,7]]$.
   - $\chi^2=2.62$ ($p=0.106$) without correction.
   - $\chi^2=1.16$ ($p=0.281$) with Yates.
   - Fisher exact $p=0.282$.
   - **Not significant.** Expected counts are below 5, so Fisher is the right test.
3. **Business reading.** The conversion lift looks large (50% → 88%) but is far from proven with 16 users. Run a **power analysis** before the next test (PSDS Ch. 3; code/06).

---

## Simpson's paradox

A trend that holds in every subgroup can **reverse** when the groups are pooled, because a confounder drives which subgroup a case falls into. The source PDF explains this only in words. Here are numbers ([code/18](code/18_descriptive_casebook_outliers.py)):

| Severity | New drug | Old drug |
|---|---|---|
| Mild | 81/87 = **93.1%** | 234/270 = 86.7% |
| Severe | 192/263 = **73.0%** | 55/80 = 68.8% |
| **Pooled** | 273/350 = 78.0% | 289/350 = **82.6%** |

The new drug wins in both strata but loses overall, because it was mostly given to severe cases.

**Remedy:**
- Stratify, or adjust for the confounder (regression with the confounder as a covariate).
- Better still, randomize, so that treatment is independent of severity.

This links to PSDS Ch. 4 ("Confounding variables") and the A/B testing logic in Ch. 3.

---

## Corrections to the source

These are errors found in the reference material while recomputing. They are noted here as information only; the reference repo was not changed.

| Source | Source said | Correct | Why |
|---|---|---|---|
| Q&A PDF, regional sales use case | population variances North 8.96, South 6.8, West 4.67 | North **7.92**, South **7.10**, West **3.67** (sample variances 9.24, 8.29, 4.29) | arithmetic slips |
| Q&A PDF, z-test (mean 52 vs 54) | code computed `1 - norm.cdf(abs(z))` (one tail, p ≈ 0.023) and compared it with α = 0.05 for a two-tailed $H_1$ | two-tailed $p=2(1-\Phi(\lvert zvert))=0.0455$; the verdict (reject) happens to be the same here | a two-sided test doubles the tail area |
| Q&A PDF, industry A/B example | $t\approx-5.91$, SDs 1.16 / 0.76 | Welch $t=4.97$ (sign depends on order), $s_A=1.035$, $s_B=0.756$ | recomputed from the listed data |
| Q&A PDF, A/B purchases | $\chi^2\approx3.6$ (verdict: not significant) | $\chi^2=2.62$ uncorrected; the code shown calls `chi2_contingency`, which applies Yates by default (1.16); Fisher $p=0.28$; verdict unchanged | arithmetic; Yates default; small counts |
| Hypothesis_Testing.ipynb, two-sample test | references the undefined `classA_height` | the cell fails as written; define both samples before `ttest_ind` | bug |
| Hypothesis_Testing.ipynb, wording | "accepting null hypothesis" | "fail to reject $H_0$" | absence of evidence ≠ evidence of absence |
| Stats_Practicals.ipynb, z-score outliers | z-score rule presented as sufficient | works here only barely ($z$ ≈ 3.1–3.3); IQR or MAD is safer | masking |

## Related files

- [hypothesis_testing_worked_examples.md](hypothesis_testing_worked_examples.md): more tests, with PSDS-style resampling
- [anova_chi_square_nonparametric.md](anova_chi_square_nonparametric.md): ANOVA assumptions, Kruskal–Wallis, Mann–Whitney
- [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md): variable types, scales, sampling, missing data
- [interview_qa_complete_statistics.md](interview_qa_complete_statistics.md): interview questions for this material

## Round 9 notes on Complete Statistics & PSDS Ch. 2

- **Iris `petal_width` One-Way ANOVA (*Hypothesis_Testing.ipynb*):** Comparing `petal_width` across setosa ($0.246$), versicolor ($1.326$), and virginica ($2.026$) gives $F = 960.01$ ($p = 4.17 \times 10^{-85}$); Kruskal-Wallis confirms $H = 131.19$ ($p = 3.26 \times 10^{-29}$) without assuming equal variances. See [distributions_practical_examples.md §13](distributions_practical_examples.md#13-chi-square--f-variance-confidence-interval--iris-one-way-anova).
- **Two extra source-code pitfalls to watch:**
  1. *Hypothesis_Testing.ipynb* prints `"accept null hypothesis"` when $p \ge 0.05$; always report **"fail to reject $H_0$"**.
  2. *Practical Statistics for Data Scientists* Ch. 2 prints `stats.expon.rvs(0.2, size=100)` for rate $\lambda=0.2$; in SciPy the first positional argument is `loc`, not rate — pass `scale=1/0.2` instead.
