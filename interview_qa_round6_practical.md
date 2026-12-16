# Practical Statistics Interview Questions, Round 6

> **Round 6 addition.** 104 practical statistics questions with answers, grouped by topic and difficulty (basic, intermediate, advanced). The emphasis is on applied interview and work situations: choosing a method, computing a result from given numbers, or interpreting output from business metrics, surveys, experiments, regression, model evaluation, forecasting and decisions. Each question is tagged with its style: practical, numerical, scenario, interpret, true/false or coding. Most questions include concrete numbers.
>
> Sources: *Practical Statistics for Data Scientists*, 2nd ed., and standard applied statistics topics that fit this repo. Explanations and questions are written in my own words.
>
> Earlier banks: [round 5 (123)](interview_qa_round5.md), [book round 4 (80)](interview_qa_book_round4.md), [PSDS 50](docs/pdf_notes/practical_statistics_for_data_scientists/interview_questions.md), [extended 45](interview_qa_extended.md), [Complete Statistics 38](interview_qa_complete_statistics.md), [conceptual](statistics_interview_questions.md), [Codebasics](codebasics_statistics_interview_questions.md), [coding-style](practical_interview_questions.md). The round-6 questions were checked against all of them and against the worked examples.
>
> Worked concepts and numbers behind these topics: [practical concepts and numbers, round 6](practical_concepts_and_numbers_round6.md). Numerical answers can be reproduced with [code/24_round6_answer_checks.py](code/24_round6_answer_checks.py).

## Contents

