# Krish Naik Stats Notes — Extracted Key Concepts

Cleaned and structured notes extracted via OCR from the image-based PDF lectures in [Nrish_Karik_SataDience/Stats](https://github.com/yash9614/Nrish_Karik_SataDience/tree/main/Stats).

---

## 1. Central Limit Theorem (CLT)

**Source:** `12-Central+Limit+Theorem.pdf`

**Key points from the notes:**
- The CLT relies on the **sampling distribution** (the probability distribution of a statistic over many samples).
- The sampling distribution of the **sample mean** becomes approximately **normal** when the sample size is large enough, **regardless of the original population distribution** (normal, Poisson, binomial, etc.).
- Rule of thumb: $n \geq 30$ is usually sufficient.
- Notation from notes: Sample mean $\bar{X} \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ for large $n$.
- Population data: $x_1, x_2, \dots$ with mean $\mu$ and variance $\sigma^2$.
- The sampling distribution of the mean is Gaussian/Normal.

**Interview takeaway:** Even if the population is not normal, the distribution of sample means is approximately normal for large samples. This is why we can use z-tests and t-tests in practice.

---

## 2. Normal / Gaussian Distribution

**Source:** `6-Normal+Guassian+Distribution.pdf`

**Key points:**
- Continuous probability distribution for a real-valued random variable.
- Bell-shaped curve.
- Notation: $X \sim \mathcal{N}(\mu, \sigma^2)$
- Parameters: Mean $\mu$, Variance $\sigma^2$
- Mean = Median = Mode (symmetric).
- Examples given: Weights of students, Heights of students, etc.

**Empirical Rule (68-95-99.7 Rule)** from the notes:
- ~68% of data within $\pm 1\sigma$
- ~95% within $\pm 2\sigma$
- ~99.7% within $\pm 3\sigma$

---

## 3. Standard Normal Distribution & Z-Score

**Source:** `7-Standard+Normal+Distribution+And+Z+score.pdf`

**Key points:**
- Standard Normal: Mean = 0, Standard Deviation = 1.
- Z-score formula: $z = \frac{x - \mu}{\sigma}$
- Answers the question: "How many standard deviations is this value away from the mean?"
- Used to standardize any normal distribution.

---

## 4. Hypothesis Testing Mechanism

**Source:** `1.0-Hypothesis+Testing+And+Mechanism.pdf`

**Key points from the notes:**
- Inferential statistics: drawing conclusions about a population from sample data.
- **Null Hypothesis (H₀):** The assumption you begin with (e.g., "person is not guilty", "no difference").
- **Alternative Hypothesis (H₁):** The opposite of the null (e.g., "person is guilty").
- Process:
  1. State H₀ and H₁
  2. Collect data / perform experiment
  3. Calculate test statistic
  4. Decide: Accept H₀ or Reject H₀
  - *Correction:* say **fail to reject H₀** rather than "accept H₀". A non-significant result means the data did not provide enough evidence against H₀, not that H₀ is true.
- Example in notes: College pass percentage (sample vs hypothesized population percentage).

---

## 5. P-Value

**Source:** `2.0-P+value.pdf`

**Key points:**
- The p-value is the probability of observing the data (or something more extreme) if the null hypothesis is true.
- Used to decide whether to reject H₀.
- Example in notes: Coin fairness test (H₀: coin is fair, p = 0.5).
- Significance level ($\alpha$) is the threshold for rejection (commonly 0.05).
- If p-value < $\alpha$ → reject H₀.

---

## Additional Topics Covered in the PDF Folder

(From filenames + standard knowledge aligned with the notes style)

| Topic | File | Core Idea |
|-------|------|-----------|
| Measures of Central Tendency | `1-Measure+Of+Central+Tendency.pdf` | Mean, Median, Mode |
| Measures of Dispersion | `2-Measure+Of+Dispersion.pdf` | Variance, SD, Range |
| Bernoulli Distribution | `3-Bernoulli+Distribution.pdf` | Single success/failure trial |
| Binomial Distribution | `4-Binomial+Distribution.pdf` | Multiple independent trials |
| Poisson Distribution | `5-Poisson+Distribution.pdf` | Rare event counts |
| Uniform Distribution | `8-Uniform+Distribution.pdf` | Equal probability |
| Log-Normal | `9-Log+Normal+Distribution.pdf` | Log of variable is normal |
| Power Law & Pareto | `10-Power+Law...`, `11-Pareto...` | Heavy-tailed distributions |
| Type I & Type II Errors | `7.0-type1+and+type+2+error.pdf` | False positive vs false negative |
| Z-test vs T-test | `6.0-ztestvsttest.pdf` | When to use each |
| Bayes Theorem | `8.0-Bayes+theorem.pdf` | Updating beliefs with evidence |
| Correlation | `8-Correlation+And+Coefficient.pdf` | Strength of linear relationship |

---

## How to Use These Notes

1. Use this file for quick conceptual review and interview prep.
2. Refer to the original PDFs in the source repo for handwritten diagrams and examples.
3. Cross-reference with the existing files in this repo (`inferential_statistics.md`, `descriptive_statistics_outliers.md`, interview Q&A, etc.).


