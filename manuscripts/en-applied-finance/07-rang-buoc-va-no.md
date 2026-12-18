After this chapter, you can choose a set of options within a budget, read a debt repayment schedule by period and present the conditions for review. All figures are assumed, in million VND. [Debt service coverage ratio, English Wikipedia](https://en.wikipedia.org/wiki/Debt_service_coverage_ratio)

## F07.01 · The combination matters more than individual rank

There is an investment budget of 40. Three options are independent and cannot be split: A needs 25, NPV 8. B needs 20, NPV 7. C needs 20, NPV 6. Choosing mechanically by the largest single NPV takes A and then leaves no budget to add anything else. List the feasible sets: none, A, B, C, B+C. The NPV of B+C is 13, the largest in the set. This assumes cash flows add up when the options run together. If B and C compete for the same operating hours, you must recalculate the combination's cash flows and its feasibility.

Besides capital, put limits on staff, capacity, reserve cash and time in the same table. A set with good expected value but without cash on the exact date the capital is needed may have to change scale or be phased. For mutually exclusive options, calculate on the same assumptions about time, residual value and relevant costs.

## F07.02 · Building the debt schedule from actual cash

An assumed loan of 18, interest 1% per month on the opening balance, equal principal repayments of 6 per month for three months. No fees in the base exercise.

| Month | Opening balance | Principal | Interest | Total payment | Closing balance | Cash available for debt service | Coverage ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 18 | 6 | 0.18 | 6.18 | 12 | 7 | 1.13 |
| 2 | 12 | 6 | 0.12 | 6.12 | 6 | 6 | 0.98 |
| 3 | 6 | 6 | 0.06 | 6.06 | 0 | 9 | 1.49 |

Here the coverage ratio is cash available for debt service divided by principal and interest due in the same period. A contract may define the numerator, fees and measurement period differently. The three-month measure is 22 / 18.36 ≈ 1.20. Month 2 is still below 1, which shows you need to follow the cash schedule and the buffer. If you keep the surplus after month 1, the surplus of 0.82 can cover the 0.12 shortfall in month 2. That depends on the receipt schedule and on whether the cash is set aside for another item.

## F07.03 · Writing a conditional decision

The decision memo fits on one page: the objective, options compared, dated assumptions, NPV, maximum cash requirement, constraints, the bad scenario and the conditions for review. For example, choose B+C from the table above when machine hours and weekly cash meet the requirements. Postpone if a supplier changes the payment schedule so that cash falls below the buffer. Review milestones must be observable, with an owner and an update rule.

### Exercise F07-E1 · The combination loses its advantage

If B+C compete for shifts so that the combined NPV falls by 6, which set has the highest value?

<details>
<summary>Solution F07-E1</summary>

B+C falls to 13 − 6 = 7. A has an NPV of 8, higher than B at 7 and C at 6. Choose A on the value criterion, provided A meets the cash and operating constraints. The B+C combination ties with A when the reduction equals 5.

</details>

### Exercise F07-E2 · A fee deducted on receipt

Keep the given debt schedule; a fee of 0.36 is deducted at disbursement. Calculate the cash received and the total difference between payments and receipts.

<details>
<summary>Solution F07-E2</summary>

Cash received is 17.64. Total payments are 18.36. The difference is 0.72, made up of 0.36 interest and 0.36 fee. To compare the effective rate, discount the three payments 6.18, 6.12, 6.06 back to exactly 17.64 at time 0, then convert the rate to the period you need to compare. Dividing 0.72 by the cash received gives only the ratio of the cash difference over the whole schedule, with principal repaid in instalments.

</details>

### Exercise F07-E3 · A small receipt arrives early

In month 1, cash available for debt service is 7, but only 5.5 arrives before the due date. Free cash at the start of the month is 0.4. Calculate the shortfall on the payment date.

<details>
<summary>Solution F07-E3</summary>

There is 5.9 on the payment date, about 0.28 below the obligation of 6.18. The month end may be enough, but the obligation is assessed by date. The cash schedule needs to place the remaining 1.5 on its actual arrival date and test an option that adds at least 0.28 before the due date.

</details>
