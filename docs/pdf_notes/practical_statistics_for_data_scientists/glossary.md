# PSDS Glossary: Key Terms in Plain English

> **Round 3 addition.** *Practical Statistics for Data Scientists* (2nd ed.) opens most sections with a "Key Terms" box. This page collects the terms from all 49 boxes, chapter by chapter. Each definition is my own one-line paraphrase. The "Also called" column lists the synonyms the book points out, since statisticians, ML engineers and software developers often use different words for the same thing. Terms that repeat across boxes (for example *z-score* and *K*) appear once, in the first relevant chapter.
>
> Chapter notes: [README](README.md) · Deep dives: [book_deep_dives.md](book_deep_dives.md)

## Chapter 1: Exploratory Data Analysis

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Numeric data** | values on a number scale; either continuous or discrete |  |
| **Continuous** | can take any value in an interval (height, time) | interval, float, numeric |
| **Discrete** | only whole-number values such as counts | integer, count |
| **Categorical** | values come from a fixed set of categories | enum, factor, nominal |
| **Binary** | categorical with exactly two levels (0/1, yes/no) | dichotomous, logical, indicator, boolean |
| **Ordinal** | categorical with a meaningful order (low/medium/high) | ordered factor |
| **Data frame** | rectangular table, rows = records, columns = features; the standard input for models |  |
| **Feature** | a column used as an input | attribute, input, predictor, variable |
| **Outcome** | the column you want to predict or explain | dependent variable, response, target, output |
| **Record** | one row of the table | case, example, instance, observation, pattern, sample |
| **Mean** | sum divided by count | average |
| **Weighted mean** | each value multiplied by a weight, summed, divided by the total weight | weighted average |
| **Median** | the middle value of the sorted data | 50th percentile |
| **Percentile** | the value below which P% of the data lie | quantile |
| **Weighted median** | the value where cumulative weight first reaches half the total |  |
| **Trimmed mean** | mean after dropping a fixed share of the smallest and largest values | truncated mean |
| **Robust** | barely affected by extreme values | resistant |
| **Outlier** | a value far from the bulk of the data | extreme value |
| **Deviation** | observed value minus a central estimate | error, residual |
| **Variance** | average squared deviation from the mean (n-1 in the denominator for samples) | mean squared error |
| **Standard deviation** | square root of the variance, in the data's own units |  |
| **Mean absolute deviation** | average absolute distance from the mean | l1-norm, Manhattan norm |
| **Median absolute deviation (MAD)** | median of absolute distances from the median; robust spread |  |
| **Range** | maximum minus minimum |  |
| **Order statistics** | values ranked from smallest to largest | ranks |
| **Interquartile range (IQR)** | 75th minus 25th percentile |  |
| **Boxplot** | box from Q1 to Q3 with a median line, whiskers, and points for outliers | box and whiskers plot |
| **Frequency table** | counts of values falling in each bin or interval |  |
| **Histogram** | bar chart of a frequency table, with bins on the x-axis |  |
| **Density plot** | smoothed histogram, usually from a kernel density estimate |  |
| **Mode** | the most frequent value or category |  |
| **Expected value** | probability-weighted average of outcomes (e.g. the value of an offer) |  |
| **Bar chart** | bars showing the count or share of each category |  |
| **Pie chart** | circle split into category shares; usually inferior to a bar chart |  |
| **Correlation coefficient** | number from -1 to 1 measuring linear association | Pearson's r |
| **Correlation matrix** | table of pairwise correlations between variables |  |
| **Scatterplot** | one point per record, plotted on two numeric axes |  |
| **Contingency table** | counts for each combination of two or more categorical variables | cross-tab |
| **Hexagonal binning** | 2D histogram with hexagonal cells, for large scatter data |  |
| **Contour plot** | topographic-style lines of equal 2D density |  |
| **Violin plot** | boxplot-like chart whose outline shows the density :: |  |

