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


## Worked examples from the Stats notes (round 7)

> **Round 7 addition.** The Stats notes introduce vectors, matrices, transformations, eigen-decomposition, derivatives and gradient descent mostly with sketches. The examples below add the missing arithmetic, using the same kinds of small examples (student vectors, sensor readings, movie ratings, house data). Numbers are checked by [code/25_stats_math_worked_examples.py](code/25_stats_math_worked_examples.py). Source: [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats).

### Vectors as data records

A student's record can be written as a vector, for example $(\text{IQ}=90,\ \text{study hours}=2)$, and a set of quiz scores as $(70,72,71,73)$. Adding vectors combines matching components, which is how sensor readings or embedding vectors are aggregated:

$$
(3,5,7)+(2,4,6)=(5,9,13).
$$

Element-wise multiplication is used in feature engineering. Prices $(100,200)$ with discounts $(0.10,0.15)$ give discount amounts $(10,30)$. Scalar multiplication rescales every component, for example converting centimetres to metres with $0.01\times(160,170,180)=(1.60,1.70,1.80)$.

### Length, unit vector, dot product and cosine similarity

- Length of $(3,4)$: $\sqrt{9+16}=5$. Length of $(2,3,6)$: $\sqrt{4+9+36}=7$.
- Unit vector of $(3,4)$: $(3/5,\ 4/5)=(0.6,\ 0.8)$.
- Dot product of $(2,3)$ and $(4,5)$: $2\times4+3\times5=23$.

**Cosine similarity worked example.** Two users' ratings of five movies are $\mathbf a=(1,2,0,3,1)$ and $\mathbf b=(2,0,1,1,1)$.

$$
\mathbf a\cdot\mathbf b=2+0+0+3+1=6,\qquad \lVert\mathbf a\rVert=\sqrt{15}\approx3.873,\qquad \lVert\mathbf b\rVert=\sqrt7\approx2.646,
$$

$$
\cos\theta=\frac{6}{3.873\times2.646}\approx0.586 .
$$

The value is positive but well below 1, so the tastes are somewhat alike. Cosine similarity ignores vector length, so it compares rating patterns rather than how generously each user rates.

### Projection onto a line

The projection of $\mathbf x$ onto the line through $\mathbf v$ is

$$
\operatorname{proj}_{\mathbf v}\mathbf x=\frac{\mathbf x\cdot\mathbf v}{\mathbf v\cdot\mathbf v}\,\mathbf v .
$$

For $\mathbf x=(4,2)$ and $\mathbf v=(3,1)$: $\mathbf x\cdot\mathbf v=14$, $\mathbf v\cdot\mathbf v=10$, so the projection is $1.4\times(3,1)=(4.2,\ 1.4)$. Check: the residual $(4,2)-(4.2,1.4)=(-0.2,0.6)$ has dot product with $(3,1)$ equal to $-0.6+0.6=0$, so it is perpendicular to the line. Least squares and PCA both use this idea: the fitted values are projections of the response onto the space spanned by the predictors or components.

### Matrices: multiplication and transpose

Multiplying a $2\times3$ matrix by a $3\times2$ matrix gives a $2\times2$ matrix, with each entry a dot product of a row and a column:

$$
\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}
\begin{pmatrix}7&8\\9&10\\11&12\end{pmatrix}
=
\begin{pmatrix}58&64\\139&154\end{pmatrix}.
$$

For example the top-left entry is $1\times7+2\times9+3\times11=58$. The transpose swaps rows and columns, turning a $2\times3$ matrix into a $3\times2$ matrix. In data science, a dataset is a matrix, an image is a matrix of pixel values, and a confusion matrix summarizes predictions.

### Linear transformations

A linear transformation is a matrix applied to a vector.

| Transformation | Matrix | Effect on $(2,1)$ |
|---|---|---|
| Scale x by 2 | $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ | $(4,1)$ |
| Rotate $90^\circ$ anticlockwise | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | $(-1,2)$ |
| Reflect across the x-axis | $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ | $(2,-1)$ |
| Shear horizontally | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | $(3,1)$ |

