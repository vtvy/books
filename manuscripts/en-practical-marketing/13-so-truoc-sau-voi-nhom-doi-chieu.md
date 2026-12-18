**Output.** Calculate the difference between two changes, identify the assumption needed to call it an effect and propose one way to collect additional data. The example uses three periods at two library branches. Each cell is a rate over the same 100 eligible visits in the period, under the lesson's assumptions.

## M13.01 · Two changes, one subtraction

Branch A adds a schedule reminder after the “just before” period. Branch B does not. If you only see A rise from 30% to 45%, the descriptive conclusion is an increase of 15 percentage points. Check branch B in the same period to see whether there is a common change, such as exam season. One way to estimate is to subtract B's change from A's change. [World Bank DIME, difference-in-differences](https://dimewiki.worldbank.org/Difference-in-Differences)

| On-time attendance rate | Period before last | Just before | After |
|---|---:|---:|---:|
| A with the change | 25% | 30% | 45% |
| B comparison | 15% | 20% | 30% |

A rises 15 points; B rises 10 points; the difference in changes is +5 points. Using B, you assume that A, without the process change, would have risen 10 points to 40%. The conclusion “an effect of 5 points” depends on whether that assumption is reasonable. The lesson has only two units, so the calculation illustrates the difference; it is not enough to report a reliable precision interval for the effect at other branches.

## M13.02 · Check trends, mix and spillover

In the example, both branches rose 5 points between the two earlier periods. This is a supporting sign, but two points in time do not prove the trends would stay parallel afterwards. Take more prior periods and check holidays and other events. If A at the same time changed its opening hours or redirected customers between branches, the difference may include that change too. If B's customers receive the same reminder because they share accounts, the comparison group has been affected. When the denominator, logging behaviour or mix changes, analyse appropriately before calling the result an effect. [World Bank on the limits of pre-trend checks](https://blogs.worldbank.org/en/impactevaluations/revisiting-difference-differences-parallel-trends-assumption-part-i-pre-trend)

Record the group selection criteria before looking at results. Compare the metric over many periods, try a placebo window before the change and record the excluded factors. If you can randomise at a suitable level, use a controlled measurement design such as [M06](06-tac-dong-tang-them.md) instead of reasoning from just two units.

### Exercise M13-E1 · One subtraction with a lower rate

Keep the earlier numbers, but after the change B is 33%. Calculate the difference in the two changes.

<details>
<summary>Solution M13-E1</summary>

A rises 15 points, B rises 13 points. The estimated difference is +2 points. Under the comparison assumption, A's no-change level is estimated at 30 + 13 = 43%. State clearly that this result depends on the choice of group, timing and measurement conditions.

</details>

### Exercise M13-E2 · A diverging pre-trend

If B's period-before-last value is 19% instead of 15%, what does the pre-rollout signal look like?

<details>
<summary>Solution M13-E2</summary>

A rises from 25% to 30%, B from 19% to 20%. One rises 5 points, the other 1 point. This signals that the two trends were already diverging in the observed window. Take more periods, look at events and try another group. Do not simply add 4 points to the later result to “correct” it without a defined model and basis.

</details>

### Exercise M13-E3 · A cautious two-sentence conclusion

After measuring, you find that A also added a weekend session on the same day the reminders started, while B kept its schedule. Rewrite the conclusion for the manager.

<details>
<summary>Solution M13-E3</summary>

“On-time attendance at A rose 5 points more than at B after both changes began. These data cannot separate the effect of the reminder from the added session, so we need a rollout with separated timing or a test with a suitable control.” State the denominator clearly and check the change in weekend session mix before comparing.

</details>