## Chapter 2: Data and Sampling Distributions

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Sample** | a subset drawn from a larger data set |  |
| **Population** | the full set the sample is meant to represent |  |
| **N (n)** | size of the population (sample) |  |
| **Random sampling** | every member has an equal chance of being selected |  |
| **Stratified sampling** | split into groups (strata), then randomly sample within each |  |
| **Stratum** | a homogeneous subgroup used for stratified sampling (plural: strata) |  |
| **Simple random sample** | random sample without stratification |  |
| **Bias** | systematic error |  |
| **Sample bias** | the sample misrepresents the population in a systematic way |  |
| **Selection bias** | bias caused by how observations were chosen |  |
| **Data snooping** | hunting through data until something "interesting" turns up |  |
| **Vast search effect** | false findings from running many models or questions on the same data |  |
| **Sample statistic** | a number computed from a sample |  |
| **Data distribution** | how individual values are spread |  |
| **Sampling distribution** | how a statistic varies across many samples |  |
| **Central limit theorem** | sample means tend to be normally distributed as n grows |  |
| **Standard error** | standard deviation of a statistic's sampling distribution |  |
| **Bootstrap sample** | a sample drawn with replacement from the observed data |  |
| **Resampling** | repeatedly re-drawing from the observed data (bootstrap, permutation) |  |
| **Confidence level** | share of intervals, built the same way, expected to contain the true value |  |
| **Interval endpoints** | the lower and upper limits of a confidence interval |  |
| **Error** | gap between a data point and a predicted or average value |  |
| **Standardize** | subtract the mean and divide by the SD |  |
| **z-score** | the standardized value of a single point | normalized value |
| **Standard normal** | normal distribution with mean 0 and SD 1 | z-distribution |
| **QQ-plot** | plots sample quantiles against theoretical quantiles to check the distribution |  |
| **Tail** | the long, thin end of a distribution where extreme values live |  |
| **Skew** | one tail is longer than the other |  |
| **Degrees of freedom** | adjusts a distribution for the number of estimated parameters (n-1 for one mean) | d.f. |
| **Student's t-distribution** | bell-shaped with fatter tails than the normal; used for small-sample means | t-distribution |
| **Trial** | one event with a discrete outcome (a coin flip) |  |
| **Success** | the outcome of interest, coded 1 | "1" |
| **Binomial** | having two possible outcomes | yes/no, 0/1, binary |
| **Binomial trial** | a single two-outcome trial | Bernoulli trial |
| **Binomial distribution** | number of successes in n independent trials with probability p | Bernoulli distribution (n = 1) |
| **Lambda (λ)** | event rate per unit of time or space |  |
| **Poisson distribution** | counts of events in an interval at a constant rate λ |  |
| **Exponential distribution** | time or distance between Poisson events |  |
| **Weibull distribution** | generalizes the exponential so the event rate can change over time (shape β, scale η) :: |  |

## Chapter 3: Statistical Experiments and Significance Testing

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Treatment** | the thing applied to subjects (a drug, a page design, a price) |  |
| **Treatment group** | subjects who receive the treatment |  |
| **Control group** | subjects who receive no treatment or the standard one |  |
| **Randomization** | assigning subjects to groups at random |  |
| **Subjects** | the units being tested (users, patients, plots) |  |
| **Test statistic** | the metric used to measure the treatment effect |  |
| **Null hypothesis** | "nothing but chance is going on" | H0 |
| **Alternative hypothesis** | the counterpoint to the null (the effect you suspect) | H1, Ha |
| **One-way test** | counts chance results in one direction only | one-tailed test |
| **Two-way test** | counts chance results in both directions | two-tailed test |
| **Permutation test** | pool the groups, reshuffle labels repeatedly, and see where the observed difference falls | randomization test, exact test |
| **With / without replacement** | whether a drawn item goes back into the pool before the next draw |  |
| **p-value** | probability, assuming H0, of a result at least as extreme as the one observed |  |
| **Alpha (α)** | threshold probability for declaring significance (often 0.05) | significance level |
| **Type 1 error** | concluding there is an effect when there is none (false positive) |  |
| **Type 2 error** | missing a real effect (false negative) |  |
| **t-statistic** | standardized difference between means, used in t-tests |  |
| **False discovery rate** | expected share of significant findings that are false, across many tests | FDR |
| **Alpha inflation** | the chance of at least one false positive grows with the number of tests |  |
| **Adjustment of p-values** | correcting for many tests (Bonferroni, Holm, FDR) |  |
| **Overfitting** | fitting noise as if it were signal |  |
| **Pairwise comparison** | a test between two of the groups |  |
| **Omnibus test** | a single test of overall variation among all groups |  |
| **Decomposition of variance** | splitting total variation into between-group, within-group and other parts |  |
| **F-statistic** | ratio of between-group to within-group variance |  |
| **SS** | sum of squared deviations from a mean | sum of squares |
| **Chi-square statistic** | how far observed counts are from expected counts |  |
| **Expected count** | the count anticipated under the null hypothesis | expectation |
| **Multi-arm bandit** | an experiment that shifts traffic to better-performing arms as it learns |  |
| **Arm** | one treatment in a bandit experiment |  |
| **Win** | the bandit's notion of success (a click, a purchase) |  |
| **Effect size** | the minimum effect you want the test to detect |  |
| **Power** | probability of detecting that effect at a given sample size |  |
| **Significance level** | the alpha used in the test :: |  |

