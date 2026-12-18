**Output.** Write a short report that separates measurement, inference about the effect and the recommendation. Reading Map tests showing readers a “6 min” label next to each title. [A/B testing, English Wikipedia](https://en.wikipedia.org/wiki/A/B_testing)

## M08.01 · A table from two sources

The assignment log has 1,500 in A and 1,500 in B. One outcome table, built with a “saw the card” filter, keeps 1,200 in A and 1,000 in B. In a later export that fully checked assignment and outcomes on the same window, A has 150 and B has 180 people who opened at least one piece. Of these, 30 and 32 people respectively returned within days 1–7. All 3,000 people have a full seven days of follow-up. The guardrail metric set in advance is the share of assigned people who return to open at least one piece after their first open, within days 1–7, under the lesson's convention.

### Exercise M08-E1 · Choose the denominator and record the checks

The first report proposes dividing 150/1,200 and 180/1,000. Fix the plan.

<details>
<summary>Solution M08-E1</summary>

Keep 1,500 people per group for the effect on assigned people, because the outcomes have been fully joined. The “saw the card” sample formed after the intervention and, according to the data, has different retention rates. Compare the logging flow by version and filtering step to find the reason. The primary rates are 10% and 12%, a 2-point difference, and an estimated 30 additional openers in group B.

</details>

### Exercise M08-E2 · Which retention number to report

Calculate the return rate over all assigned people and over people who opened at least one piece. Write one sentence for each rate.

<details>
<summary>Solution M08-E2</summary>

Over 1,500 per side, A is 2.0% and B is about 2.13%, a difference of about +0.13 points. Among openers, A is 30/150 = 20% and B is 32/180 ≈ 17.78%. The opener group formed after assignment; the difference there describes the group that was actually active, while the guardrail metric set in advance over all assigned people serves the experiment decision.

</details>

### Exercise M08-E3 · A version for the decision-maker

Assume the two arms are independent. Calculate a rough 95% interval for the difference in opens, with the standard error from the two proportions. When should you keep testing?

<details>
<summary>Solution M08-E3</summary>

The standard error is approximately the square root of 0.10 × 0.90/1,500 + 0.12 × 0.88/1,500, about 0.01142. The estimated interval is 0.02 ± 1.96 × 0.01142, or about −0.24 to +4.24 percentage points. The simulated data are still compatible with both a small effect and a substantial increase. Compare against the minimum useful difference, the cost and the guardrail metric. If you need more evidence, set a sample size or a confirmation round before looking at results instead of extending the test at will.

</details>
