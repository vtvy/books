**Output.** Calculate the expected loss, find the cash coverage level for a threshold and compare a maintenance fee with the risk tail. This is an assumed operating cash exercise, not the accounting term for provisions. Units are million VND. See [F10](10-gia-tri-ky-vong-va-rui-ro.md) to distinguish expectation from a payment-date constraint.

## F17.01 · Two different questions

Expected loss uses probability weights. The cash coverage level is the amount the model shows is enough to pay in a given share of scenarios. Assume four scenarios cover the period, payment timing is the same, and the everyday operating layer is funded separately.

| Extra payment | Assumed probability | Probability payment does not exceed this level |
|---:|---:|---:|
| 0 | 55% | 55% |
| 10 | 30% | 85% |
| 25 | 10% | 95% |
| 80 | 5% | 100% |

The expectation is `0×0.55 + 10×0.30 + 25×0.10 + 80×0.05 = 9.5`. The average payment does not tell you the date or the amount needed in the bad case. The percentile in this exercise is **the lowest level whose cumulative probability reaches the threshold**. At a 95% threshold, that level is 25. In the 80 case, a reserve of 25 leaves a shortfall of 55. At a 99% threshold, the level jumps to 80 because the data is discrete. [OpenStax, expected value of a discrete variable](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation)

## F17.02 · Comparing an option that reduces a large payment

A maintenance proposal costs a certain 3 and, by assumption, reduces the large case from 80 to 50; the other cases stay the same. If you include the fee in total payments, the four levels become 3, 13, 28 and 53. The expectation is 3 + 3 + 2.5 + 2.5 = 11. The 95% threshold is 28, and the 99% threshold is 53. This option costs an extra 1.5 in expectation but cuts total cash in the large case from 80 to 53. Check when the fee is paid, the conditions for support, whether you must advance cash first and the exclusion clauses.

## F17.03 · Using the log to correct assumptions

Each incident needs a date, payment type, whether it is paid or pending, responsibility and any overlap. For rare large cases, combine observed counts with well-founded scenarios. Do not choose probabilities to many decimal places without evidence. Rerun when the schedule changes, especially when two items may need cash before reimbursement. [F11 on the buffer by schedule](11-dong-tien-khi-ra-mat.md)

### Exercise F17-E1 · A reserve equal to the expectation

Set aside 9.5, based on the expectation. With what probability does the model say this amount is enough?

<details>
<summary>Solution F17-E1</summary>

9.5 is below 10, so it covers only the 0 case, which is 55% in the table. No case equals exactly 9.5. Check the objective first: if the requirement is to cover 95%, use the level of 25 under the exercise assumptions and set up a backup path for the 80 case.

</details>

### Exercise F17-E2 · The probability of the bad tail rises

Move 5 percentage points of probability from the 0 case to the 80 case. Calculate the expectation and the lowest level that reaches 95%.

<details>
<summary>Solution F17-E2</summary>

The new probabilities are 50%, 30%, 10%, 10%. The expectation rises by 5% × 80 = 4, to 13.5. The cumulative probability at 25 is now only 90%, so reaching 95% requires 80. Because the result is sensitive in the tail, record this assumption next to the plan.

</details>

### Exercise F17-E3 · A fee paid in advance

If you use the maintenance option and pay the fee of 3 early from another fund, what level must the incident reserve still cover at the 99% threshold?

<details>
<summary>Solution F17-E3</summary>

If the other fund has paid it and does not need to be repaid during the period, the incident payments need 50 at the 99% threshold under the assumptions. The overall plan still has 3 early and at most 50 later. Record both the dates and the fund holder, so that one party does not take the fee back out of the reserve already calculated.

</details>
