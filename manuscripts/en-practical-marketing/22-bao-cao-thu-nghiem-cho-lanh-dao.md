A sign-up page experiment has two versions. Version A has 120 sign-ups out of 2,000 viewers, or 6.0%. Version B has 150 out of 2,000, or 7.5%. Leadership asks one question: should we switch fully to B? This lesson writes an answer with an estimate, an uncertainty range and decision conditions, in no more than five sentences. [Binomial proportion confidence interval, English Wikipedia](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)

## Estimate and interval

The difference is 1.5 percentage points. The standard error of the difference between two proportions equals the square root of 0.06 × 0.94 / 2,000 + 0.075 × 0.925 / 2,000, about 0.79 percentage points. The approximate 95% confidence interval is 1.5 ± 1.96 × 0.79, or from −0.05 to +3.05 percentage points. This interval comes close to 0. The data are consistent with B being substantially better, but they do not yet rule out the two versions being nearly equal.

The confidence interval holds only if the experiment was randomised, each person was counted once and the test was not stopped early on seeing a good result. Record these conditions below the results.

## Writing for the decision-maker

A summary could read: “B has a sign-up rate 1.5 percentage points higher than A (7.5% versus 6.0%). The true increase could be anywhere from about 0, possibly slightly negative, to about 3 points. B costs nothing extra and does not worsen any secondary metric, so we recommend switching to B. Track the sign-up rate for 4 more weeks after the switch.” The last sentence turns uncertainty into an action. If B costs extra, the recommendation must account for the low end of the interval.

### Exercise M22-E1 · Doubling the sample

If each arm has 4,000 people and the rates stay the same, what is the confidence interval?

<details>
<summary>Solution M22-E1</summary>

The standard error shrinks by the square root of 2, to about 0.56 points. The interval becomes about +0.4 to +2.6 percentage points and no longer contains 0. The width of the interval shrinks by about 29%, not by half.

</details>

### Exercise M22-E2 · B costs extra

B uses a tool that costs an extra 300,000 VND per 1,000 viewers. Each sign-up brings 50,000 VND of contribution. Is switching to B worthwhile?

<details>
<summary>Solution M22-E2</summary>

At the 1.5-point estimate, 1,000 viewers bring 15 extra sign-ups, or 750,000 VND, more than the 300,000 cost. The break-even increase is 0.6 points. The confidence interval still contains values below 0.6, so the report must state clearly that B could lose money.

</details>

### Exercise M22-E3 · A misleading summary sentence

Fix the sentence: “B increased sign-ups by 25%, a significant result.”

<details>
<summary>Solution M22-E3</summary>

“25%” is the relative increase, from 6.0% to 7.5%. State both: an increase of 1.5 percentage points, equal to 25% relative to A. Replace “significant” with the interval: the true increase could be anywhere from about 0, possibly slightly negative, to about 3 points.

</details>