## Chapter 4: Regression and Prediction

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Response** | the variable being predicted | dependent variable, Y, target, outcome |
| **Independent variable** | a variable used to predict the response | X, feature, attribute, predictor |
| **Intercept** | predicted Y when X = 0 | b0, β0 |
| **Regression coefficient** | change in predicted Y per unit change in X | slope, b1, β1, weights |
| **Fitted values** | predictions from the fitted line | predicted values, ŷ |
| **Residuals** | observed minus fitted | errors |
| **Least squares** | fit by minimizing the sum of squared residuals | ordinary least squares (OLS) |
| **Root mean squared error** | square root of the mean squared residual; typical prediction error | RMSE |
| **Residual standard error** | like RMSE but divided by the residual degrees of freedom | RSE |
| **R-squared** | share of the response's variance explained by the model | coefficient of determination |
| **t-statistic (coefficient)** | coefficient divided by its standard error |  |
| **Weighted regression** | least squares where some records count more than others |  |
| **Prediction interval** | range for a single new observation; wider than a confidence interval |  |
| **Extrapolation** | predicting outside the range of the training data; risky |  |
| **Dummy variables** | 0/1 columns that encode categories |  |
| **Reference coding** | one level is the baseline and gets no dummy column | treatment coding |
| **One-hot encoder** | one 0/1 column per level, including all levels |  |
| **Deviation coding** | each level compared with the overall mean | sum contrasts |
| **Correlated variables** | predictors that move together |  |
| **Multicollinearity** | predictors that are (nearly) redundant, which makes coefficients unstable | collinearity |
| **Confounding variable** | an omitted variable that affects both X and Y |  |
| **Main effect** | the effect of one predictor on its own |  |
| **Interaction** | the effect of one predictor depends on another's value |  |
| **Standardized residual** | residual divided by its standard error |  |
| **Influential value** | a point whose removal changes the fit a lot |  |
| **Leverage** | how unusual a point's X values are; its potential influence | hat-value |
| **Heteroskedasticity** | residual spread changes with the fitted value |  |
| **Partial residual plot** | shows one predictor's relationship with the response after removing the other predictors' effects | added-variable plot |
| **Polynomial regression** | adds powers of X (X², X³) |  |
| **Spline regression** | piecewise polynomials joined smoothly at knots |  |
| **Knots** | where the spline's polynomial pieces meet |  |
| **Generalized additive model** | regression where the smooth terms are chosen automatically | GAM |

