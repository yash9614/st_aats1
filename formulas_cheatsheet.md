# Statistics Formulas Cheatsheet

Quick reference for commonly used formulas. All notation follows standard conventions.

## Descriptive Statistics

| Quantity | Formula |
|----------|---------|
| Mean | $\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$ |
| Sample Variance | $s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2$ |
| Sample Std Dev | $s = \sqrt{s^2}$ |
| Z-Score | $z = \frac{x - \mu}{\sigma}$ |
| IQR | $IQR = Q_3 - Q_1$ |
| Coefficient of Variation | $CV = \frac{s}{\bar{x}}$ |

## Probability & Distributions

| Distribution | PMF / PDF | Mean | Variance |
|--------------|-----------|------|----------|
| Bernoulli($p$) | $P(X=1)=p$ | $p$ | $p(1-p)$ |
| Normal($\mu,\sigma^2$) | $\frac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\mu$ | $\sigma^2$ |
| Standard Normal | $\phi(z) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2}$ | 0 | 1 |

## Inferential Statistics

| Quantity | Formula |
|----------|---------|
| Standard Error of Mean | $SE = \frac{\sigma}{\sqrt{n}}$ (or $s/\sqrt{n}$) |
| Confidence Interval (mean, known $\sigma$) | $\bar{x} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ |
| Confidence Interval (mean, unknown $\sigma$) | $\bar{x} \pm t_{\alpha/2, n-1}\frac{s}{\sqrt{n}}$ |
| One-sample Z-test | $Z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$ |
| One-sample t-test | $t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}$ |
| Two-sample Z-test (means) | $Z = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\sigma_1^2/n_1 + \sigma_2^2/n_2}}$ |
| Chi-squared Goodness of Fit | $\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i}$ |
| Chi-squared Independence | Same formula on contingency table |

## Decision Rules (Hypothesis Testing)

- **Critical value**: Reject $H_0$ if test statistic falls in rejection region.
- **p-value**: Reject $H_0$ if $p < \alpha$.
- Both methods are equivalent.

## Rules of Thumb

- Normal data: ~68% within $\pm 1\sigma$, ~95% within $\pm 2\sigma$, ~99.7% within $\pm 3\sigma$.
- Outlier flag: $|z| > 3$ or outside $[Q_1 - 1.5\,IQR,\ Q_3 + 1.5\,IQR]$.

## Robust Statistics & EDA (Practical Statistics for Data Scientists, Ch 1)

| Quantity | Formula |
|----------|---------|
| Weighted mean | $\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$ |
| Trimmed mean | $\bar{x}_{trim} = \frac{1}{n-2p}\sum_{i=p+1}^{n-p} x_{(i)}$ (sorted values) |
| Mean absolute deviation | $\frac{1}{n}\sum \lvert x_i - \bar{x} \rvert$ |
| Median absolute deviation | $\text{MAD} = \operatorname{median}(\lvert x_i - m \rvert)$, with $\sigma \approx 1.4826\,\text{MAD}$ |
| Pearson correlation | $r = \frac{\sum (x_i-\bar x)(y_i-\bar y)}{(n-1)s_x s_y}$ |
| Expected value | $E[X] = \sum x_i\,p(x_i)$ |

## More Distributions (Ch 2)

| Distribution | PMF / PDF | Mean | Variance |
|--------------|-----------|------|----------|
| Binomial($n,p$) | $\binom{n}{k}p^k(1-p)^{n-k}$ | $np$ | $np(1-p)$ |
| Poisson($\lambda$) | $\frac{\lambda^k e^{-\lambda}}{k!}$ | $\lambda$ | $\lambda$ |
| Exponential($\lambda$) | $\lambda e^{-\lambda x}$ | $1/\lambda$ | $1/\lambda^2$ |
| Chi-square($k$) | sum of $k$ squared standard normals | $k$ | $2k$ |
| Student's $t_\nu$ | heavier-tailed than the normal | $0$ | $\frac{\nu}{\nu-2}$ |

Details: [distributions.md](distributions.md)

## Sampling & Bootstrap (Ch 2)

| Quantity | Formula |
|----------|---------|
| Standard error (proportion) | $SE = \sqrt{\hat p(1-\hat p)/n}$ |
| CI for a proportion | $\hat p \pm z_{\alpha/2}\sqrt{\hat p(1-\hat p)/n}$ |
| Bootstrap SE | SD of $B$ statistics, each computed on a resample drawn with replacement |
| Bootstrap percentile CI | $[\,q_{\alpha/2},\ q_{1-\alpha/2}\,]$ of the bootstrap statistics |

## Tests (Ch 3)

