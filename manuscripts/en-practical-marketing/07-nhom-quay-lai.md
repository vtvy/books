**Output.** Build two reader cohort rows, check the denominators and write one conclusion that accounts for a shift in channel mix.

## M07.01 · Fix the entry event and the return event

In the example, a person enters the cohort on the day they first save a piece. “Day 7 return” means opening a piece on the 7th calendar day after entry, using the chosen local time. “Return within days 1–7” only requires at least one open in that range. A person who opens on day 3 and day 8 meets the days 1–7 criterion but misses exactly day 7. Record the definition before pulling numbers. Some tools also have cumulative or consecutive criteria, and device-based identification may differ from this lesson's person-based convention. [Google Analytics on cohort inclusion and return criteria](https://support.google.com/analytics/answer/9670133)

## M07.02 · Wait for cohorts to mature

| Entry cohort | Number eligible | Opened in days 1–7 | Status |
|---|---:|---:|---|
| Week 1 | 80 | 24 | Full seven days |
| Week 2 | 120 | 30 | Full seven days |
| Week 3 | 90 | 16 provisional | Seven days not yet complete |

The week 1 and week 2 cohorts have rates of 30% and 25%; pooled by person, the rate is 54/200 = 27%. The unweighted average across weeks is 27.5% and answers a question about the typical week in the two rows. Week 3 still lacks time, so keep it separate instead of treating everyone who has not returned as churned. Record the deduplication method by person or device, the boundary days and how access from multiple devices is handled.

## M07.03 · Read the total alongside the segments

Channel X has old-week retention of 40/100 and new-week retention of 9/20. Channel Y has 2/20, then 12/100. X rises 40% → 45%, Y rises 10% → 12%. The pooled rate falls from 42/120 = 35% to 21/120 = 17.5% because new-week users come mostly from Y. Calculating both periods with the same 50/50 mix gives 25% and 28.5%. The standardised rate answers the question of what happens if the mix is fixed. The actual rate describes the total activity taking place. Keep both in the report, then check cohort quality before assigning a cause.

### Exercise M07-E1 · Exact day and within the period

A person enters on Monday and opens again on Tuesday and Friday of the same week. Which do they count towards: opening exactly on day 7, or opening within days 1–7?

<details>
<summary>Solution M07-E1</summary>

They add one person to the open-within-days-1–7 metric. The data show no event on the following Monday, so they do not count towards the exact-day-7 metric. Deduplicate, because both opens belong to the same person.

</details>

### Exercise M07-E2 · Change the measurement mix

Use a mix of 25% X and 75% Y for both periods in the example. Calculate the standardised rate.

<details>
<summary>Solution M07-E2</summary>

Old week: 0.25 × 40% + 0.75 × 10% = 17.5%. New week: 0.25 × 45% + 0.75 × 12% = 20.25%. Under the assumed mix, the conclusion is an increase of 2.75 percentage points. Record why you chose the mix and keep the original denominators alongside.

</details>

### Exercise M07-E3 · Two windows that do not match

This month's row has data through day 5, and last month's row has the full 7 days. Propose a provisional comparison and a completion date.

<details>
<summary>Solution M07-E3</summary>

Recalculate both rows on the same window through day 5, using members who are old enough to be tracked. Publish it as a days 1–5 metric. When day 7 data are complete and the allowance for late-arriving events has passed, calculate the primary metric defined at the start.

</details>