## Chapter 5: Classification

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Conditional probability** | probability of A given that B happened, P(A given B) |  |
| **Posterior probability** | probability of an outcome after taking the predictors into account |  |
| **Covariance** | how two variables vary together, in their units |  |
| **Discriminant function** | the function that best separates the classes (LDA) |  |
| **Discriminant weights** | the coefficients of the discriminant function |  |
| **Odds** | p / (1 - p), the ratio of success to failure |  |
| **Logit** | maps a probability to the whole real line; the log of the odds | log odds |
| **Accuracy** | share of all cases classified correctly |  |
| **Confusion matrix** | table of predicted vs actual classes |  |
| **Sensitivity** | share of actual positives that are caught | recall, true positive rate |
| **Specificity** | share of actual negatives correctly rejected | true negative rate |
| **Precision** | share of predicted positives that are correct | positive predictive value |
| **ROC curve** | sensitivity vs 1 - specificity across thresholds |  |
| **AUC** | area under the ROC curve; 0.5 is random, 1 is perfect |  |
| **Lift** | how much better the model finds positives than random selection, by decile | gains |
| **Undersample** | use fewer majority-class records | downsample |
| **Oversample** | use more (or duplicated) minority-class records | upsample |
| **Up / down weight** | give minority or majority records more or less weight |  |
| **Data generation** | create synthetic records (e.g. SMOTE) :: |  |

## Chapter 6: Statistical Machine Learning

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Neighbor** | a record with similar predictor values |  |
| **Distance metric** | how dissimilarity is measured (Euclidean, Manhattan, Mahalanobis) |  |
| **Standardization** | rescale features to mean 0 and SD 1 | normalization, z-scores |
| **K** | number of neighbors in KNN, or clusters in K-means |  |
| **Recursive partitioning** | repeatedly split the data to make the groups purer |  |
| **Split value** | the predictor threshold where a split happens |  |
| **Node** | a split (internal node) or terminal group (leaf) in a tree |  |
| **Leaf** | end of a branch; holds the prediction | terminal node |
| **Impurity** | how mixed the classes are in a node (Gini, entropy) | heterogeneity |
| **Pruning** | cutting back a fully grown tree to reduce overfitting |  |
| **Ensemble** | combining predictions from many models | model averaging |
| **Bagging** | fit models on bootstrap samples and average them | bootstrap aggregation |
| **Random forest** | bagged trees that also sample predictors at each split | bagged decision trees |
| **Variable importance** | how much a predictor contributes to model performance |  |
| **Boosting** | fit models in sequence, each focusing on the previous models' errors |  |
| **AdaBoost** | early boosting that reweights misclassified records |  |
| **Gradient boosting** | each new model fits the residuals (the gradient of the loss) |  |
| **Stochastic gradient boosting** | gradient boosting that subsamples records and predictors each round (e.g. XGBoost) |  |
| **Regularization** | a penalty on model complexity that limits overfitting (L1, L2) |  |
| **Hyperparameters** | settings fixed before fitting (depth, learning rate, K) :: |  |

## Chapter 7: Unsupervised Learning

| Term | Plain-English meaning | Also called |
|---|---|---|
| **Principal component** | a linear combination of the predictors capturing maximum remaining variance |  |
| **Loadings** | weights of the original variables in a component | weights |
| **Screeplot** | variance explained by each component, used to choose how many to keep |  |
| **Cluster** | a group of similar records |  |
| **Cluster mean** | centroid: the mean vector of a cluster's records | centroid |
| **Dendrogram** | tree diagram of hierarchical merges and their distances |  |
| **Distance** | how far apart two records are |  |
| **Dissimilarity** | how far apart two clusters are (single, complete, average, Ward linkage) | linkage metric |
| **Scaling** | squashing or stretching variables to a common range |  |
| **Normalization** | subtract the mean and divide by the SD | standardization |
| **Gower's distance** | a distance for mixed numeric and categorical data, each variable scaled to 0–1 :: |  |

## How to use this page

- **Before an interview**, skim the "Also called" column. Being able to translate "feature = predictor = independent variable = attribute" signals fluency across the stats and ML communities.
- Pair it with [interview_questions.md](interview_questions.md) (book-based Q&A) and the repo-wide [MUST_KNOW_CONCEPTS.md](../../../MUST_KNOW_CONCEPTS.md).
