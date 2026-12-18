**Output.** Write an evaluation plan for “Showing reading time helps users open more pieces” and a table that separates observed results from incremental lift.

## M06.01 · Define who is counted

Reading Map randomises eligible people before showing the catalogue. One arm keeps the old interface; the other adds a reading-time label. The unit of assignment is the person, if there is a suitable way to identify them. The primary analysis keeps people in their assigned group, including those who leave before actually seeing the label. Analysing only people who saw the label can select groups that differ because of the intervention itself.

Keep details from assignment to event logging: time, group, eligibility before the intervention, version, outcome within the window, measurement errors. Apply the same bot filtering and missing-record steps to both arms under rules set in advance. If one person can appear on two devices, record the reliability limit and check the level of cross-group contamination.

## M06.02 · Check the assignment ratio before reading results

The plan is 50/50. The result has 2,500 eligible people at the assignment step on each side, but the analysis table keeps only 2,000 in A and 1,400 in B. The sample mismatch could come from a faulty export, lost events or a filter that depends on the treatment. It is a signal to investigate step by step; it does not by itself point to the cause. Group by day and version, find when the mismatch began, then compare the assignment source with the event source. [Microsoft Research, diagnosing sample ratio mismatch](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/)

## M06.03 · Calculate the lift and see its limits

In another, clean data set, each arm has 2,500 people. A has 250 people who open at least one piece; B has 300. The absolute difference is 12% − 10% = 2 percentage points; the relative difference is 20%. The estimate is that B adds 50 openers. With a test cost of 1.5 million VND and the convention of assigning the whole cost to the period's lift, the observed ratio is 30 thousand VND per incremental opener. When the difference is small or the uncertainty range includes 0, the ratio of cost to incremental result is unstable. Report both the cost and the range of the result.

Incremental lift is estimated as the difference between the test group and a suitable control. The number of opens credited to a channel reflects an attribution rule. A person might open a piece on their own without seeing that channel's content. [Google Ads, Conversion Lift studies and holdout groups](https://support.google.com/google-ads/answer/12005564)

### Exercise M06-E1 · Observed count and incremental count

A has 200 of 2,000 people opening a piece. B has 360 of 3,000; the group sizes differ by a 40/60 assignment design. Estimate the lift in B.

<details>
<summary>Solution M06-E1</summary>

A is 10%, B is 12%. The estimated lift in B is (0.12 − 0.10) × 3,000 = 60, if assignment and logging are valid. Taking 360 − 200 would also include the difference in group size.

</details>

### Exercise M06-E2 · A gap that appears only after filtering

The assignment log shows 1,000/1,000. The table that keeps people who opened the catalogue has 900/800. A developer proposes using 900/800 and publishing the conversion difference. What do you check first?

<details>
<summary>Solution M06-E2</summary>

Check whether opening the catalogue could be affected by the interface itself, and whether events are missing by arm or by version. Compare the groups from the original log with the agreed measurement contract. If the goal is the effect on assigned people, keep the denominator of 1,000 per side when the outcome data for both arms are reliable enough. Report the limitation if the current version is missing substantial observations.

</details>

### Exercise M06-E3 · Calculate the value threshold

The estimated lift is 50 actions, each action brings 18 thousand VND of expected contribution margin, and the incremental spend is 1.5 million VND. Calculate the break-even threshold in number of actions.

<details>
<summary>Solution M06-E3</summary>

1,500,000/18,000 = 83.33, so you need at least 84 actions under a linear assumption. At 50, the contribution is 0.9 million VND, a shortfall of 0.6 million VND. Check the 18 thousand VND value and the uncertainty range before using it for a decision.

</details>
