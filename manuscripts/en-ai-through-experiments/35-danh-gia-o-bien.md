Every new model is launched with a table of scores on tests. But old tests quickly reach “saturation”: every model scores close to 100%, and the test can no longer tell them apart. A public test can also leak into training data. This chapter calculates the effect of data contamination, then looks at a new measure from METR: the length of tasks that AI can complete. [METR paper](https://arxiv.org/abs/2503.14499)

## Data contamination and saturation

If part of a test is already in the training data, the model may remember the answers instead of solving the questions. Suppose 20% of the questions are contaminated, and the model gets 100% on that part and 60% on the clean part. The overall score is 0.2 × 1 + 0.8 × 0.6 = 68%, 8 points above its real ability. Evaluation teams check for contamination by searching for passages that overlap between the test and the training data, by keeping some questions secret, or by writing new questions after the date the model stopped collecting data.

When scores are close to the ceiling, the difference between two models is often smaller than the sampling error. With 500 questions and a score of about 90%, the standard error is √(0.9 × 0.1 / 500) ≈ 1.3 points, so a difference of 1 point says nothing, as calculated in T10.

## Task length

METR measured how long experts take to do each software task, then found the task length at which a model succeeds 50% of the time. In early 2025, frontier models such as Claude 3.7 Sonnet reached about 50 minutes. Since 2019, this figure has doubled about every 7 months, and possibly faster in 2024. If the trend holds, within 5 years AI will be able to do many software tasks that take a person a month.

Exponential extrapolation is very sensitive to the doubling time. From 50 minutes, after 24 months at a 7-month pace, the length is 50 × 2^(24/7) ≈ 540 minutes, about 9 hours. At a 4-month pace, the figure is about 53 hours. At a 10-month pace, about 4.4 hours. The authors also state the limits: their tasks are software tasks with clear scoring criteria, and may not represent real work, which is messier.

![Three lines of task length by month on a log scale, starting from 50 minutes, with doubling times of 4, 7 and 10 months. A dashed line marks about one working month, 167 hours.](hinh/t35-do-dai-nhiem-vu.svg)

### Exercise T35-E1 · One working month

A working month is about 167 hours, or about 10,000 minutes. Starting from 50 minutes, how many doublings are needed? At a pace of 4, 7 and 10 months, how long does that take?

<details>
<summary>Solution T35-E1</summary>

10,000 / 50 = 200, which needs log₂ 200 ≈ 7.6 doublings. At a 4-month pace: about 31 months, or 2.5 years. At a 7-month pace: about 53 months, or 4.5 years. At a 10-month pace: about 76 months, or 6.4 years. From the same trend, the conclusions can differ by nearly 4 years.

</details>

### Exercise T35-E2 · Correcting a score for contamination

A model scores 92% on a test, and 15% of the questions are known to have been online before the model was trained. If you assume the model gets all of the contaminated part right, what is its accuracy on the clean part? Why is this a conservative estimate?

<details>
<summary>Solution T35-E2</summary>

Let x be the accuracy on the clean part: 0.15 × 1 + 0.85 × x = 0.92, so x = 0.77 / 0.85 ≈ 0.906. This is a conservative estimate, because it assumes the model gets all of the contaminated part right, which pushes all the extra score into that part. A better approach is to report the score on the clean part separately.

</details>

### Exercise T35-E3 · The 50% and 80% rates

A model completes 50% of tasks that take 2 hours, but completes 80% only of tasks that take about 25 minutes. A company wants to hand AI tasks that need 95% reliability. Which figure should it rely on, and what else does it need?

<details>
<summary>Solution T35-E3</summary>

The 50% figure describes what the model can sometimes do, not what can be entrusted to it. For a 95% requirement, the suitable task length is much shorter than 25 minutes. The company needs to measure the success rate directly on its own tasks, with a confidence interval as in T10, and design a human check for the rest, as in T21 and T23.

</details>