| Quantity | Formula |
|----------|---------|
| Welch t (two samples) | $t = \frac{\bar x_1 - \bar x_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}}$ |
| Two-proportion z | $z = \frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)(1/n_1+1/n_2)}}$, with $\hat p$ the pooled rate |
| One-way ANOVA | $F = \frac{SS_B/(k-1)}{SS_W/(N-k)}$ |
| Chi-square expected count | $E_{ij} = R_i C_j / N$, $df=(r-1)(c-1)$ |
| Permutation p-value | $\frac{\#\{T^* \ge T_{obs}\}+1}{R+1}$ |
| Family-wise error | $1-(1-\alpha)^m$, Bonferroni $\alpha/m$ |
| Sample size (two proportions, approx.) | $n \approx \frac{(z_{1-\alpha/2}+z_{1-\beta})^2\,[p_1(1-p_1)+p_2(1-p_2)]}{(p_1-p_2)^2}$ per group |

## Regression (Ch 4)

| Quantity | Formula |
|----------|---------|
| OLS | $\hat\beta=(X^\top X)^{-1}X^\top y$ |
| Slope (simple) | $\hat b_1 = r\,s_y/s_x$ |
| RMSE | $\sqrt{\frac{1}{n}\sum (y_i-\hat y_i)^2}$ |
| $R^2$ / adjusted $R^2$ | $1-\frac{SS_{res}}{SS_{tot}}$, $\ 1-(1-R^2)\frac{n-1}{n-p-1}$ |
| AIC | $2P + n\log(RSS/n)$ |
| VIF | $1/(1-R_j^2)$ |
| Leverage cutoff | $h_{ii} > 2(p+1)/n$ |
| Cook's distance cutoff | $D_i > 4/(n-p-1)$ |

## Classification (Ch 5)

| Quantity | Formula |
|----------|---------|
| Logistic | $p = 1/(1+e^{-(b_0+b^\top x)})$, $\log\frac{p}{1-p} = b_0+b^\top x$ |
| Odds ratio | $e^{b_j}$ |
| Precision / Recall | $\frac{TP}{TP+FP}$ / $\frac{TP}{TP+FN}$ |
| Specificity | $\frac{TN}{TN+FP}$ |
| F1 | $2\cdot\frac{\text{precision}\cdot\text{recall}}{\text{precision}+\text{recall}}$ |
| Lift (top decile) | (rate of 1s in the top decile) / (overall rate of 1s) |

## ML & Unsupervised (Ch 6–7)

| Quantity | Formula |
|----------|---------|
| Euclidean / Manhattan | $\sqrt{\sum (x_i-u_i)^2}$ / $\sum \lvert x_i-u_i \rvert$ |
| Gini impurity | $\sum_k p_k(1-p_k)$ |
| Entropy | $-\sum_k p_k \log_2 p_k$ |
| K-means objective | $\sum_k \sum_{i\in C_k}\lVert x_i-\mu_k\rVert^2$ |
| PCA | Eigenvectors of the covariance matrix. The variance explained by PC $j$ is $\lambda_j/\sum\lambda$ |
| BIC | $P\ln n - 2\ln \hat L$ |

*Formulas in the sections above added from Practical Statistics for Data Scientists, 2nd ed. See the [chapter notes](docs/pdf_notes/practical_statistics_for_data_scientists/README.md).*

## Round 2 Additions (Krish Naik notes, Nrish_Karik_SataDience)

| Quantity | Formula |
|----------|---------|
| Percentile position ($n+1$ rule) | $\frac{p}{100}(n+1)$ in the sorted data |
| Population vs sample variance | $\sigma^2=\frac1N\sum(x_i-\mu)^2$, $\ s^2=\frac{1}{n-1}\sum(x_i-\bar x)^2$ |
| Covariance | $\operatorname{Cov}(X,Y)=\frac{1}{n-1}\sum(x_i-\bar x)(y_i-\bar y)$ |
| Uniform $U(a,b)$ | mean $\frac{a+b}{2}$, variance $\frac{(b-a)^2}{12}$ |
| Discrete uniform ($n$ values) | variance $\frac{n^2-1}{12}$ |
| Pareto survival | $P(X>x)=(x_m/x)^{\alpha}$ |
| Box-Cox | $\frac{x^\lambda-1}{\lambda}$ ($\lambda\ne0$), $\ln x$ ($\lambda=0$) |
| PDF from CDF | $f(x)=F'(x)$ |
| MAE / MSE / RMSE | $\frac1n\sum\lvert e_i\rvert$, $\ \frac1n\sum e_i^2$, $\ \sqrt{\text{MSE}}$ |
| F-beta | $(1+\beta^2)\frac{PR}{\beta^2P+R}$ |
| Ridge / Lasso penalty | $\lambda\sum\beta_j^2$ / $\lambda\sum\lvert\beta_j\rvert$ |
| Bias-variance | $E[(y-\hat f)^2]=\text{Bias}^2+\text{Var}+\sigma^2$ |
| Silhouette | $s(i)=\frac{b(i)-a(i)}{\max\{a(i),b(i)\}}$ |
| Isolation Forest score | $s(x,m)=2^{-E[h(x)]/c(m)}$ |
| Gradient descent | $\theta_j:=\theta_j-\alpha\,\partial J/\partial\theta_j$ |
| Eigen equation | $A\mathbf u=\lambda\mathbf u$ |

## Round 3 Additions (Krish Naik "Complete Statistics" + PSDS deep dives)

| Quantity | Formula |
|----------|---------|
| Coefficient of variation | $\text{CV}=s/\bar x$ (ratio-scale data only) |
| Excess kurtosis | $\frac{1}{n}\sum\left(\frac{x_i-\bar x}{s}\right)^4-3$ (0 for the normal) |
| Modified z-score | $M_i=0.6745\,(x_i-\tilde x)/\text{MAD}$; flag $\lvert M_i\rvert>3.5$ |
| Chebyshev | $P(\lvert X-\mu\rvert\ge k\sigma)\le 1/k^2$ |
| z-interval / t-interval | $\bar x\pm z_{\alpha/2}\,\sigma/\sqrt n$ and $\bar x\pm t_{\alpha/2,n-1}\,s/\sqrt n$ |
| One-proportion z | $z=(\hat p-p_0)/\sqrt{p_0(1-p_0)/n}$ |
| Two-tailed p from z | $p=2\,(1-\Phi(\lvert z\rvert))$ |
| Chi-square GOF / independence | $\chi^2=\sum (O-E)^2/E$; $df=k-1$ or $(r-1)(c-1)$; $E_{ij}=R_iC_j/N$ |
| Yates correction (2×2) | $\chi^2_Y=\sum(\lvert O-E\rvert-0.5)^2/E$ |
| One-way ANOVA | $SS_T=SS_B+SS_W$, $F=\dfrac{SS_B/(k-1)}{SS_W/(N-k)}$, $\eta^2=SS_B/SS_T$ |
| Two-way ANOVA model | $y_{ijk}=\mu+\alpha_i+\beta_j+(\alpha\beta)_{ij}+\varepsilon_{ijk}$ |
| Spearman (no ties) | $r_s=1-\dfrac{6\sum d_i^2}{n(n^2-1)}$ |
| Regression to the mean | $E[X_2\mid X_1]\approx\mu+\rho\,(X_1-\mu)$ |
| Poisson rate exact CI | $\left[\chi^2_{0.025}(2k)/2T,\ \chi^2_{0.975}(2k+2)/2T\right]$; 0 events: upper bound $\approx 3/T$ |

Details: [stats_casebook_worked_problems.md](stats_casebook_worked_problems.md), [data_types_sampling_missing_data.md](data_types_sampling_missing_data.md), [PSDS deep dives](docs/pdf_notes/practical_statistics_for_data_scientists/book_deep_dives.md).

Details: [descriptive_statistics_extras.md](descriptive_statistics_extras.md), [distributions.md](distributions.md), [model_evaluation_metrics.md](model_evaluation_metrics.md), [clustering_anomaly_detection.md](clustering_anomaly_detection.md), [math_foundations.md](math_foundations.md). Learning path: [ROADMAP.md](ROADMAP.md).

## Round 4 Additions (Practical Statistics for Data Scientists)

| Quantity | Formula |
|----------|---------|
| Trimmed mean (trim $k$ from each end) | $\bar x_{t}=\frac{1}{n-2k}\sum_{i=k+1}^{n-k}x_{(i)}$ |
| Mean absolute deviation | $\frac{1}{n}\sum_i \lvert x_i-\bar x\rvert$ |
| Cramér's V | $V=\sqrt{\chi^2/(n\cdot\min(r-1,c-1))}$ |
| Exponential survival / memoryless | $P(T>t)=e^{-\lambda t}$; $P(T>s+t\mid T>s)=P(T>t)$ |
| Weibull survival | $P(T>t)=\exp\!\big(-(t/\eta)^{\beta}\big)$ |
| Two-proportion z | $z=(\hat p_B-\hat p_A)/\sqrt{\hat p(1-\hat p)(1/n_A+1/n_B)}$, pooled $\hat p$ |
| Family-wise error (m independent tests) | $1-(1-\alpha)^m$ |
| Exhaustive permutation p | share of the $\binom{n_1+n_2}{n_1}$ splits at least as extreme as observed |
| Eta-squared | $\eta^2=SS_B/SS_T$ |
| Weighted least squares | $\hat\beta=(X^\top WX)^{-1}X^\top Wy$ |
| Gini / entropy | $1-\sum_k p_k^2$ and $-\sum_k p_k\log_2 p_k$ |
| Lift at depth $d$ | (positive rate in top $d$) / (overall positive rate) |
| Mahalanobis distance | $\sqrt{(\mathbf x-\mathbf z)^\top S^{-1}(\mathbf x-\mathbf z)}$ |
| Naive Bayes posterior | $P(C\mid x)\propto P(C)\prod_j P(x_j\mid C)$ |
| Standardized residual (contingency table) | $(O_{ij}-E_{ij})/\sqrt{E_{ij}}$ |
| Gower distance | average over variables of per-variable distances scaled to $[0,1]$ |

Details: [worked_examples_book_round4.md](worked_examples_book_round4.md), [book sections in depth](docs/pdf_notes/practical_statistics_for_data_scientists/book_sections_round4.md).
