**Output.** Write an experiment plan with a sample size, a duration and separate stopping conditions for measurement, safety and decision. The case continues from [M08](08-lab-bao-cao-thu-nghiem.md) with the metric of people who open at least one piece.

## M09.01 · Separate the decision threshold from noise

About 10% of new Reading Map users open a piece. The team wants a test sensitive enough if the new rate is 12%. The difference the test is designed to detect is **2 percentage points**, or 20% relative to the old level. Set the useful threshold before looking at results. A change that costs a lot of development work may need a larger increase or evidence about reading quality. A cheap, easily reversed change can use a different level.

With two independent groups, equal allocation, a two-sided test at the 5% level and 80% power, the sample size is about 3,841 people per arm for 10% → 12%. Use 3,850 per arm as a rounded target in the example. You can check it with `power.prop.test(p1=.10, p2=.12, sig.level=.05, power=.80)`. Power is the probability, under the model, of detecting a difference when the true difference equals the specified level. It is a planning calculation, not the probability that a future result is correct. [R documentation for the sample size function](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.prop.test.html)

## M09.02 · Turn the sample size into an observation schedule

On average, 450 eligible people arrive per day across both arms. The total of 7,700 needs about 18 days to finish assignment, assuming this rate is stable. If the guardrail metric needs seven days after entry, after the last assignment you must still wait for that full window plus time for late-arriving events. Fix a schedule that covers different days of the week and record events such as holidays or viral posts. Use the defined count of eligible people, not page views or duplicate accounts.

If you assign by school, people at the same school may be similar. In that case, 7,700 people across a few schools do not provide the same information as 7,700 independent assignments. Design for clusters and revisit the power. If arm B loads slowly so that fewer events are logged, increasing the sample size only measures that bias more precisely. Check the [assignment and logging flow](06-tac-dong-tang-them.md) before drawing inferences.

## M09.03 · Fix when you may look and when you may stop

The plan could state: primary analysis when the sample and the window are complete; immediate monitoring of display errors or a wrong assignment ratio; a safety stop if the rate of pages that fail to open exceeds a set level. Record stopping for operational errors separately from concluding on effectiveness. Repeatedly checking a fixed two-sided test and stopping as soon as the result crosses the threshold changes the false positive rate. If you need to decide over several looks, choose a sequential method or an adjusted look schedule and record it in advance. [Microsoft Research, checks during the experiment](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/)

For example, the result is +1.6 points with a 95% interval from −0.2 to +3.4. The data are still consistent with a level below 0 and a level above the 2-point threshold. For a test meant to confirm a useful level, treat this as an uncertain result. If you use the condition “lower bound above 2 points”, design the power for the 2-point threshold and a larger expected effect. A sample size for detecting a difference from 0 is not automatically enough to show a difference above 2.

### Exercise M09-E1 · Lower traffic

Only 300 eligible people arrive per day, and you still need 3,850 per arm. How long until the seven-day number is available for the last person?

<details>
<summary>Solution M09-E1</summary>

7,700/300 ≈ 25.67, so you need about 26 days of assignment. Then wait at least seven days for the last cohort's window to mature, about 33 days in total, plus data processing time if any. This estimate assumes a steady rate. Update it from the actual assignment counts while keeping the conclusion rule you set.

</details>

### Exercise M09-E2 · Looking at results on day four

B is up 3 points on day four, but a data error caused events in A to go unlogged. Choose what to do.

<details>
<summary>Solution M09-E2</summary>

Keep the log, flag the faulty data, stop or fix according to the operational rules, then determine whether you can recover enough information from an independent source or need to rerun. A 3-point increase from the logged table is not a sufficient basis. If logging is recovered, analyse by the original plan or clearly record the change of plan and the reason.

</details>

### Exercise M09-E3 · Positive but not useful enough

The completed experiment gives a difference of +0.8 points, with a 95% interval from +0.3 to +1.3. The set threshold is 2 points. Write a one-sentence conclusion.

<details>
<summary>Solution M09-E3</summary>

The estimate shows the open rate increased and the whole interval lies below 2 points, so the result does not reach the useful threshold set for this change. Record both the metric definition and the related costs. If product conditions change, reassess in a separate plan.

</details>
