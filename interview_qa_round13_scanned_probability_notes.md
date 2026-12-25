# Statistics Interview Questions from a Scanned Probability Notes PDF (Round 13)

> **Round 13.** Questions distilled from a 286-page scanned (image-only) set of handwritten probability notes. The pages carry no title page; several worked examples are marked as coming from Sheldon Ross, and the notes run from counting methods through probability, random variables, joint distributions, expectation, covariance, the standard distributions, conditional expectation and waiting-time problems.
>
> Answers are written in my own words. Where the handwritten solution in the notes is wrong, incomplete or inconsistent, the entry says so under **Correction**. Every number below is checked by [code/31_round13_scanned_notes_checks.py](code/31_round13_scanned_notes_checks.py). Page numbers refer to the PDF page.
>
> **Related notes:** [probability theory](probability_theory.md) · [distributions](distributions.md) · [practical distribution examples](distributions_practical_examples.md) · [Round 9 interview Q&A](interview_qa_distributions_and_applied_round9.md) · [Round 12 interview Q&A](interview_qa_round12_pdf_compilation.md)

---

## Contents

- [A. Counting](#a-counting-1-13)
- [B. Conditional probability and Bayes](#b-conditional-probability-and-bayes-14-19)
- [C. Expectation by indicators and conditioning](#c-expectation-by-indicators-and-conditioning-20-25)
- [D. Random variables and distributions](#d-random-variables-and-distributions-26-38)
- [E. Covariance, correlation and conditional expectation](#e-covariance-correlation-and-conditional-expectation-39-44)
- [F. Waiting times and recursive expectation](#f-waiting-times-and-recursive-expectation-45-52)
- [G. Corrections to the handwritten solutions](#g-corrections-to-the-handwritten-solutions)
- [H. Coverage map of the notes](#h-coverage-map-of-the-notes)

---

## A. Counting (1-13)

### Q1. How many ordered pairs $(a, b)$ of positive integers satisfy $\operatorname{lcm}(a, b) = 3^4 \cdot 7^3$? (page 6)

Work prime by prime. Write $a = 3^{x_1} 7^{y_1}$ and $b = 3^{x_2} 7^{y_2}$. The LCM takes the larger exponent of each prime, so $\max(x_1, x_2) = 4$ and $\max(y_1, y_2) = 3$.

- Exponents of 3 range over $0,\dots,4$: $5^2 = 25$ pairs, of which $4^2 = 16$ have both exponents at most 3, leaving $25 - 16 = 9$.
- Exponents of 7 range over $0,\dots,3$: $4^2 - 3^2 = 16 - 9 = 7$.

The primes are independent, so there are $9 \cdot 7 = 63$ ordered pairs. In general, for a prime power $p^k$ there are $(k+1)^2 - k^2 = 2k + 1$ ordered exponent pairs.

### Q2. A committee of 11 is chosen from 8 men and 5 women. Let $m$ be the number of committees with at least 6 men and $n$ the number with at least 3 women. Compare $m$ and $n$. (page 16)

A committee of 11 from 13 people always has at least 6 men, because fewer than 6 men would need more than 5 women. Likewise it always has at least 3 women, because fewer than 3 women would need more than 8 men. So both counts equal the total number of committees:

$$
m = n = \binom{13}{11} = 78.
$$

Checking directly: $m = \binom{8}{6}\binom{5}{5} + \binom{8}{7}\binom{5}{4} + \binom{8}{8}\binom{5}{3} = 28 + 40 + 10 = 78$, and the "at least 3 women" cases are exactly the same three terms.

### Q3. A paper has 3 sections of 5 questions each. A candidate answers 5 questions, at least one from each section. How many ways can the questions be chosen? (pages 16-17)

Split 5 into three positive parts, up to 5 each. The patterns are $(3,1,1)$ and $(2,2,1)$, each in 3 orders.

$$
3\binom{5}{3}\binom{5}{1}\binom{5}{1} + 3\binom{5}{2}\binom{5}{2}\binom{5}{1} = 3 \cdot 250 + 3 \cdot 500 = 2250.
$$

### Q4. A basketball team of 12 is picked from 18 players. Count the teams when (i) three particular players must be included, (ii) two particular players are excluded, (iii) three are included and two others rejected, (iv) two particular players may not both be in the team. (page 18)

- (i) $\binom{15}{9} = 5005$
- (ii) $\binom{16}{12} = 1820$
- (iii) $\binom{13}{9} = 715$
- (iv) total minus teams containing both: $\binom{18}{12} - \binom{16}{10} = 18564 - 8008 = 10556$

### Q5. Four shoes are picked from 5 different pairs. In how many ways do the four shoes contain (1) exactly one complete pair, (2) exactly two complete pairs, (3) no complete pair? (page 19)

- (2) Choose the two pairs: $\binom{5}{2} = 10$.
- (1) Choose the complete pair (5 ways). The other two shoes must come from two different remaining pairs and not match: $\binom{4}{2} \cdot 2 \cdot 2 = 24$. So $5 \cdot 24 = 120$.
- (3) Total selections $\binom{10}{4} = 210$, minus the two cases above: $210 - 120 - 10 = 80$.

**Correction.** The handwritten working for part (1) ends at 28. Enumerating all $\binom{10}{4}$ selections gives 120 selections with exactly one pair, 10 with two pairs and 80 with none.

### Q6. How many distinct arrangements of the letters of HONOLULU have no two identical letters next to each other? (page 31)

HONOLULU has 8 letters: H and N once, and O, L, U twice each. Use inclusion-exclusion on the events "the two O's are adjacent", and likewise for L and U.

$$
\frac{8!}{2!\,2!\,2!} - 3\cdot\frac{7!}{2!\,2!} + 3\cdot\frac{6!}{2!} - 5! = 5040 - 3780 + 1080 - 120 = 2220.
$$

### Q7. $n$ letters are put into $n$ addressed envelopes at random. How many ways give (1) no letter in its own envelope, (2) exactly two letters correct, (3) exactly five letters wrong? (pages 33, 36)

1. The derangement count $!n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}$, rounded to the nearest integer.
2. Choose the two correct letters, then derange the rest: $\binom{n}{2}\, !(n-2)$.
3. Five letters wrong means $n - 5$ are correct, so $\binom{n}{n-5}\, !5 = \binom{n}{5} \cdot 44$.

For $n = 7$: $!7 = 1854$, and exactly two correct gives $\binom{7}{2} \cdot !5 = 21 \cdot 44 = 924$.

### Q8. Six cards go into six numbered envelopes, none in its own envelope, and card 1 must go into envelope 2. How many ways? (pages 34, 37)

Split on where card 2 goes.

- Card 2 goes into envelope 1: cards 1 and 2 swap, and the other four are deranged: $!4 = 9$.
- Card 2 does not go into envelope 1: treat envelope 2 as card 2's "own" envelope. Then the five items 2, 3, 4, 5, 6 are deranged over envelopes 1, 3, 4, 5, 6: $!5 = 44$.

Total $9 + 44 = 53$, which is option (C) in the notes.

### Q9. Six people are put into four rooms, each room holding one or two people. How many ways? (page 40)

The room sizes must be $2, 2, 1, 1$. Choose which rooms get two people: $\binom{4}{2} = 6$. Then assign the six people to rooms of those sizes: $\frac{6!}{2!\,2!} = 180$. Total $6 \cdot 180 = 1080$. This treats rooms as distinct and people inside a room as unordered.

### Q10. In how many ways can 10 different books be given to 3 students so that each student gets at least one book? (page 31)

Each book goes to any of 3 students, then remove the distributions that miss at least one student:

$$
3^{10} - \binom{3}{1} 2^{10} + \binom{3}{2} 1^{10} = 59049 - 3072 + 3 = 55980.
$$

### Q11. Stars and bars: identical items and non-negative integer solutions. (pages 44-45)

- 10 identical coins to 5 beggars, each at least one: $\binom{9}{4} = 126$.
- 21 identical apples to 3 children, each at least 2: give 2 to each first, then share 15 freely: $\binom{17}{2} = 136$.
- $x + y + z = 12$ with $x, y, z \ge 0$: $\binom{14}{2} = 91$.
- Same equation with $x \ge 2$: set $x' = x - 2$, so $x' + y + z = 10$ and $\binom{12}{2} = 66$.

### Q12. How many integers from 1 to 1000 are divisible by 2, 3 or 5? (page 52)

$$
\left\lfloor \tfrac{1000}{2} \right\rfloor + \left\lfloor \tfrac{1000}{3} \right\rfloor + \left\lfloor \tfrac{1000}{5} \right\rfloor - \left\lfloor \tfrac{1000}{6} \right\rfloor - \left\lfloor \tfrac{1000}{10} \right\rfloor - \left\lfloor \tfrac{1000}{15} \right\rfloor + \left\lfloor \tfrac{1000}{30} \right\rfloor
= 500 + 333 + 200 - 166 - 100 - 66 + 33 = 734.
$$

### Q13. Circular arrangements and necklaces. (pages 27-28)

- 7 men and 7 women around a table, alternating: seat the men in $(7-1)!$ ways, then the women in the 7 gaps in $7!$ ways, and the two patterns (man on a woman's left or right) give a factor 2: $2 \cdot 6! \cdot 7! = 7{,}257{,}600$.
- 5 boys and 3 girls around a table with a particular boy and girl adjacent: tie the pair together, giving 7 units, $(7-1)! \cdot 2 = 1440$.
- 20 people around a table with exactly one person between A and B: place A, put B two seats away on either side (2 choices), and the gap on either side of A (2 choices), then arrange the other 18: $2 \cdot 2 \cdot 18!$.
- Necklaces from 4 of 10 different beads: choose the beads $\binom{10}{4}$, arrange them in a circle $(4-1)!$ ways, and divide by 2 because a necklace can be flipped: $\binom{10}{4} \cdot 3 = 630$.

---

## B. Conditional probability and Bayes (14-19)

### Q14. Two dice are rolled until the sum is 5 or 7. What is the probability that 5 appears before 7? (page 90)

Each roll gives sum 5 with probability $4/36$ and sum 7 with probability $6/36$. Rolls that give neither are ignored, so

$$
P = \frac{4/36}{4/36 + 6/36} = \frac{4}{10} = \frac{2}{5}.
$$

### Q15. Three paths have monster probabilities 0.30, 0.60 and 0.75, and a path is chosen at random. (a) What is the chance of getting out alive? (b) If the person meets a monster, what is the chance that the first path was taken? (pages 94-95)

(a) $P(\text{monster}) = \frac{0.30 + 0.60 + 0.75}{3} = 0.55$, so $P(\text{alive}) = 0.45$.

(b) $P(\text{first path} \mid \text{monster}) = \frac{\tfrac13 \cdot 0.30}{0.55} = \frac{0.10}{0.55} = \frac{2}{11} \approx 0.182$.

### Q16. A bag has 5 fair coins and 7 coins with $P(H) = 2/3$. A coin is drawn and tossed, and it lands heads. What is the probability that the next toss of the same coin is heads? (page 97)

Posterior after one head:

$$
P(\text{fair} \mid H) = \frac{\tfrac{5}{12}\cdot\tfrac12}{\tfrac{5}{12}\cdot\tfrac12 + \tfrac{7}{12}\cdot\tfrac23} = \frac{5/24}{19/24} = \frac{5}{19}.
$$

The next toss is heads with probability $\frac{5}{19}\cdot\frac12 + \frac{14}{19}\cdot\frac23 = \frac{157}{258} \approx 0.609$.

### Q17. Bag A has 3 white and 2 black balls; bag B has 2 white and 2 black. One ball moves from A to B, and a ball drawn from B is white. What is the probability that the moved ball was white? (page 95)

$$
P(W_A \mid W_B) = \frac{\tfrac35 \cdot \tfrac35}{\tfrac35 \cdot \tfrac35 + \tfrac25 \cdot \tfrac25} = \frac{9}{13} \approx 0.692.
$$

### Q18. $P(T) = 0.6$, $P(S \mid T) = 0.3$ and $P(S \mid T^c) = 0.6$. Find $P(T \mid S)$ to two decimals. (page 99)

$$
P(S) = 0.6 \cdot 0.3 + 0.4 \cdot 0.6 = 0.42, \qquad P(T \mid S) = \frac{0.18}{0.42} \approx 0.43.
$$

**Correction.** The handwritten solution computes $P(T^c \mid S) = 0.12/0.48 = 0.25$. The numerator uses $P(T^c) = 0.4$ with $P(S \mid T) = 0.3$, mixing the event and its complement, and the denominator $0.48$ does not match $P(S) = 0.42$. The question asks for $P(T \mid S)$, which is about $0.43$.

### Q19. $P(P) = 1/4$, $P(P \mid Q) = 1/2$ and $P(Q \mid P) = 1/3$. Find $P(P^c \mid Q^c)$. (page 100)

$P(P \cap Q) = P(Q \mid P) P(P) = 1/12$, and $P(Q) = P(P \cap Q)/P(P \mid Q) = 1/6$. Then

$$
P(P^c \cap Q^c) = 1 - P(P) - P(Q) + P(P \cap Q) = 1 - \tfrac14 - \tfrac16 + \tfrac{1}{12} = \tfrac23,
$$

$$
P(P^c \mid Q^c) = \frac{2/3}{5/6} = \frac{4}{5}.
$$

---

## C. Expectation by indicators and conditioning (20-25)

### Q20. A quiz contestant can try question 1 (worth 200, success probability 0.6) or question 2 (worth 100, success probability 0.8). A wrong first answer ends the game. Which question should be tried first? (page 153)

- Question 1 first: $0.6 \cdot (200 + 0.8 \cdot 100) = 168$.
- Question 2 first: $0.8 \cdot (100 + 0.6 \cdot 200) = 176$.

Trying the easier, lower-value question first gives the higher expected winnings, 176 against 168.

### Q21. Three buses carry 36, 40 and 44 of 120 students. One student is chosen at random and $X$ is the number of students on that student's bus. Find $E[X]$. (page 154)

The chosen student is more likely to come from a larger bus, so this is not the average bus size. 

$$
E[X] = \frac{36^2 + 40^2 + 44^2}{120} = \frac{4832}{120} \approx 40.27.
$$

The plain average of the bus sizes is 40.

### Q22. An insurer pays 10,000 if an accident happens within a year, which has probability 0.02. What premium gives an expected profit of 10% of the payout? (page 155)

Expected payout is $10000 \cdot 0.02 = 200$, and the target profit is $0.1 \cdot 10000 = 1000$. So the premium is $200 + 1000 = 1200$.

### Q23. A community has 100 married couples. If 50 of the 200 people die at random, what is the expected number of couples where both survive? (pages 165, 205)

For couple $i$, both survive if the 50 deaths are chosen from the other 198 people. By linearity,

$$
E = 100 \cdot \frac{\binom{198}{50}}{\binom{200}{50}} = 100 \cdot \frac{150}{200} \cdot \frac{149}{199} \approx 56.16.
$$

### Q24. There are 20 coupon types, each equally likely. In 10 coupons, how many different types are expected? (pages 166, 206)

Let $I_j$ indicate that type $j$ appears at least once. Then

$$
E = 20 \left(1 - \left(\tfrac{19}{20}\right)^{10}\right) \approx 8.03.
$$

### Q25. A bag has 5 white and 10 black balls. Balls are drawn one at a time with replacement, and $S_{100}$ is the number of black balls in 100 draws. Find $E[S_{100}]$ to one decimal. (page 207)

$S_{100}$ is binomial with $p = 10/15 = 2/3$, so $E[S_{100}] = 100 \cdot \tfrac23 \approx 66.7$.

---

## D. Random variables and distributions (26-38)

### Q26. The joint density is $f(x, y) = c\left(x^2 + \tfrac{xy}{2}\right)$ on $0 < x < 1$, $0 < y < 2$. Find $c$. (page 136)

$$
\int_0^1 \int_0^2 \left(x^2 + \tfrac{xy}{2}\right) dy\, dx = 2\int_0^1 x^2 dx + \tfrac12 \int_0^1 x\, dx \int_0^2 y\, dy = \tfrac23 + \tfrac12 = \tfrac76,
$$

so $c = 6/7$.

### Q27. $f(x) = a + bx^2$ on $0 \le x \le 1$, and $E[X] = 3/5$. Find $a$ and $b$. (page 157)

Normalizing gives $a + b/3 = 1$. The mean gives $a/2 + b/4 = 3/5$. Substituting $b = 3(1 - a)$ yields $a = 3/5$ and $b = 6/5$. The density $3/5 + 6x^2/5$ is positive on $[0, 1]$.

### Q28. A CDF is piecewise: $0$ for $x \le t$, $(x - t)/(4 - t)$ for $t \le x \le 4$, and $1$ after 4. If the median is 3, find $t$. (page 124)

Set $(3 - t)/(4 - t) = 1/2$: $6 - 2t = 4 - t$, so $t = 2$. Since $t = 2 < 3$, the median lies in the sloping part, as assumed.

### Q29. Find the median of the exponential density $e^{-x}$, $x > 0$. (page 123)

$1 - e^{-m} = 1/2$, so $m = \ln 2 \approx 0.693$.

### Q30. Insurance claims arrive as a Poisson process with mean 5 per day. (a) What proportion of days have fewer than 3 claims? (b) What is the probability of exactly 4 claims on a day? (c) What is the probability that exactly 3 of the next 5 days have exactly 4 claims? (page 211)

(a) $e^{-5}(1 + 5 + 25/2) \approx 0.1247$.
(b) $e^{-5} \cdot 5^4/24 \approx 0.1755$.
(c) With $p \approx 0.1755$, $\binom{5}{3} p^3 (1-p)^2 \approx 0.0367$.

### Q31. Defective stereos are Poisson with mean 4 per day. Over a 2-day span, what is the probability that the number of defectives does not exceed 3? (page 213)

The two-day count is Poisson with mean 8:

$$
P(X \le 3) = e^{-8}\left(1 + 8 + \tfrac{8^2}{2} + \tfrac{8^3}{6}\right) \approx 0.0424.
$$

### Q32. Disks are defective with probability 0.01. A package of 10 is returned if more than 1 disk is defective. What proportion of packages are returned, and if three packages are bought, what is the probability that exactly one is returned? (page 204)

$$
p = 1 - 0.99^{10} - 10 \cdot 0.01 \cdot 0.99^9 \approx 0.00427,
$$

and $\binom{3}{1} p (1-p)^2 \approx 0.0127$. The notes round the returned proportion to about 0.005.

### Q33. Six components are drawn from 20 used components, 15 of which work. The system works if at least 4 of the 6 work. What is the probability that it works? (page 215)

This is hypergeometric:

$$
P = \sum_{k=4}^{6} \frac{\binom{15}{k}\binom{5}{6-k}}{\binom{20}{6}} \approx 0.8687.
$$

### Q34. $X$ is uniform on $[2, 3]$ and $Y$ is uniform on $[1, 4]$, independent. (a) Find $P(Y \le X)$. (b) Find the probability that $Y \le X^2$. (pages 222, 224)

(a) The joint density is $1/3$ on a $1 \times 3$ rectangle. Integrating $x - 1$ over $x \in [2, 3]$ and dividing by 3 gives $1.5/3 = 1/2$.

(b) For $x \in [2, 3]$, $x^2 \ge 4$, and $Y \le 4$. So $Y \le X^2$ always holds, and the probability is 1.

**Correction.** The handwritten solution for (b) concludes that the probability is 0, and shades the region under the parabola to the left of $x = 2$, which is outside the support of $X$. Inside the rectangle $[2, 3] \times [1, 4]$ the curve $y = x^2$ lies on or above the top edge, so the event covers the whole rectangle.

### Q35. $X$ is uniform on $[0, 10]$ and $Y$ is uniform on $[0, 20]$, independent. Find $P(X + Y > 20)$. (page 225)

The rectangle has area 200. The region $x + y > 20$ inside it is a triangle with legs of length 10, area 50. The probability is $50/200 = 0.25$, option (b).

### Q36. $X$ is uniform on $[-2, 10]$ and $Y = 2X - 6$. Find $P(Y \le 7 \mid X \ge 5)$ to three decimals. (page 223)

$Y \le 7$ means $X \le 6.5$. The interval $[-2, 10]$ has length 12, so

$$
\frac{P(5 \le X \le 6.5)}{P(X \ge 5)} = \frac{1.5/12}{5/12} = 0.300.
$$

### Q37. Yearly rainfall in Los Angeles is normal with mean 12.08 inches and SD 3.1 inches, and years are independent. (a) Find the probability that the next two years total more than 25 inches. (b) Find the probability that next year's rainfall exceeds this year's by more than 3 inches. (page 235)

(a) The sum is normal with mean 24.16 and SD $3.1\sqrt{2} \approx 4.384$, so $z \approx 0.192$ and the probability is about $0.424$.

(b) The difference is normal with mean 0 and SD $3.1\sqrt{2}$, so $z = 3/4.384 \approx 0.684$ and the probability is about $0.247$.

### Q38. Exponential and chi-square problems. (pages 244, 245, 257)

- $X$ and $Y$ are independent exponential with $E[X^2] = 1/2$ and $E[Y^2] = 2/9$. Since $E[X^2] = 2/\lambda_1^2$, $\lambda_1 = 2$ and $\lambda_2 = 3$. Then $P(X < 2Y) = 1 - \frac{\lambda_2}{\lambda_2 + 2\lambda_1} = 1 - 3/7 = 4/7$.
- A series system of four components with mean lifetimes 10, 4, 5 and 2 hours fails when the first component fails. The system lifetime is exponential with rate $1/10 + 1/4 + 1/5 + 1/2 = 1.05$, so the probability of surviving past 3 hours is $e^{-3.15} \approx 0.0429$.
- Three coordinate errors are independent $N(0, 2^2)$. The squared distance divided by 4 is chi-square with 3 degrees of freedom, so $P(D > 3) = P(\chi^2_3 > 9/4) \approx 0.522$.

---

## E. Covariance, correlation and conditional expectation (39-44)

### Q39. A fair coin is tossed three times. $X$ is the number of heads in the first two tosses and $Y$ the number in the last two. Find $\operatorname{Cov}(X, Y)$. (page 185)

Write $X = I_1 + I_2$ and $Y = I_2 + I_3$. Only the shared toss contributes: $\operatorname{Cov}(X, Y) = \operatorname{Var}(I_2) = 1/4$.

### Q40. $\operatorname{Var}(X + 2Y) = 40$ and $\operatorname{Var}(X - 2Y) = 20$. (a) Find $\operatorname{Cov}(X, Y)$. (b) If $\operatorname{Var}(X) = 2\operatorname{Var}(Y)$, find the correlation. (page 187)

(a) Subtracting the two expansions gives $8\operatorname{Cov}(X, Y) = 20$, so $\operatorname{Cov}(X, Y) = 2.5$.

(b) Adding gives $\operatorname{Var}(X) + 4\operatorname{Var}(Y) = 30$. With $\operatorname{Var}(X) = 2\operatorname{Var}(Y)$, $\operatorname{Var}(Y) = 5$ and $\operatorname{Var}(X) = 10$. So $\rho = 2.5/\sqrt{50} = 1/(2\sqrt{2}) \approx 0.354$.

### Q41. $X$ and $Y$ are independent standard normal, $Z = 1 + X + XY^2$ and $W = 1 + X$. Find $\operatorname{Cov}(Z, W)$. (page 189)

$$
\operatorname{Cov}(Z, W) = \operatorname{Var}(X) + \operatorname{Cov}(XY^2, X) = 1 + E[X^2]E[Y^2] - E[X]^2 E[Y^2] = 1 + 1 = 2.
$$

Also, if $X_1$ and $X_2$ have the same distribution, $\operatorname{Cov}(X_1 - X_2, X_1 + X_2) = \operatorname{Var}(X_1) - \operatorname{Var}(X_2) = 0$ even when they are dependent (page 188).

### Q42. Given $Y = y > 0$, $X$ has density $y e^{-yx}$ for $x > 0$, and $Y$ has density $y e^{-y}$ for $y > 0$. Find $E[Y \mid X = 1]$ to one decimal. (page 265)

The joint density is $y^2 e^{-y(x+1)}$. At $x = 1$, the conditional density of $Y$ is proportional to $y^2 e^{-2y}$, a gamma density with shape 3 and rate 2. Its mean is $3/2 = 1.5$.

### Q43. $X$ and $Y$ are independent binomial random variables with the same parameters $n$ and $p$. Find $E[X \mid X + Y = m]$. (page 270)

By symmetry $X$ and $Y$ are exchangeable given their sum, so $E[X \mid X + Y = m] = E[Y \mid X + Y = m]$, and the two add to $m$. Hence the answer is $m/2$. (The conditional distribution is hypergeometric, which gives the same mean.)

### Q44. Sam reads one chapter of a probability book (Poisson misprints, mean 2) or of a history book (Poisson misprints, mean 5), each with probability 1/2. What is the expected number of misprints? (page 274)

$$
E[X] = \tfrac12 \cdot 2 + \tfrac12 \cdot 5 = 3.5.
$$

---

## F. Waiting times and recursive expectation (45-52)

### Q45. A miner chooses among three doors equally often. One leads out in 2 hours, one returns him after 3 hours, and one returns him after 5 hours. What is the expected time to escape? (page 275)

$$
E = \tfrac13 \cdot 2 + \tfrac13 (3 + E) + \tfrac13 (5 + E) \implies E = 10 \text{ hours}.
$$

### Q46. A prisoner faces three doors: one returns him after 2 days, one after 3 days, and one frees him at once. (a) He picks them with probabilities 0.5, 0.3 and 0.2. (b) He always picks uniformly among doors not used before. Find the expected days to freedom in each case. (page 276)

(a) $E = 0.5(2 + E) + 0.3(3 + E) + 0.2 \cdot 0$, so $0.2E = 1.9$ and $E = 9.5$ days.

(b) He never repeats a door, so he is free by the third try. Averaging over the orders:

- first door is the exit (probability $1/3$): 0 days;
- first door is the 2-day door: then $2$ or $2 + 3 = 5$, each with probability $1/2$;
- first door is the 3-day door: then $3$ or $3 + 2 = 5$, each with probability $1/2$.

$$
E = \tfrac13 \cdot 0 + \tfrac16 (2 + 5 + 3 + 5) = 2.5 \text{ days}.
$$

The handwritten setup for this page does not finish the calculation and uses weights that do not match part (b).

### Q47. A rat picks left or right with equal probability. Going right, it wanders 3 minutes and returns. Going left, it escapes after 2 minutes with probability 1/3, or returns after 5 minutes with probability 2/3. Expected time trapped? (page 277)

$$
E = \tfrac12 (3 + E) + \tfrac12\left[\tfrac13 \cdot 2 + \tfrac23 (5 + E)\right] = 3.5 + \tfrac56 E \implies E = 21 \text{ minutes}.
$$

### Q48. Each seed grows into a flower with probability 0.2, independently. How many seeds are expected until two flowers in a row appear? (page 278)

For two successes in a row with success probability $p$, the expectation is $(1 + p)/p^2$. With $p = 0.2$ this is $1.2/0.04 = 30$.

### Q49. A fair coin is tossed until HT appears in two consecutive tosses. Expected number of tosses? (page 279)

States track the current suffix. From the start, $E_0 = 1 + \tfrac12 E_H + \tfrac12 E_T$. After a head, $E_H = 1 + \tfrac12 E_H$, so $E_H = 2$. After a tail, $E_T = 1 + \tfrac12 E_H + \tfrac12 E_T$, so $E_T = 4$. Then $E_0 = 1 + 1 + 2 = 4$.

### Q50. A fair die is thrown until two consecutive even numbers appear. Expected number of throws? (page 282)

Let $E_0$ be the expectation with no even throw pending and $E_1$ with one. Then $E_0 = 1 + \tfrac12 E_0 + \tfrac12 E_1$ and $E_1 = 1 + \tfrac12 E_0$. Solving gives $E_0 = 6$.

### Q51. A fair coin is tossed until both heads and tails have appeared. What is the average number of tosses? (page 283)

The first toss always happens, then the wait for the opposite face is geometric with mean 2. The average is $1 + 2 = 3$.

### Q52. For a biased coin, the expected number of trials to the first head is 4. What is the probability that the first head occurs on the second trial? (page 280)

The mean of a geometric waiting time is $1/p = 4$, so $p = 1/4$. The first head on trial 2 has probability $\tfrac34 \cdot \tfrac14 = \tfrac{3}{16}$.

---

## G. Corrections to the handwritten solutions

| Page | Item | Handwritten solution | Correct result |
|---|---|---|---|
| 19 | Q5, four shoes with exactly one pair | ends at 28 | 120 (enumeration of all 210 selections) |
| 99 | Q18, $P(T \mid S)$ | computes $0.12/0.48 = 0.25$, which is neither $P(T \mid S)$ nor $P(T^c \mid S)$ | $0.18/0.42 \approx 0.43$ |
| 117 | reading probabilities from a plotted CDF | (b) $0.25$, (d) $0.45$, and (f) left as $0.9 - 0.2$; these contradict each other and the axis labels are covered by handwriting | skipped: the figure cannot be read reliably |
| 222 | Q34(b), $P(Y \le X^2)$ | concludes 0 | 1, because $X^2 \ge 4 \ge Y$ throughout the support |
| 276 | Q46(b), prisoner who never repeats a door | unfinished, with weights that do not match the rule | 2.5 days |

The other handwritten solutions that were legible and finished agree with the results above, including the LCM count (63), the committee count (78), the quiz-show values, the insurance premium (1200), the miner (10 hours), the gardener (30), $P(Y \le X) = 1/2$, $P(X + Y > 20) = 1/4$, the conditional uniform probability ($3/10$), the median parameter ($t = 2$), $\operatorname{Cov}(Z, W) = 2$, and Sam's expected misprints (3.5).

---

## H. Coverage map of the notes

| PDF pages | Topic in the notes | Where it is handled |
|---|---|---|
| 1-5, 8-15 | counting integers, sum and product rules, forming numbers and words | basic counting; already covered in outline in [probability_theory.md](probability_theory.md#counting), not repeated |
| 6-7 | ordered pairs with a given LCM | Q1 |
| 16-17 | committee with men and women; three-section paper | Q2, Q3 |
| 18 | basketball team selections | Q4 |
| 19 | shoes and complete pairs | Q5 (corrected) |
| 20-25 | fruit selections, points on a circle, chessboard squares, arrangements with repeated letters | routine counting drills; skipped as low interview value |
| 26-28 | circular arrangements and necklaces | Q13 |
| 29-30 | inclusion-exclusion principle | used in Q6, Q10, Q12 |
| 31 | books to students; HONOLULU | Q10, Q6 |
| 32-37 | derangements, cards and envelopes | Q7, Q8 |
| 38-43 | dividing objects into groups, distributing distinct objects | Q9 (hotel rooms) |
| 44-46 | identical objects, stars and bars, integer solutions | Q11 |
| 48-52 | inclusion-exclusion with sets and surveys | Q12 |
| 53-66 | sample spaces, events, axioms | already covered in [probability_theory.md](probability_theory.md) |
| 67-75 | classical probability, addition rule | already covered in [probability_theory.md](probability_theory.md) |
| 76-89 | conditional probability, independence | already covered in [probability_theory.md](probability_theory.md#round-8-conditional-probability-and-bayes-worked-problems) |
| 90 | sum 5 before sum 7 | Q14 |
| 91-93 | medical test, total probability, boxes | already covered in [probability_theory.md](probability_theory.md#round-8-conditional-probability-and-bayes-worked-problems) |
| 94-95 | monster paths; ball transferred between bags | Q15, Q17 |
| 97-98 | fair and biased coins, next toss | Q16 |
| 99 | $P(T \mid S)$ | Q18 (corrected) |
| 100 | job applications by P and Q | Q19 |
| 102-121 | random variables, PMF, PDF, CDF | definitions already covered in [distributions.md](distributions.md); page 117 CDF figure skipped (unreadable) |
| 122-124 | median of a continuous distribution | Q28, Q29 |
| 126-151 | joint, marginal and conditional distributions, independence | definitions; the joint-density constant is Q26 |
| 136 | joint density constant | Q26 |
| 152-166 | expectation, quiz show, buses, insurance, letters, married couples, coupons | Q20-Q24; the secretary (letters) expectation equals 1 for $n > 1$ and is a standard indicator result |
| 157 | density $a + bx^2$ with a given mean | Q27 |
| 168-200 | variance, covariance, correlation | definitions already covered in [descriptive_statistics_extras.md](descriptive_statistics_extras.md); worked problems in Q39-Q41 |
| 185, 187-189 | covariance problems | Q39, Q40, Q41 |
| 201-203 | moment generating functions | already covered in [Round 5, Q30](interview_qa_round5.md) |
| 204 | defective disks in packages | Q32 |
| 205-206 | married couples, coupons (repeated) | Q23, Q24 |
| 207 | black balls with replacement | Q25 |
| 208-213 | Poisson distribution | Q30, Q31 |
| 214-216 | hypergeometric distribution | Q33 |
| 217-226 | uniform distribution | Q34, Q35, Q36 |
| 227-238 | normal distribution | Q37 |
| 239-246 | exponential distribution, series systems | Q38 |
| 247-261 | gamma, chi-square, t distributions | Q38 (target distance); definitions already covered in [distributions.md](distributions.md) |
| 262-273 | conditional expectation | Q42, Q43 |
| 274 | Sam's misprints | Q44 |
| 275-278 | miner, prisoner, rat, gardener | Q45-Q48 |
| 279-283 | waiting for patterns and for both faces | Q49-Q52 |
| 284-286 | closing notes on conditional expectation | no new question |
