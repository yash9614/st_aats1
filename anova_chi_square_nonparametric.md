# ANOVA, Chi-Square, Non-Parametric and Resampling Tests

> Topic guide added from *Practical Statistics for Data Scientists*, 2nd ed. (Bruce, Bruce & Gedeck), written in my own words. Chapter notes are in [docs/pdf_notes/practical_statistics_for_data_scientists/](docs/pdf_notes/practical_statistics_for_data_scientists/README.md). Code: [code/04_permutation_test.py](code/04_permutation_test.py), [code/05_anova_chisquare_multiple_testing.py](code/05_anova_chisquare_multiple_testing.py). Existing worked exercise: [codebasics_ttest_chisquared.md](codebasics_ttest_chisquared.md).

## Which test?

| Situation | Parametric | Non-parametric / resampling |
|-----------|-----------|------------------------------|
| 2 independent groups, numeric | Welch t-test | Mann–Whitney U, permutation test |
| 2 paired measurements | Paired t-test | Wilcoxon signed-rank, sign test |
| 3+ groups, numeric | One-way ANOVA (F) | Kruskal–Wallis, permutation ANOVA |
| 2 factors | Two-way ANOVA (with interaction) | Permutation-based |
| Counts in a table | Chi-square test | Fisher's exact test, resampled chi-square |
| Proportions, 2 groups | Two-proportion z-test | Permutation test, Fisher's exact test |

## One-way ANOVA

$$
SS_{between}=\sum_{g} n_g(\bar x_g-\bar x)^2,\quad
SS_{within}=\sum_g\sum_{i\in g}(x_{i}-\bar x_g)^2
$$

$$
F=\frac{SS_{between}/(k-1)}{SS_{within}/(N-k)} \sim F_{k-1,\,N-k}\text{ under }H_0
$$

- $H_0$: all group means are equal. A significant F says *some* group differs, so follow up with **Tukey's HSD** or adjusted pairwise tests.
- **Assumptions:** independence, roughly normal residuals, equal variances (check with Levene's test).
- **Permutation ANOVA:** shuffle the outcomes across groups and use the variance of the group means as the statistic. No normality is needed.
- **Two-way ANOVA:** $y = \mu + \alpha_i + \beta_j + (\alpha\beta)_{ij} + \varepsilon$, where the interaction term tests whether one factor's effect depends on the other.

**Worked example (from [code/05](code/05_anova_chisquare_multiple_testing.py)):** four page designs with five sessions each gave $F = 6.39$ on (3, 16) d.f., $p\approx0.005$. The permutation ANOVA gives $p \approx 0.006$ and Kruskal–Wallis gives $p\approx 0.014$, all consistent.

## Chi-square tests

$$
\chi^2=\sum\frac{(O-E)^2}{E},\qquad E_{ij}=\frac{R_i C_j}{N},\qquad df=(r-1)(c-1)
$$

- A **goodness of fit** test compares counts to a hypothesized distribution, with $df = k-1$.
- An **independence** test checks a contingency table.
- Use **Fisher's exact test** when the expected counts are below about 5.
- **Resampling version:** under $H_0$, deal the outcomes into the groups at random and recompute $\chi^2$.

## Permutation tests

1. Compute the observed statistic.
2. Pool the data, shuffle and re-split into the original group sizes. Recompute the statistic.
3. Repeat $R$ times. Then $p = \dfrac{\lvert\{\text{permuted} \ge \text{observed}\}\rvert + 1}{R + 1}$.

They suit skewed data, small samples, odd statistics such as medians, ratios or a 95th percentile, and unequal group sizes.

## Rank-based tests

- **Mann–Whitney U / Wilcoxon rank-sum**: is one group stochastically larger than the other?
- **Wilcoxon signed-rank**: paired data, using the ranks of the differences.
- **Kruskal–Wallis**: three or more groups, using ranks.
- **Spearman's ρ**: rank correlation.

These trade a little power under normality for robustness to outliers and skew.

## Multiple testing

| Method | Controls | Rule |
|--------|----------|------|
| Bonferroni | FWER | Reject if $p_i < \alpha/m$ |
| Holm | FWER (more powerful) | Sort the p-values, compare $p_{(i)}$ with $\alpha/(m-i+1)$, stop at the first failure |
| Benjamini–Hochberg | FDR | Find the largest $i$ with $p_{(i)} \le \frac{i}{m}\alpha$, then reject 1..$i$ |
| Tukey HSD | FWER over all pairwise mean comparisons | Studentized range |

```mermaid
flowchart TD
    S[Start] --> G{How many groups?}
    G -->|2| N2{Normal-ish / large n?}
    N2 -->|yes| T[Welch t-test]
    N2 -->|no| MW[Mann-Whitney / permutation]
    G -->|3+| N3{Normal-ish, equal var?}
    N3 -->|yes| AN[ANOVA F -> Tukey HSD]
    N3 -->|no| KW[Kruskal-Wallis / permutation ANOVA]
    G -->|categorical counts| CT{Expected counts >= 5?}
    CT -->|yes| CH[Chi-square]
    CT -->|no| FE[Fisher exact]
```
