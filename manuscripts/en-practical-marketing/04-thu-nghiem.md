## Count with the same unit

In the simulation, 1,000 eligible people see each version. A has 80 people who open a piece, B has 100. The rates are 8% and 10%, a difference of 2 percentage points, equal to a relative increase of 25%. Record the definition of an eligible person, how one visit is identified and the measurement window. If you split groups by page view and the same person lands in both groups, the dependence makes the difference harder to read.

### Design before you look at the numbers

Write the hypothesis: “Showing reading time increases the share of people who open a piece in the same session.” Choose one primary metric, one metric that tracks side effects, the unit of assignment, and the planned duration or sample size. Randomise by person if you can. Stop by the rule you fixed in advance. The 2-point difference is the observed number. With this sample size and this variability, the approximate 95% confidence interval for the difference runs from about −0.5 to 4.5 percentage points under a model of two independent proportions; the data are still consistent with a difference near 0.

After a piece is opened, track who returns within seven days. Compare only groups that have a full seven days of follow-up. If 18 of the 80 people who opened in A return and 21 of the 100 who opened in B return, the rates among openers are 22.5% and 21%. Across all eligible people, the corresponding rates are 1.8% and 2.1%. The two denominators answer two different questions, and the openers are a group formed after the intervention.

### Final exercise

Write a six-line report: hypothesis, selection and assignment, denominator, main result, secondary metric, what to check. If it cost money to bring in 50 new sign-ups from a channel and you spent 2 million VND, the cost per sign-up is 40 thousand VND. To calculate cost per customer, count customers by the definition you fixed. To assess incremental lift, you need a basis for comparison with a suitable control group or period. Compare the cost with the [contribution margin](../en-applied-finance/02-bien-dong-gop.html) when you use experiments for paid activities.

### Exercise M04-E1 · The same difference, a larger sample

Suppose the rates are still 8% and 10%, but each group has 5,000 people. Work out the approximate 95% confidence interval for the difference under the model in this chapter. How does the conclusion change?

<details>
<summary>Solution M04-E1</summary>

Standard error: √(0.08 × 0.92 / 5,000 + 0.10 × 0.90 / 5,000) ≈ 0.0057. Multiplied by 1.96, that is about 1.1 percentage points. The interval runs from about 0.9 to 3.1 points.

With 1,000 people per group the interval contains 0. With 5,000 it does not. The observed difference is still 2 points; what has changed is the certainty. A sample five times as large narrows the interval only about 2.2 times, which is √5. Nor does the result say whether a gain of 0.9 points would be worth the work.

</details>

### Exercise M04-E2 · Counting views or people?

Each version has 1,000 people. A has 1,500 page views, 90 opens and 80 people who opened at least once. B has 2,500 page views, 125 opens and 100 people who opened. Work out the rates per view and per person. Why do they rank the versions in opposite orders?

<details>
<summary>Solution M04-E2</summary>

Per view: A 90 / 1,500 = 6%, B 125 / 2,500 = 5%. Per person: A 8%, B 10%.

People with B view more pages, 2.5 each against 1.5, so the per-view denominator swells even though more people open a piece. If you assign groups by person, the primary metric should be per person, and this must be fixed before you see the numbers.

Still ask why B has more views. People may enjoy browsing on, or they may be struggling to find a piece.

</details>

### Exercise M04-E3 · Cheap sign-ups, costly returners

Channel X costs 2 million VND and brings 50 sign-ups, of whom 10 return within seven days. Channel Y costs 1.5 million and brings 25 sign-ups, of whom 15 return. Work out the cost per sign-up and per returner. Where should the money go?

<details>
<summary>Solution M04-E3</summary>

X: 40 thousand per sign-up, 200 thousand per returner. Y: 60 thousand per sign-up, 100 thousand per returner. X is cheaper at the first step; Y costs half as much at the second.

If the goal is readers who return, Y deserves a further trial. Do not move everything yet: the numbers are small, extra spending on Y may reach less interested people, and you do not know how many would have come without the advertising. Raise Y in steps, keep the same seven-day window and measure again.

</details>