Rotation and reflection keep lengths; scaling changes them. Normalization of features is a scaling-type transformation.

### Inverse of a function or matrix

The inverse undoes the original operation: $f^{-1}(f(x))=x$. For $f(x)=2x+3$, solve $y=2x+3$ for $x$: $f^{-1}(y)=(y-3)/2$. Check: $f(4)=11$ and $(11-3)/2=4$. For a $2\times2$ matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, the inverse exists when $ad-bc\ne0$:

$$
\begin{pmatrix}2&1\\1&1\end{pmatrix}^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix},
$$

because the determinant is $2-1=1$ and the product of the two matrices is the identity.

### Eigenvalues and eigenvectors, worked

For $A=\begin{pmatrix}4&2\\2&3\end{pmatrix}$, solve $\det(A-\lambda I)=0$:

$$
(4-\lambda)(3-\lambda)-4=\lambda^2-7\lambda+8=0,\qquad \lambda=\frac{7\pm\sqrt{17}}{2}\approx 5.562\ \text{and}\ 1.438 .
$$

For $\lambda\approx5.562$, $(A-\lambda I)\mathbf u=0$ gives $u_2\approx0.781\,u_1$, so a unit eigenvector is about $(0.788,\ 0.615)$. For $\lambda\approx1.438$ it is about $(-0.615,\ 0.788)$. Check: $A\mathbf u=\lambda\mathbf u$, and the two eigenvectors are perpendicular because $A$ is symmetric. In PCA these directions are the principal components of a covariance matrix, and the eigenvalues are the variances along them.

### Derivatives, worked

| Rule | Example | Result |
|---|---|---|
| Power | $f(x)=3x^4$ | $f'(x)=12x^3$; at $x=2$, $f'=96$ |
| Sum and constant | $f(x)=4x^3-6x^2+2x+100$ | $f'(x)=12x^2-12x+2$ |
| Exponential and log | $e^x$, $\ln x$ | $e^x$, $1/x$ |
| Trig | $\sin x$, $\cos x$ | $\cos x$, $-\sin x$ |
| Product | $f(x)=x^2\cos x$ | $2x\cos x-x^2\sin x$ |
| Chain | $y=(3x^2+2x+1)^5$ | $5(3x^2+2x+1)^4(6x+2)$ |
| Chain | $y=\sin(4x^3+x)$ | $\cos(4x^3+x)\,(12x^2+1)$ |

**Tangent line.** Take $f(x)=x^2-6x+1$. Then $f'(x)=2x-6$, so $f'(0)=-6$ and $f(0)=1$. The tangent at $x=0$ is $y=-6x+1$. The derivative is the slope of this line, which is how gradient descent knows which way is downhill.

### Gradient descent, step by step

Fit $h(x)=\theta x$ to the points $(1,1)$, $(2,2)$, $(3,3)$ with cost $J(\theta)=\frac1m\sum(\theta x_i-y_i)^2$. The true value is $\theta=1$, where $J=0$.

$$
\frac{dJ}{d\theta}=\frac{2}{m}\sum(\theta x_i-y_i)\,x_i .
$$

| Step | $\theta$ | Gradient | $J(\theta)$ |
|---|---|---|---|
| Start | 0.5 | $-4.667$ | 1.1667 |
| After 1 update, $\alpha=0.1$ | 0.9667 | $-0.311$ | 0.0052 |
| After 2 updates | 0.9978 | $-0.021$ | 0.000023 |

Each update is $\theta:=\theta-\alpha\,dJ/d\theta$. The negative gradient at the start means $\theta$ is too small, so the update increases it. The estimates move quickly toward 1 and then slow down as the gradient shrinks.

---

[ROADMAP](ROADMAP.md) · [Must-know](MUST_KNOW_CONCEPTS.md) · [regression_correlation.md](regression_correlation.md)
