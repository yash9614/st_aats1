# Math Foundations for Statistics and ML (Linear Algebra and Calculus)

> **Sources:** Krish Naik notes in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats) (`main aim`, `0-What We Will Learn`, `1-Introduction To Linear algebra and Application`, `2-Scalar and Vectors`, `3-Vectors`, `15-Vector Length and Unit Vectors`, `15.1-Projection of vector on a line`, `8to9-Matrix Final`, `10-14 final transformation`, `16-18 Inverse function`, `19-eigen Vector And Eigen Value`, `1-4 final derivatives`, `9-Product Rule`, `10-12 Chain rule`, `PCA`) and [ML](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/ML) `linearregressionOLS`. Summarized in my own words. Code: [code/16_ols_gradient_descent_pca_math.py](code/16_ols_gradient_descent_pca_math.py). Phase 0 of the [ROADMAP](ROADMAP.md).

## Why this matters

Linear algebra, statistics and calculus are the three pillars of data science. Regression uses all three: data as matrices, least squares as a statistical criterion, and derivatives for optimization. PCA is an eigenvector problem. Neural nets are matrix products trained with the chain rule.

## Vectors

| Concept | Formula | Meaning |
|---------|---------|---------|
| Vector | $\mathbf v = (v_1,\dots,v_n)$ | A row of features (one data point) |
| Length (norm) | $\lVert\mathbf v\rVert=\sqrt{\sum v_i^2}$ | Euclidean distance from the origin |
| Unit vector | $\hat{\mathbf u}=\mathbf v/\lVert\mathbf v\rVert$ | Direction only, with length 1 |
| Dot product | $\mathbf a\cdot\mathbf b=\sum a_ib_i=\lVert a\rVert\lVert b\rVert\cos\theta$ | Similarity. 0 means orthogonal |
| Projection onto a unit vector $\mathbf u$ | $(\mathbf x\cdot\mathbf u)\,\mathbf u$ | The shadow of $\mathbf x$ on the line through $\mathbf u$ |
| Cosine similarity | $\frac{\mathbf a\cdot\mathbf b}{\lVert a\rVert\lVert b\rVert}$ | Used in NLP and recommender systems |

## Matrices and linear transformations

- A **matrix** $X$ ($n\times p$) is a dataset with $n$ rows (records) and $p$ columns (features).
- **Multiplication** $A\mathbf x$ applies a **linear transformation**: scaling, rotation, reflection or shearing. Neural-net layers compute $W\mathbf x+\mathbf b$.
- **Transpose** $X^\top$, **identity** $I$, **inverse** $A^{-1}$ (exists only if $\det A\ne0$), with $AA^{-1}=I$.
- **Covariance matrix** of centered data: $\Sigma=\frac{1}{n-1}X_c^\top X_c$.

## Eigenvalues and eigenvectors

$$
A\mathbf u=\lambda\mathbf u
$$

The direction of $\mathbf u$ doesn't change under $A$. It is only stretched, by a factor of $\lambda$. For a covariance matrix, the eigenvectors are orthogonal, and each $\lambda$ is the variance along its eigenvector.

## PCA, the geometric view

1. Standardize the features.
2. Find the unit vector $\mathbf u_1$ that **maximizes the variance of the projections** $X\mathbf u_1$. This is the eigenvector with the largest eigenvalue. Equivalently, it minimizes the squared distance from the points to the line.
3. $\mathbf u_2$ is orthogonal to $\mathbf u_1$ and captures the next most variance, and so on. Then $\operatorname{Var}(PC_1)>\operatorname{Var}(PC_2)>\dots$
4. Keep the first $k$ components, which takes the data from $p$ dimensions to $k$. This is **feature extraction**, as opposed to **feature selection**, which keeps a subset of the original columns. It helps with the **curse of dimensionality**.

The script checks that the eigenvectors of the covariance matrix match `sklearn.decomposition.PCA`, and that the variance of the PC1 scores equals $\lambda_1$.

## Calculus essentials

| Rule | Formula |
|------|---------|
| Derivative (slope) | $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$ |
| Power | $\frac{d}{dx}x^n=nx^{n-1}$ |
| Product | $(uv)'=u'v+uv'$ |
| Chain | $\frac{d}{dx}f(g(x))=f'(g(x))\,g'(x)$, the basis of backpropagation |
| Partial derivative | $\frac{\partial J}{\partial\theta_j}$, holding the other parameters fixed |

**In statistics:** the PDF is the derivative of the CDF, $f(x)=F'(x)$. See [distributions.md](distributions.md).

## Deriving OLS for simple regression

Minimize $S(\beta_0,\beta_1)=\sum_i (y_i-\beta_0-\beta_1x_i)^2$. Setting the partial derivatives to zero:

$$
\frac{\partial S}{\partial\beta_0}=-2\sum(y_i-\beta_0-\beta_1x_i)=0\ \Rightarrow\ \beta_0=\bar y-\beta_1\bar x
$$

$$
\frac{\partial S}{\partial\beta_1}=-2\sum x_i(y_i-\beta_0-\beta_1x_i)=0\ \Rightarrow\ \beta_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}
$$

In matrix form, $\hat{\boldsymbol\beta}=(X^\top X)^{-1}X^\top\mathbf y$.

## Gradient descent

Repeat until convergence, for each parameter $\theta_j$:

$$
\theta_j := \theta_j-\alpha\,\frac{\partial J(\theta)}{\partial\theta_j},\qquad J(\theta)=\frac{1}{2m}\sum_{i=1}^{m}\big(h_\theta(x_i)-y_i\big)^2
$$

- $\alpha$ is the learning rate. If it's too large the updates diverge, and if it's too small convergence is slow.
- Standardizing the features speeds convergence. In the script, gradient descent matches the closed-form OLS to 6 decimal places.
- For **logistic regression**, MSE with a sigmoid is non-convex, so it uses log-loss instead: $J=-\frac1m\sum[y\log\hat p+(1-y)\log(1-\hat p)]$. Log-loss is convex.

```mermaid
flowchart LR
    LA[Linear algebra: vectors, matrices, eigen] --> REG[Regression in matrix form]
    LA --> PCA[PCA = eigenvectors of covariance]
    CAL[Calculus: derivatives, chain rule] --> GD[Gradient descent]
    STAT[Statistics: least squares, likelihood] --> REG
    GD --> REG
    GD --> NN[Neural networks / backprop]
    LA --> NN
```

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [regression_correlation.md](regression_correlation.md)
