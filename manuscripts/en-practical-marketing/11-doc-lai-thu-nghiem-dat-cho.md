**Output.** Correct the experiment counts, present the uncertainty range and write requirements for the next measurement round. See the [shared Mộc library case file](../lo-trinh.html#tinh-huong-chung). The primary metric is **people who opened the detail page within 30 minutes of assignment**. This is the experiment group, distinct from the batch of 20 paid bookings in the accounting ledger.

## M11.01 · Put the logs in the right order

The team randomly assigns 400 people per arm who have activity data under the lesson's assumptions. A uses the old description; B also shows the number of seats. Table A has 64 valid people. Raw table B records 92 rows: 8 resent rows with the same ID, 4 outside the window and the remaining 80 rows from 80 different people. The timestamps have been reconciled. Count `event_id` after the validity check and count people by the definition. Staff find a report that mistakenly called 92 rows 92 people.

| Reading | A | B | Difference |
|---|---:|---:|---:|
| Mistaking raw B rows for people | 64/400 = 16% | 92/400 = 23% | +7 points |
| By eligible people and window | 64/400 = 16% | 80/400 = 20% | +4 points |

Use IDs you are permitted to log and the measurement scope you chose. See [M10](10-dac-ta-su-kien.md) on event contracts and [W11](../en-web-and-apps/11-dat-cho-dung-cho.html) on the difference between a resend and a state change.

## M11.02 · Write what you can conclude

Under a model of two independent proportions, the standard error of the difference is `sqrt((0.16×0.84 + 0.20×0.80)/400)` ≈ 0.02713. The rough 95% interval for the +0.04 difference is about −1.32 to +9.32 percentage points. The point estimate is 16 additional openers among the 400 people in B, if assignment and measurement are reliable. This is page opens counted by person; it does not show that confirmed, paid or used seats increased.

In a real experiment, check measurement errors by arm, window completeness and the denominator definition before using the interval. This example only illustrates correcting the counts and calculating the interval. To decide on rollout, apply the useful threshold and check the guardrail metrics from the plan, such as the confirmation rate when seats remain or the cancellation rate. [NIST on the normal approximation for the difference of two proportions](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/diffprop.htm)

## M11.03 · Recheck at a layer that does not use the faulty log

Compare a sample of actions with independent sources such as the detail page response log, the assignment records and the behaviour IDs you are permitted to keep. A page that returned successfully still needs checking against the definition of “content opened”. Close the report only when everyone has a full window. If one arm still has missing data, state the limitation, assess its impact and fix the tooling before the next test. [Read M09 on sample size and stopping rules](09-co-mau-va-quy-tac-dung.md)

### Exercise M11-E1 · Keep the right window

If the four out-of-window rows all belong to four people who had not opened earlier, what could B's total number of openers for the whole day be, within the given data?

<details>
<summary>Solution M11-E1</summary>

If all four rows are still valid within the day window being defined, there are 84 openers for the day. The 30-minute metric keeps 80. Both questions need the denominator, window and assignment anchor stated in the metric name or a note.

</details>

### Exercise M11-E2 · From opens to bookings

B has 80 openers and 20 bookings in the team report. The day's accounting ledger also has 20 paid bookings. Can the two 20s be used interchangeably?

<details>
<summary>Solution M11-E2</summary>

Compare the scopes: one number is within arm B, counted by person or by booking depending on the contract. The other is a batch collected through the payment gateway and may include other arms and people outside the experiment. To reconcile them, you need a permitted join key, a shared window and consistent statuses. [K11 on gateway collection batches](../en-practical-accounting/11-dat-cho-va-nhan-truoc.html)

</details>

### Exercise M11-E3 · Write a two-sentence summary

State the result after reconciliation and one thing to do before deciding to expand.

<details>
<summary>Solution M11-E3</summary>

“After removing duplicate sends and out-of-window rows, the detail-page open rate is 20% in B and 16% in A, an estimated difference of +4 points with a rough 95% interval from −1.32 to +9.32 points. Before expanding, check the successful confirmation and cancellation rates by assigned group, then compare them with the decision threshold you set.”

</details>