- [Business metrics and descriptive numbers](#business-metrics-and-descriptive-numbers) (14): [Basic](#business-metrics-and-descriptive-numbers-basic), [Intermediate](#business-metrics-and-descriptive-numbers-intermediate), [Advanced](#business-metrics-and-descriptive-numbers-advanced)
- [Surveys and sampling in practice](#surveys-and-sampling-in-practice) (13): [Basic](#surveys-and-sampling-in-practice-basic), [Intermediate](#surveys-and-sampling-in-practice-intermediate), [Advanced](#surveys-and-sampling-in-practice-advanced)
- [Estimation and uncertainty in practice](#estimation-and-uncertainty-in-practice) (9): [Basic](#estimation-and-uncertainty-in-practice-basic), [Intermediate](#estimation-and-uncertainty-in-practice-intermediate), [Advanced](#estimation-and-uncertainty-in-practice-advanced)
- [Experiments and A/B tests in practice](#experiments-and-ab-tests-in-practice) (16): [Basic](#experiments-and-ab-tests-in-practice-basic), [Intermediate](#experiments-and-ab-tests-in-practice-intermediate), [Advanced](#experiments-and-ab-tests-in-practice-advanced)
- [Comparing groups and practical tests](#comparing-groups-and-practical-tests) (11): [Basic](#comparing-groups-and-practical-tests-basic), [Intermediate](#comparing-groups-and-practical-tests-intermediate), [Advanced](#comparing-groups-and-practical-tests-advanced)
- [Regression and causal questions in practice](#regression-and-causal-questions-in-practice) (11): [Basic](#regression-and-causal-questions-in-practice-basic), [Intermediate](#regression-and-causal-questions-in-practice-intermediate), [Advanced](#regression-and-causal-questions-in-practice-advanced)
- [Model evaluation and classification in practice](#model-evaluation-and-classification-in-practice) (12): [Basic](#model-evaluation-and-classification-in-practice-basic), [Intermediate](#model-evaluation-and-classification-in-practice-intermediate), [Advanced](#model-evaluation-and-classification-in-practice-advanced)
- [Time series, forecasting and survival in practice](#time-series-forecasting-and-survival-in-practice) (10): [Basic](#time-series-forecasting-and-survival-in-practice-basic), [Intermediate](#time-series-forecasting-and-survival-in-practice-intermediate), [Advanced](#time-series-forecasting-and-survival-in-practice-advanced)
- [Decisions, risk and uncertainty in practice](#decisions-risk-and-uncertainty-in-practice) (8): [Basic](#decisions-risk-and-uncertainty-in-practice-basic), [Intermediate](#decisions-risk-and-uncertainty-in-practice-intermediate), [Advanced](#decisions-risk-and-uncertainty-in-practice-advanced)
- [Flashcards](#flashcards) (58)
- [Counts](#counts)

## Business metrics and descriptive numbers

### Business metrics and descriptive numbers: Basic

1. **[Numerical] Revenue grew from 100 to 150 over 3 years. What is the compound annual growth rate (CAGR)?** $\text{CAGR}=(150/100)^{1/3}-1=1.1447-1\approx0.1447$, about 14.5% per year. The simple average of the total 50% growth, $50\%/3\approx16.7\%$, overstates it because compounding is ignored.
2. **[Numerical] A price index starts at 100. It rises 5%, then 3%, then falls 2%. What is the index after the three changes?** $100\times1.05=105$; $105\times1.03=108.15$; $108.15\times0.98\approx105.99$. The changes multiply, so adding them ($5+3-2=6\%$) is only an approximation.
3. **[Numerical] Store A sold 200 units with an average rating of 4.2, and store B sold 50 units with an average rating of 4.6. What is the overall average rating?** Weight by units: $(200\times4.2+50\times4.6)/250=(840+230)/250=1070/250=4.28$. The unweighted average of 4.2 and 4.6, which is 4.4, gives the small store too much influence.
4. **[Practical] Monthly active users were 120k in January and 150k in December. A manager reports '25% growth, about 2% per month'. What would you check before agreeing?** The total growth is $(150-120)/120=25\%$, which is right. The monthly figure is roughly right too: constant compounding gives $(150/120)^{1/11}-1\approx2.05\%$ per month over the 11 intervals. What matters more is the path: check whether growth was steady or came from one spike, and whether the definition of 'active' changed during the year.
5. **[Scenario] A dashboard shows the average delivery time fell from 3.1 to 2.6 days. The operations lead says service improved by half a day. What do you ask for?** Ask for the median and upper percentiles (p90, p95), the sample sizes, and whether the mix of destinations or shipping methods changed. Averages can fall because slow outliers disappeared from the data, for example orders that were cancelled or not yet delivered. Also check that both periods cover the same kinds of orders.

### Business metrics and descriptive numbers: Intermediate

6. **[Numerical] Session lengths (minutes): 11, 12, 13, 14, 14, 15, 15, 15, 16, 90. Compare the mean, the median and the mean winsorized at the 10th and 90th percentiles (numpy linear percentiles).** Mean $=215/10=21.5$; median $=(14+15)/2=14.5$. The 10th percentile is 11.9 and the 90th is 23.4, so 11 becomes 11.9 and 90 becomes 23.4. The winsorized mean is $149.3/10=14.93$. Winsorizing keeps every observation but caps extremes, so the result sits close to the median.
7. **[Numerical] Prices rose 6% and nominal sales rose 6% over the same year. What happened to real (inflation-adjusted) sales?** Prices rose 6% while nominal sales also rose 6%, so real sales were flat: $1.06/1.06-1=0$. In general, real growth $=(1+g_{\text{nominal}})/(1+\text{inflation})-1$. For example, 6% nominal growth with 4% inflation gives $1.06/1.04-1\approx1.9\%$.
8. **[Numerical] Four products have market shares 40%, 30%, 20% and 10%. Compute the Herfindahl–Hirschman index and say what it measures.** $\text{HHI}=0.4^2+0.3^2+0.2^2+0.1^2=0.16+0.09+0.04+0.01=0.30$. It measures concentration: 1 means a monopoly and $1/k$ means $k$ equal shares. Here 0.30 indicates a fairly concentrated market.
9. **[Interpret] Year-on-year revenue growth was +10%, +20% and −10% in three years. What is the average annual growth rate?** Use the geometric mean of the growth factors: $(1.10\times1.20\times0.90)^{1/3}=1.188^{1/3}\approx1.0591$, so about 5.9% per year. The arithmetic average of the rates, $6.67\%$, is slightly higher and does not reproduce the compounded total.
10. **[Practical] A region's sales rose from 250 to 300 while company sales rose from 900 to 1,000. What share of the company's growth came from this region?** Region increase $=50$; company increase $=100$. Share $=50/100=50\%$. Contribution analysis like this shows where growth came from, but it is descriptive: it does not say why the region grew.

### Business metrics and descriptive numbers: Advanced

11. **[Numerical] A survey asks 1,000 customers 'How likely are you to recommend us?' on a 0–10 scale: 500 answer 9–10, 300 answer 7–8 and 200 answer 0–6. Compute the Net Promoter Score.** Promoters are 50%, detractors are 20%, and passives (7–8) are ignored. $\text{NPS}=50-20=+30$. NPS ranges from −100 to +100. It throws away information by binning the scale, so report the distribution as well.
12. **[Practical] Average order value rose 8%, but revenue rose only 2%. How can both be true, and how do you decompose the change?** Revenue $=$ number of orders $\times$ average order value. If revenue grew 2% while order value grew 8%, the number of orders must have fallen: $1.02/1.08-1\approx-5.6\%$. Always split revenue changes into volume and value, and check whether a change in customer mix explains the shift.
13. **[Numerical] Website conversion is 20,000 visits, 8,000 product views, 2,000 add-to-carts and 500 purchases. Compute each step conversion rate and the overall visit-to-purchase rate.** Visit to product view $=8000/20000=40\%$. Product view to cart $=2000/8000=25\%$. Cart to purchase $=500/2000=25\%$. Overall $=500/20000=2.5\%$, which equals $0.40\times0.25\times0.25$. Funnel analysis shows which step loses the most users.
14. **[Interpret] The share of mobile users rose from 40% to 60%. A manager says mobile usage 'increased by 20%'. What is the precise statement?** The share rose by 20 percentage points, from 40% to 60%. Relative to the original share, the increase is $20/40=50\%$. Mixing up percentage points and percent changes causes many reporting errors.

## Surveys and sampling in practice

### Surveys and sampling in practice: Basic

15. **[Numerical] A survey is sent to 1,500 customers. 300 bounce, 1,200 are delivered, and 450 respond. Compute the response rate using delivered invitations, and using all invitations.** Of delivered: $450/1200=37.5\%$. Of all sent: $450/1500=30\%$. State which denominator you use. A low response rate matters because respondents may differ from non-respondents.
16. **[Numerical] On a 1–5 satisfaction question, the counts are 20, 30, 50, 120 and 80 for scores 1 to 5. Compute the mean score and the top-2-box share (scores 4 and 5).** Total $=300$. Mean $=(20+60+150+480+400)/300=1110/300=3.70$. Top-2-box $=(120+80)/300=66.7\%$. Many teams report top-2-box because means of ordinal scales are sensitive to how the scale is treated.
17. **[Practical] A city has 1,000 registered businesses. You survey 100 at random. How much does the finite population correction change the standard error compared with sampling from a very large population?** The correction factor is $\sqrt{(N-n)/(N-1)}=\sqrt{900/999}\approx0.949$, so the SE is about 5% smaller. Sampling 800 of 1,000 gives $\sqrt{200/999}\approx0.447$, less than half. The correction matters only when the sample is a sizeable fraction of the population.

### Surveys and sampling in practice: Intermediate

18. **[Numerical] A stratified sample has three strata with population shares 50%, 30% and 20%, and stratum means 60, 45 and 30. Estimate the population mean.** $0.5\times60+0.3\times45+0.2\times30=30+13.5+6=49.5$. Weight each stratum by its population share, not by its sample size, unless the sample was allocated proportionally.
19. **[Numerical] Strata have sizes 5,000, 3,000 and 2,000 with SDs 10, 20 and 30. Allocate a total sample of 600 by proportional allocation and by Neyman allocation.** Proportional: $600\times(0.5,0.3,0.2)=(300,180,120)$. Neyman allocation uses $n_h\propto N_hS_h$: $N_hS_h=(50{,}000,\ 60{,}000,\ 60{,}000)$, total 170,000, so $n_h\approx(176.5,\ 211.8,\ 211.8)$. Neyman allocation samples more from strata that are larger and more variable.
20. **[Numerical] A survey samples 20 clusters with an average of 25 respondents each, 500 in total. The intra-cluster correlation is 0.05. Compute the design effect and the effective sample size.** $\text{deff}=1+(m-1)\rho=1+24\times0.05=2.2$. Effective sample size $=500/2.2\approx227$. Cluster sampling gives less information per respondent than simple random sampling, so confidence intervals computed as if the 500 were independent would be too narrow.
21. **[Scenario] A survey of 2,000 people over-represents young users: 60% of respondents are under 30, but they are 40% of customers. Under-30s rate satisfaction 4.4 and others 3.8. How do you estimate overall satisfaction?** Reweight to the population: $0.4\times4.4+0.6\times3.8=1.76+2.28=4.04$. The unweighted sample mean is $0.6\times4.4+0.4\times3.8=4.16$, which is too high because the happier young group is over-represented.
22. **[True/False] True or false: doubling the number of respondents always halves the margin of error.** False. The margin of error shrinks with $\sqrt n$, so halving it needs four times the sample. Doubling $n$ multiplies the margin by $1/\sqrt2\approx0.71$, a reduction of about 29%.

### Surveys and sampling in practice: Advanced

23. **[Practical] In a panel survey, satisfaction is measured for the same 400 customers twice. Why is the standard error of the change not the same as for two independent samples of 400?** The two measurements on the same person are correlated. If the correlation is positive, the variance of the change is smaller: $\operatorname{Var}(\bar d)=(\sigma_1^2+\sigma_2^2-2\rho\sigma_1\sigma_2)/n$. Analyse the within-person differences (a paired design) instead of treating the waves as independent.
24. **[Scenario] A product survey finds that 70% of respondents would pay for a premium tier, but only 8% buy it after launch. Give two statistical reasons for the gap.** First, stated intention is not behaviour: people overstate future purchases. Second, respondents may be self-selected enthusiasts (non-response or selection bias), and the survey question may have framed the tier attractively. Compare respondents with the customer base, and validate intent questions against later purchases.
25. **[Numerical] A poll reports 52% support with a margin of error of ±3 percentage points. A rival candidate has 48%. Can you say the first candidate is ahead?** The gap is 4 points, and each share has a margin of about ±3 points, so the intervals overlap. The margin for a difference is larger than the margin for one share: if the shares came from separate samples it would be about $\sqrt2\times3\approx4.2$ points, and for two shares of the same sample it is similar or larger. A 4-point lead with a margin of roughly ±4 points or more is too close to call. Ask for the interval for the difference.
26. **[Numerical] A poll of 1,000 voters finds 45% support. Compute the 95% margin of error for the proportion.** $SE=\sqrt{0.45\times0.55/1000}\approx0.01573$. Margin $=1.96\times0.01573\approx0.0308$, about ±3.1 percentage points. This covers sampling error only, not bias from non-response or question wording.
27. **[Practical] A survey offers results by 12 regions and 4 age groups, 48 subgroups. Several subgroups have fewer than 30 respondents. What should you report?** Report margins of error or intervals for each subgroup, and suppress or merge subgroups that are too small. With 48 comparisons, some differences will look large by chance. Consider combining categories or using a model that borrows strength across subgroups.

## Estimation and uncertainty in practice

### Estimation and uncertainty in practice: Basic

28. **[Numerical] A call centre handles 25 complaints in one week. Give an exact 95% confidence interval for the weekly complaint rate, assuming a Poisson count.** The exact (Garwood) interval is $\left(\chi^2_{0.025,\,2k}/2,\ \chi^2_{0.975,\,2k+2}/2\right)=(16.18,\ 36.90)$. The normal approximation $25\pm1.96\sqrt{25}=(15.2,\ 34.8)$ is close but slightly different.
29. **[Numerical] Two groups of 100 customers have mean spends 52 and 48, with SDs 10 and 12. Give a 95% CI for the difference in means.** Difference $=4$. $SE=\sqrt{10^2/100+12^2/100}=\sqrt{1+1.44}=\sqrt{2.44}\approx1.562$. CI $=4\pm1.96\times1.562=(0.94,\ 7.06)$. The interval excludes 0, so the difference is significant at 5%, but it could be as small as about 1.

### Estimation and uncertainty in practice: Intermediate

30. **[Numerical] Delivery times: 5.1, 4.8, 6.2, 5.5, 7.0, 4.9, 5.3, 6.8, 5.0, 12.4, 5.7, 4.6. Find the median and describe how to get a bootstrap 95% CI for it.** Sorted, the middle values are 5.3 and 5.5, so the median is 5.4. Resample the 12 values with replacement many times (for example 10,000), take the median of each resample, and use the 2.5th and 97.5th percentiles of those medians. With seed 42 this gives about (4.95, 6.5); see code 24.
31. **[Practical] A metric is revenue per session, computed as total revenue divided by total sessions. Why is it wrong to treat it as the average of per-user ratios?** Revenue per session is a ratio of totals, $\sum r_i/\sum s_i$, while the average of ratios is $\sum (r_i/s_i)/n$. Users with few sessions get the same weight in the average of ratios, so the two differ. In a seeded simulation in code 24 the ratio of totals is about 4.65 and the average of per-user ratios about 5.71. Bootstrap by resampling users, keeping each user's revenue and sessions together.
32. **[Numerical] An estimate of a mean has SE 2.0 with the usual formula. The data were collected in clusters with design effect 1.5. What SE should be used, and what happens to the 95% CI width?** Adjusted $SE=2.0\sqrt{1.5}\approx2.45$. The CI becomes about 22% wider. Ignoring clustering makes intervals too narrow and p-values too small.

### Estimation and uncertainty in practice: Advanced

33. **[Numerical] A treatment group of 10 and a control group of 10 have means differing by 3, with SDs 4 and 5. Compute Cohen's d and Hedges' g.** Pooled SD $=\sqrt{(9\times16+9\times25)/18}=\sqrt{20.5}\approx4.528$. $d=3/4.528\approx0.663$. Hedges' correction $J=1-3/(4\times18-9)=1-3/63\approx0.9524$, so $g=0.663\times0.9524\approx0.631$. The correction reduces the small-sample upward bias of $d$.
34. **[Scenario] A confidence interval for a conversion rate computed with the normal formula is (−0.01, 0.03) when 2 of 200 users converted. What is wrong and what should you use?** A negative lower bound is impossible for a proportion, and with only 2 successes the normal approximation is poor. Use an interval designed for small counts, such as the Wilson or Clopper–Pearson interval, or a Bayesian Beta posterior interval.
35. **[Numerical] Order values have SD 40. How many orders are needed so that the 95% CI for the mean has a half-width of at most 5?** $n=(1.96\times40/5)^2=(15.68)^2\approx245.9$, so 246 orders. If the SD was estimated from a small pilot, allow a margin and recheck after collecting data.
36. **[Scenario] A vendor reports 'average latency 120 ms' from 50 requests taken at 3 a.m. How should you describe the uncertainty?** The sample is small and taken at an unrepresentative time, so a confidence interval computed from it reflects only sampling noise, not the bias from timing. Ask for measurements across times of day and for tail percentiles such as p95 and p99, which matter more for user experience than the mean.

## Experiments and A/B tests in practice

### Experiments and A/B tests in practice: Basic

37. **[Numerical] An experiment has 5,000 users per arm and a baseline conversion of 10%. Approximately what absolute lift can it detect with 80% power at a two-sided 5% level?** Use $\text{MDE}\approx(z_{1-\alpha/2}+z_{1-\beta})\sqrt{2p(1-p)/n}=(1.96+0.8416)\sqrt{2\times0.1\times0.9/5000}=2.8016\times0.006\approx0.0168$. The experiment can detect an absolute lift of about 1.7 percentage points, from 10% to about 11.7%. Smaller effects need more users.
38. **[Numerical] A test has 20,000 users. Compare the standard error of the difference in conversion for a 50/50 split and a 90/10 split (18,000 control, 2,000 treatment), using rates near 10% and 12%.** SE $=\sqrt{p_C(1-p_C)/n_C+p_T(1-p_T)/n_T}$. 50/50: $\sqrt{0.09/10000+0.1056/10000}\approx0.00442$. 90/10: $\sqrt{0.09/18000+0.1056/2000}\approx0.00760$. The unequal split has a SE about 72% larger, so it needs more users for the same precision. An even split is most efficient when the arms cost the same.
39. **[Practical] An experiment randomizes stores, but the analysis treats every customer visit as independent. What goes wrong?** Visits within a store are correlated, so the effective sample size is smaller than the number of visits. Standard errors are too small, p-values too small, and false positives more common. Analyse at the store level, use cluster-robust standard errors, or inflate the variance by the design effect.

### Experiments and A/B tests in practice: Intermediate

40. **[Numerical] A support team usually gets 100 tickets a week. This week it got 130. Assuming a Poisson count, how unusual is this?** Under a Poisson model the SD is $\sqrt{100}=10$, so $z=(130-100)/10=3$. The exact upper-tail probability $P(X\ge130)$ is about 0.0023. A jump this large is unlikely if the weekly rate were unchanged, but check for one-off causes such as an outage or a product change.
41. **[Numerical] Control converts 480 of 10,000 users and treatment converts 540 of 10,000. Give a 95% CI for the absolute difference in conversion (unpooled SE).** $SE=\sqrt{0.048\times0.952/10000+0.054\times0.946/10000}\approx0.003111$. CI $=0.006\pm1.96\times0.003111\approx(-0.0001,\ 0.0121)$, that is about −0.01 to +1.21 percentage points. It includes 0, consistent with a non-significant result at 5%.
42. **[Numerical] An A/B test estimates a relative lift of 12.5% with 480 and 540 conversions in arms of 10,000. Give an approximate 95% CI for the relative lift using the log scale.** Work with the rate ratio $RR=0.054/0.048=1.125$. $SE_{\log RR}\approx\sqrt{1/480-1/10000+1/540-1/10000}\approx0.0611$. CI for the ratio $=\exp(\log 1.125\pm1.96\times0.0611)\approx(0.998,\ 1.268)$. Subtracting 1 gives a relative-lift CI of about $-0.2\%$ to $+26.8\%$. It includes 0, consistent with $p\approx0.054$.
43. **[Interpret] A test ran for 3 days and the treatment won with p = 0.03. The product had a weekly cycle, with weekends behaving differently. What is the concern?** Three days do not cover a full weekly cycle, so the result may reflect weekday behaviour only. Day-of-week effects can interact with the treatment. Run for whole weeks, and check the effect separately by day type.
44. **[Scenario] A week after launch, the new checkout shows a large lift, but by week four the lift has faded. What might explain this, and how should the test be run?** This can be a novelty effect: users try the new design because it is new, then return to old habits. It can also be a primacy effect, where existing users resist change at first. Run the test long enough to cover several weeks, look at the effect over time and separately for new and returning users, and base the decision on the stabilized effect.
45. **[Numerical] Five metrics are tested in one experiment, each at 5%. If all nulls are true and the tests are independent, what is the chance of at least one false positive? What Bonferroni threshold controls the family-wise error at 5%?** $1-0.95^5\approx0.226$, about 23%. Bonferroni tests each metric at $0.05/5=0.01$. Choose one primary metric in advance and treat the others as secondary.

### Experiments and A/B tests in practice: Advanced

46. **[Numerical] Five p-values, sorted: 0.005, 0.011, 0.02, 0.04, 0.13. Apply the Holm procedure at a family-wise level of 0.05 and say which hypotheses are rejected.** Holm compares the smallest p with $0.05/5=0.01$: $0.005\le0.01$, reject. Next $0.011$ vs $0.05/4=0.0125$: reject. Next $0.02$ vs $0.05/3\approx0.0167$: stop. So only the first two are rejected. Bonferroni would compare every p with 0.01 and reject only the first.
47. **[Numerical] Using the same p-values, apply the Benjamini–Hochberg procedure at FDR 0.05.** Thresholds are $(i/m)\times0.05$: 0.01, 0.02, 0.03, 0.04, 0.05. Compare from the largest: $0.13>0.05$; $0.04\le0.04$, so reject the four smallest. BH controls the expected share of false discoveries and rejects more than Holm here.
48. **[Practical] An experiment shows a 2% relative increase in conversion. Baseline conversion is 5%, there are 2 million visitors a year, and each conversion is worth 45 in margin. Estimate the annual value, and say what uncertainty to show.** Absolute lift $=0.02\times5\%=0.1$ percentage points. Extra conversions $=2{,}000{,}000\times0.001=2{,}000$. Value $=2{,}000\times45=90{,}000$ per year. Convert the CI of the lift the same way to show a range, and note that novelty effects and seasonality can make the long-run effect smaller.
49. **[Scenario] In a marketplace experiment, treating some sellers can affect the outcomes of untreated sellers through competition. What design problem is this, and what can help?** This is interference, a violation of the assumption that one unit's treatment does not affect another's outcome. Randomizing individual users then biases the estimate. Cluster randomization (by region, time slot or network community) or switchback designs can reduce the spillover.
50. **[Numerical] A Bayesian A/B analysis uses Beta(1,1) priors. Control has 480 conversions from 10,000, treatment 540 from 10,000. Estimate the posterior probability that treatment is better.** Posteriors are Beta(481, 9521) and Beta(541, 9461). Drawing many samples from each posterior and counting how often the treatment draw is larger gives about 0.97 (seeded simulation in code 24). This is a probability statement about the rates, unlike a p-value, but it still depends on the prior and the stopping rule.
51. **[Numerical] In a sample of 100 customers, the correlation between time on site and spend is 0.30. Give a 95% CI for the population correlation using Fisher's z transformation.** $z=\operatorname{artanh}(0.30)\approx0.3095$, with $SE=1/\sqrt{n-3}=1/\sqrt{97}\approx0.1015$. Interval on the z scale: $0.3095\pm1.96\times0.1015=(0.1105,\ 0.5085)$. Back-transform with $\tanh$: about $(0.110,\ 0.469)$. The correlation is positive but could be modest.
52. **[Practical] Users are randomized, but the metric is revenue per session, and users have different numbers of sessions. What should the analysis unit be?** Randomization is by user, so analyse by user or use methods that account for within-user correlation. Treating sessions as independent understates the SE. For a ratio metric, use the delta method or a bootstrap over users.

## Comparing groups and practical tests

### Comparing groups and practical tests: Basic

53. **[Numerical] Before and after a redesign, 100 users rated a feature as easy or hard. 20 changed from hard to easy and 8 changed from easy to hard. Which test applies, and what is its result?** McNemar's test uses only the 28 discordant pairs (20 + 8). Without continuity correction, $\chi^2=(20-8)^2/(20+8)=144/28\approx5.14$, $p\approx0.023$. The exact binomial test of 8 out of 28 gives $p\approx0.036$. Either way, reject at 5%: the redesign moved more users towards 'easy'.
54. **[Practical] Response times are strongly right-skewed with a few very large values, and you want to compare two independent groups. Which test would you consider, and why?** A rank-based test such as Mann–Whitney, or a permutation test on the median or trimmed mean. They are less affected by extreme values than a t-test on raw means. If the mean itself is the business quantity (for example total cost), a bootstrap or permutation test on the difference in means can be better.

### Comparing groups and practical tests: Intermediate

55. **[Numerical] After a training, 16 of 22 employees improved and 6 got worse (no ties). Use the sign test.** Under the null each employee is equally likely to improve or worsen, so the count is Binomial(22, 0.5). $P(X\ge16)+P(X\le6)\approx0.052$. The result is borderline and not significant at 5%. The sign test uses only directions, so it has less power than tests that use magnitudes.
56. **[Numerical] Paired differences are 3, 5, −1, 4, 2, 6, −2, 1, 7, 3. Carry out the Wilcoxon signed-rank test.** Absolute differences ranked: 1 and 1 tie at ranks 1.5; 2 and 2 tie at 3.5; then 3, 3, 3 share ranks 5, 6, 7 (rank 6 each); 4 gets 8; 5 gets 9; 6 gets 10; 7 gets 11. The negative differences (−1 and −2) have ranks 1.5 and 3.5, summing to 5. The positive rank sum is 50. The exact two-sided $p\approx0.020$, so reject 'no change' at 5%.
57. **[Numerical] Three groups of five: A = 5, 7, 6, 8, 9; B = 3, 4, 5, 6, 4; C = 8, 9, 10, 7, 11. Run the Kruskal–Wallis test.** $H\approx9.66$ on $3-1=2$ degrees of freedom, $p\approx0.008$. The groups differ in location. Follow up with pairwise comparisons and a multiple-testing correction.
58. **[Numerical] For x = 1..8 and y = 2, 1, 4, 3, 6, 5, 8, 7, compute Spearman's rho and Kendall's tau.** Spearman $\rho\approx0.905$ ($p\approx0.002$); Kendall $\tau\approx0.714$ ($p\approx0.014$). Both show a strong increasing relationship. Tau is usually smaller in magnitude than rho for the same data and counts concordant minus discordant pairs.

### Comparing groups and practical tests: Advanced

59. **[Numerical] A 2×3 table has rows (50, 30, 20) and (20, 40, 40). Compute the chi-square statistic, p-value and Cramér's V.** Row totals 100 and 100, column totals 70, 70, 60, $N=200$. Expected counts are 35, 35, 30 in each row. $\chi^2=\sum(O-E)^2/E\approx20.95$, $df=2$, $p\approx0.000028$. Cramér's $V=\sqrt{20.95/(200\times1)}\approx0.324$, a moderate association.
60. **[Numerical] A campaign group has 30 buyers out of 100; a no-campaign group has 10 buyers out of 100. Compute the odds ratio and its 95% CI.** Table [[30, 70], [10, 90]]. $OR=(30\times90)/(70\times10)=2700/700\approx3.86$. $SE_{\log}=\sqrt{1/30+1/70+1/10+1/90}\approx0.398$. CI $=\exp(\log 3.857\pm1.96\times0.398)\approx(1.77,\ 8.42)$. The odds of buying are roughly 4 times higher with the campaign. The relative risk is $0.30/0.10=3$.
61. **[Scenario] A before/after comparison of 30 stores shows a significant drop in complaints after a new process, but complaints were also falling industry-wide. What design or analysis helps?** Use a comparison group that did not adopt the process and compare the changes: a difference-in-differences analysis. If untreated stores fell by a similar amount, the process gets no credit. Check that the two groups had similar trends before the change.
62. **[Numerical] A treatment reduces the event rate from 20% to 10%. Compute the absolute risk reduction, the relative risk reduction and the number needed to treat.** Absolute reduction $=0.20-0.10=0.10$. Relative reduction $=0.10/0.20=50\%$. Number needed to treat $=1/0.10=10$: treating 10 people prevents one event on average.
63. **[Interpret] A report says 'the new drug doubles the risk', based on rates of 0.02% and 0.04%. How would you present this?** The relative increase is 100%, but the absolute increase is 0.02 percentage points, or 2 extra cases per 10,000. Report both absolute and relative changes, with counts, so the size is clear.

## Regression and causal questions in practice

### Regression and causal questions in practice: Basic

64. **[Numerical] A logistic model gives log-odds $=-1.5+0.8x$ with $x=2$. What is the predicted probability?** Log-odds $=-1.5+1.6=0.1$. $p=1/(1+e^{-0.1})\approx0.525$.
65. **[Numerical] In a log-linear regression, $\log(\text{sales})=4+0.03\,\text{ad}$. What does the coefficient 0.03 mean approximately?** A one-unit increase in ad spend is associated with about a 3% increase in sales, because $e^{0.03}\approx1.0305$. The approximation 'coefficient × 100%' is good for small coefficients.

### Regression and causal questions in practice: Intermediate

66. **[Interpret] A regression of salary on experience includes a dummy for department B with coefficient −4,000 (reference department A). How do you explain it?** Holding experience fixed, employees in department B are predicted to earn 4,000 less than those in department A. It is a difference between groups, not necessarily caused by the department; other differences between departments may be involved.
67. **[Numerical] A model is $\hat y=10+2x+3D+1.5\,xD$, where D is 0 or 1. What is the slope of x when D = 0 and when D = 1?** When $D=0$, slope $=2$. When $D=1$, slope $=2+1.5=3.5$. The interaction means the effect of x depends on the group. At $x=2$: $D=0$ gives 14, $D=1$ gives $10+4+3+3=20$.
68. **[Practical] Before comparing outcomes, you check balance: mean tenure is 5.2 years in treatment and 4.8 in control, with SDs 1.0 and 1.2. Compute the standardized mean difference.** $\text{SMD}=(5.2-4.8)/\sqrt{(1.0^2+1.2^2)/2}=0.4/\sqrt{1.22}\approx0.36$. Values above about 0.1 are often flagged as imbalance. In a randomized experiment, check balance as a sanity check on the randomization; p-values of balance tests are less useful because they depend on sample size.
69. **[Numerical] A one-way ANOVA gives between-group sum of squares 120 and total sum of squares 600. Compute eta-squared.** $\eta^2=SS_B/SS_T=120/600=0.20$. The grouping explains 20% of the variance in the outcome. Eta-squared is biased upward in small samples; omega-squared is a less biased alternative.

### Regression and causal questions in practice: Advanced

70. **[Numerical] Region North: sales went from 100 to 110 without a campaign (the control). Region South: sales went from 100 to 120 with the campaign. Estimate the campaign effect by difference-in-differences.** South change $=20$; North change $=10$. DiD $=20-10=10$. The estimate assumes the South would have changed like the North without the campaign (parallel trends).
71. **[Scenario] A regression shows that customers who contacted support spend more. Support says contacting support causes loyalty. What alternative explanations should you raise?** Reverse causality: high spenders have more reasons to contact support. Confounding: engaged customers both spend more and contact support. Selection: only some customers ever reach support. Use an experiment, or a design that addresses confounding, before claiming a causal effect.
72. **[Interpret] A regression output reports a coefficient of 0.5 with a 95% CI of (−0.1, 1.1), and the team says 'there is no effect'. What do you say?** The interval includes 0, so the data are consistent with no effect, but also with effects up to about 1.1. 'Not significant' does not mean 'zero'. Compare the plausible range with the smallest effect that would matter.
73. **[Numerical] A linear model predicts $\hat y=5+1.2x$. For $x=10$ the observed value is 20. Compute the fitted value and the residual.** Fitted $=5+12=17$. Residual $=20-17=3$. The model under-predicted this observation by 3.
74. **[Practical] A pricing model is fitted on data where price ranged from 10 to 30. A manager asks for the predicted demand at price 60. What do you warn?** This is extrapolation far outside the observed range. The linear or estimated relationship may not hold there, and the prediction interval would be very wide even if the model gave a number. Collect data at higher prices, for example with a price experiment.

## Model evaluation and classification in practice

### Model evaluation and classification in practice: Basic

75. **[Numerical] A screening model for faulty parts has TP 30, FP 10, FN 20 and TN 40. Compute specificity and the negative predictive value.** Specificity $=TN/(TN+FP)=40/50=0.80$. Negative predictive value $=TN/(TN+FN)=40/60\approx0.667$. So 80% of good parts pass, but only about two-thirds of parts that pass are actually good, because 20 faulty parts slip through.
76. **[Numerical] The top 10 customers ranked by a model have labels 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, and there are 5 positives in total. Compute precision@5 and recall@5.** Top 5 labels: 1, 0, 1, 1, 0, so 3 positives. Precision@5 $=3/5=0.60$. Recall@5 $=3/5=0.60$.

### Model evaluation and classification in practice: Intermediate

77. **[Numerical] Two raters label 100 items. Both say positive on 45, both say negative on 35, rater 1 positive and rater 2 negative on 5, and the reverse on 15. Compute Cohen's kappa.** Observed agreement $p_o=(45+35)/100=0.80$. Rater 1 positive rate $=(45+5)/100=0.50$; rater 2 positive rate $=(45+15)/100=0.60$. Chance agreement $p_e=0.5\times0.6+0.5\times0.4=0.50$. $\kappa=(0.80-0.50)/(1-0.50)=0.60$, moderate to substantial agreement. Raw agreement of 80% overstates agreement because much of it would happen by chance.
78. **[Numerical] For a confusion matrix TP 30, FP 10, FN 20, TN 40, compute the Matthews correlation coefficient.** $\text{MCC}=\dfrac{TP\cdot TN-FP\cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}=\dfrac{1200-200}{\sqrt{40\times50\times60\times50}}=\dfrac{1000}{\sqrt{6{,}000{,}000}}\approx0.408$. MCC uses all four cells and stays informative when classes are imbalanced.
79. **[Numerical] Outcomes are 1, 0, 1, 1 and predicted probabilities 0.9, 0.2, 0.6, 0.3. Compute the log loss.** Terms: $-\log 0.9\approx0.1054$, $-\log(1-0.2)\approx0.2231$, $-\log 0.6\approx0.5108$, $-\log 0.3\approx1.2040$. Mean $\approx2.0433/4\approx0.511$. A model that always predicts 0.5 has log loss $\log 2\approx0.693$, so this model is better than that baseline. The fourth case, a positive predicted at only 0.3, costs the most.
80. **[Numerical] A model is checked in four equal bins of 100 cases. Mean predicted probabilities are 0.10, 0.30, 0.50, 0.80 and observed positive rates are 0.12, 0.35, 0.62, 0.85. Compute the expected calibration error.** Absolute gaps: 0.02, 0.05, 0.12, 0.05. With equal bins, ECE is their average: $(0.02+0.05+0.12+0.05)/4=0.06$. The model underestimates risk in every bin, most in the third.
81. **[Interpret] For a rare event with 2% positives, a model has ROC AUC 0.90 but PR AUC 0.25. Is that contradictory?** No. ROC AUC can look high because the large negative class makes the false-positive rate grow slowly. The precision–recall curve focuses on the positive class, and its baseline is the positive rate, 0.02, so 0.25 is well above baseline but shows that many flagged cases are false positives. For rare positives, look at the PR curve.

### Model evaluation and classification in practice: Advanced

82. **[Numerical] Flagging a customer costs 5; missing a churner costs 50. In a scored list, one cutoff gives FP 30 and FN 10; another gives FP 10 and FN 25. Which cutoff has the lower cost from these errors?** First cutoff: $30\times5+10\times50=150+500=650$. Second: $10\times5+25\times50=50+1{,}250=1{,}300$. The first is cheaper. In general the cost-optimal threshold is $C_{FP}/(C_{FP}+C_{FN})=5/55\approx0.091$ when costs are per case and the model is calibrated.
83. **[Scenario] A churn model was trained on last year's data and evaluated on a random split of the same year. In production this quarter its precision is much worse. What do you suspect?** A random split lets the model be evaluated on data from the same period, which is optimistic if behaviour changes over time. Evaluate on a later time period (out-of-time validation). Also check for leakage, a changed customer mix, and drift in features.
84. **[Coding] Write Python to compute precision, recall and F1 from arrays of true and predicted binary labels, without sklearn.** Use:

```python
import numpy as np
def prf(y, yhat):
    y, yhat = np.asarray(y), np.asarray(yhat)
    tp = np.sum((y == 1) & (yhat == 1)); fp = np.sum((y == 0) & (yhat == 1)); fn = np.sum((y == 1) & (yhat == 0))
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f1
```

Guard against division by zero when no positives are predicted or present.
85. **[Numerical] A model ranks 1,000 customers. The top 100 contain 40 of the 200 positives. Compute the response rate in the top decile, the overall response rate and the lift.** Top-decile rate $=40/100=40\%$. Overall rate $=200/1000=20\%$. Lift $=0.40/0.20=2.0$. The top decile contains twice as many positives as a random 10% would.
86. **[Scenario] A model has RMSE 15 on the training data and RMSE 32 on new data. What does this suggest, and what do you check?** The gap suggests overfitting or a difference between the training data and new data. Check validation with cross-validation or an out-of-time split, look for leakage, and compare feature distributions between training and new data.

## Time series, forecasting and survival in practice

### Time series, forecasting and survival in practice: Basic

87. **[Numerical] Weekly sales are 100, 110, 105, 120, 130, 125, 140. Compute the 3-week moving averages.** $(100+110+105)/3=105$; $(110+105+120)/3\approx111.67$; $(105+120+130)/3\approx118.33$; $(120+130+125)/3=125$; $(130+125+140)/3\approx131.67$. Moving averages smooth noise and lag behind trends.
88. **[Numerical] For the series 10, 12, 11, 15, 14, apply simple exponential smoothing with $\alpha=0.5$, starting with $s_1=y_1$.** $s_1=10$; $s_2=0.5\times12+0.5\times10=11$; $s_3=0.5\times11+0.5\times11=11$; $s_4=0.5\times15+0.5\times11=13$; $s_5=0.5\times14+0.5\times13=13.5$. A larger $\alpha$ reacts faster to recent values.
89. **[Practical] To evaluate a forecasting model, a colleague uses random k-fold cross-validation. What is wrong?** Random folds mix future and past, so the model can be validated on points that precede its training points, which leaks information. Use rolling or expanding-window validation that always trains on the past and tests on the future.

### Time series, forecasting and survival in practice: Intermediate

90. **[Numerical] Actual values are 100, 150, 200, 50 and forecasts are 110, 140, 210, 60. Compute MAE, RMSE and MAPE.** Absolute errors: 10, 10, 10, 10, so MAE $=10$ and RMSE $=10$. Percentage errors: $10/100=10\%$, $10/150\approx6.67\%$, $10/200=5\%$, $10/50=20\%$. MAPE $\approx10.42\%$. MAPE is dominated by the small actual value and is undefined when an actual is zero.
91. **[Numerical] Ten customers are tracked. At month 1, 1 of 10 leaves; at month 2, 2 of the remaining 9 leave; at month 3, 1 of the remaining 7 leaves. Estimate retention at 3 months with Kaplan–Meier.** $\hat S(t)=\prod (1-d_i/n_i)=0.9\times(7/9)\times(6/7)=0.9\times0.7778\times0.8571=0.60$. So about 60% are retained at 3 months. Kaplan–Meier also handles customers who are still active when observation ends (censoring).
92. **[Scenario] A subscription business reports churn of 4% last month using churned customers divided by customers at the end of the month. New sign-ups were high. What is the issue?** The denominator includes new customers who had little chance to churn, so churn looks lower. Define the base as customers at the start of the period, or use cohort retention by sign-up month. Report the definition with the number.

### Time series, forecasting and survival in practice: Advanced

93. **[Numerical] A customer pays 20 margin per month and 80% of customers stay each month. Estimate the expected lifetime margin with a constant retention rate.** Expected paying months $=1/(1-0.8)=5$, so lifetime margin $\approx20\times5=100$, using the geometric series $1+0.8+0.8^2+\dots$. If retention varies by tenure, use the cohort survival curve instead of one constant rate.
94. **[Practical] Daily website traffic has strong weekly seasonality. How would you compare this Monday with the recent past rather than with Sunday?** Compare with the same weekday, for example the value 7 days earlier, or use seasonal decomposition and compare seasonally adjusted values. A year-on-year comparison also handles annual seasonality.
95. **[Numerical] A naive forecast predicts each day's sales as the previous day's sales. Sales are 100, 110, 105, 120. Compute the MAE of the naive forecast.** Errors: $110-100=10$, $105-110=-5$, $120-105=15$. MAE $=(10+5+15)/3=10$. Compare other models against this baseline.
96. **[Practical] Retention is reported as '70% of users who signed up in January were active in March'. What extra information do you need to compare cohorts fairly?** Define 'active' precisely, and compare cohorts at the same age (for example month 2 after sign-up), not at the same calendar month. Check cohort sizes and whether tracking changed.

## Decisions, risk and uncertainty in practice

### Decisions, risk and uncertainty in practice: Basic

97. **[Numerical] A promotion costs 20,000. With probability 0.3 it brings 100,000 in extra margin; otherwise it brings 10,000. Compute the expected net value.** Expected extra margin $=0.3\times100{,}000+0.7\times10{,}000=30{,}000+7{,}000=37{,}000$. Net $=37{,}000-20{,}000=17{,}000$. The expected value is positive, but there is a 70% chance of a net loss of $10{,}000-20{,}000=-10{,}000$.
98. **[Numerical] A decision has a false-positive cost of 200 and a false-negative cost of 1,000. If the probability of the condition is 0.1, which action has lower expected cost if you must decide without testing: always act, or never act?** Always act: wrong when the condition is absent, cost $0.9\times200=180$. Never act: wrong when present, cost $0.1\times1000=100$. Never acting has lower expected cost. Testing changes this if it is accurate enough to be worth its cost.

### Decisions, risk and uncertainty in practice: Intermediate

99. **[Numerical] A fraud check costs 2 per transaction. A missed fraud costs 500, and fraud occurs in 1% of transactions. The check catches 90% of fraud and never wrongly flags. Is it worth applying to every transaction?** Expected saving per transaction $=0.01\times0.9\times500=4.5$. Cost $=2$. Net benefit $\approx2.5$ per transaction, so yes, if these costs are right. If the check also blocks legitimate transactions, subtract that cost.
100. **[Practical] An experiment estimates a lift with 95% CI (−0.5%, +3.0%). Rolling out costs the equivalent of a 1% lift. How would you frame the decision?** The interval includes values below and above the break-even 1%, so the data do not settle it. Estimate the expected value of rollout over the uncertainty, consider the cost of being wrong in each direction, and decide whether more data are worth their cost.

### Decisions, risk and uncertainty in practice: Advanced

101. **[Scenario] A risk team says 'our model is 95% accurate, so losses will be small'. What statistical questions do you ask?** What is the base rate, and what are false-positive and false-negative rates? What does each error cost? Is the model calibrated, and has it been tested on recent data? Accuracy alone says nothing about expected loss without costs and prevalence.
102. **[Numerical] Two projects: A gives 50 with certainty; B gives 120 with probability 0.5 and −20 otherwise. Which has the higher expected value, and what else matters?** $E[B]=0.5\times120+0.5\times(-20)=50$. Equal expected values. The choice depends on risk tolerance and on whether a loss of 20 is affordable; also check whether the probabilities are reliable.
103. **[Numerical] Sending a coupon costs 3. A customer who buys because of it gives 25 margin, and the coupon causes 10% of recipients to make such a purchase. What is the expected net value per recipient?** Expected gain $=0.10\times25=2.5$. Net $=2.5-3=-0.5$ per recipient. On these numbers the coupon loses money, unless it has longer-term benefits. Note that the 10% should be the incremental effect, not the purchase rate among recipients.
104. **[Scenario] A team picks the best of 20 model variants on the same validation set and reports that variant's validation score as its expected performance. What is the problem?** Selecting the maximum makes the reported score optimistic, because the winner is partly lucky. Estimate performance on a separate test set, or use nested cross-validation.

## Flashcards

58 new cards with one-line answers, focused on practical formulas and rules of thumb.

| # | Front | Back |
|---|---|---|
| 1 | CAGR over n years? | $(\text{end}/\text{start})^{1/n}-1$ |
| 2 | Index changes combine by? | Multiplication, not addition |
| 3 | Weighted average? | $\sum w_ix_i/\sum w_i$ |
| 4 | Percentage points vs percent? | Difference of percentages vs relative change |
| 5 | Winsorizing? | Cap extremes at a percentile instead of removing them |
| 6 | NPS? | % promoters (9–10) − % detractors (0–6) |
| 7 | Top-2-box? | Share answering the top two scale points |
| 8 | Real growth? | $(1+\text{nominal})/(1+\text{inflation})-1$ |
| 9 | HHI? | Sum of squared market shares |
| 10 | Finite population correction? | $\sqrt{(N-n)/(N-1)}$ |
| 11 | Design effect for clusters? | $1+(m-1)\rho$ |
| 12 | Effective sample size? | $n/\text{deff}$ |
| 13 | Neyman allocation? | $n_h\propto N_hS_h$ |
| 14 | Post-stratification weights? | Population share / sample share |
| 15 | Halve a margin of error? | Four times the sample |
| 16 | Exact Poisson CI? | $(\chi^2_{0.025,2k}/2,\ \chi^2_{0.975,2k+2}/2)$ |
| 17 | Hedges' g? | Cohen's d times $1-3/(4(n_1+n_2)-9)$ |
| 18 | Small-count proportion CI? | Wilson or Clopper–Pearson, not normal |
| 19 | Ratio metric SE? | Delta method or bootstrap over randomization units |
| 20 | Half-width target E for a mean? | $n=(z\,s/E)^2$ |
| 21 | Sample size per arm, two means? | $2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2/\delta^2$ |
| 22 | Sample size per arm, two proportions? | $(z_{1-\alpha/2}+z_{1-\beta})^2[p_1q_1+p_2q_2]/\delta^2$ |
| 23 | Relative lift? | $(p_T-p_C)/p_C$ |
| 24 | Peeking daily does what? | Inflates false positives; use sequential methods or fixed horizon |
| 25 | Five tests at 5%: chance of a false positive? | $1-0.95^5\approx23\%$ |
| 26 | Holm vs Bonferroni? | Holm is stepwise and at least as powerful |
| 27 | BH controls? | Expected share of false discoveries (FDR) |
| 28 | Interference in experiments? | One unit's treatment affects another's outcome |
| 29 | Cluster randomization unit? | Analyse at the randomization unit or use cluster-robust SEs |
| 30 | McNemar uses? | Only the discordant pairs |
| 31 | Sign test? | Binomial test on the signs of paired differences |
| 32 | Wilcoxon signed-rank? | Paired test using ranks of absolute differences |
| 33 | Kruskal–Wallis? | Rank-based test for 3+ independent groups |
| 34 | Number needed to treat? | $1/$ absolute risk reduction |
| 35 | Cramér's V? | $\sqrt{\chi^2/(n\cdot\min(r-1,c-1))}$ |
| 36 | Standardized mean difference? | Mean difference / pooled SD; above ~0.1 flags imbalance |
| 37 | Eta-squared? | $SS_B/SS_T$ |
| 38 | Difference-in-differences? | Change in treated − change in control |
| 39 | Dummy coefficient? | Difference from the reference group |
| 40 | Slope with an interaction $xD$? | Slope of x is $b_x$ when D=0 and $b_x+b_{xD}$ when D=1 |
| 41 | Log-linear coefficient 0.03? | About 3% change in the outcome per unit |
| 42 | Cohen's kappa? | $(p_o-p_e)/(1-p_e)$ |
| 43 | MCC uses? | All four confusion-matrix cells |
| 44 | Log loss of always 0.5? | $\log 2\approx0.693$ |
| 45 | ECE? | Weighted average gap between confidence and accuracy across bins |
| 46 | PR curve baseline? | Positive class prevalence |
| 47 | Recall@k? | Positives in the top k / all positives |
| 48 | Lift in top decile? | Top-decile response rate / overall rate |
| 49 | Cost-optimal threshold? | $C_{FP}/(C_{FP}+C_{FN})$ if calibrated |
| 50 | Out-of-time validation? | Train on the past, test on a later period |
| 51 | MAPE weakness? | Blows up or undefined when actuals are near zero |
| 52 | Exponential smoothing? | $s_t=\alpha y_t+(1-\alpha)s_{t-1}$ |
| 53 | Kaplan–Meier? | $\prod(1-d_i/n_i)$ over event times |
| 54 | Censoring? | Outcome not yet observed when follow-up ends |
| 55 | Expected lifetime with retention r? | $1/(1-r)$ periods |
| 56 | Naive forecast? | Predict the last observed value |
| 57 | Incremental coupon value per recipient? | Incremental purchase probability × margin − coupon cost |
| 58 | Winner's validation score bias? | Selecting the best variant makes its score optimistic |

## Counts

| Grouping | Count |
|---|---|
| Difficulty: Basic | 24 |
| Difficulty: Intermediate | 37 |
| Difficulty: Advanced | 43 |
| Style: Numerical | 64 |
| Style: Practical | 17 |
| Style: Scenario | 14 |
| Style: Interpret | 7 |
| Style: True/False | 1 |
| Style: Coding | 1 |
| Topic: Business metrics and descriptive numbers | 14 |
| Topic: Surveys and sampling in practice | 13 |
| Topic: Estimation and uncertainty in practice | 9 |
| Topic: Experiments and A/B tests in practice | 16 |
| Topic: Comparing groups and practical tests | 11 |
| Topic: Regression and causal questions in practice | 11 |
| Topic: Model evaluation and classification in practice | 12 |
| Topic: Time series, forecasting and survival in practice | 10 |
| Topic: Decisions, risk and uncertainty in practice | 8 |
| **Total questions** | **104** |
| Flashcards | 58 |

---

[ROADMAP](ROADMAP.md) · [Index](statistics_materials_index.md) · [Round 5 questions](interview_qa_round5.md) · [Concepts and numbers](practical_concepts_and_numbers_round6.md)
