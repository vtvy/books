**Output.** Explain when the rate and the value give different rankings, find the rate at which the ranking changes, and compare two options with different lives. All amounts are in million VND, and each period's cash flow arrives at the end of the period.

## F09.01 · Two questions, two units

Net present value (NPV) gives the amount of value added at day 0 after discounting at a chosen rate. The internal rate of return (IRR) is the solution of the equation NPV equals 0. For conventional cash flows with an initial outlay followed only by receipts, NPV falls as the discount rate rises, and a positive IRR, if one exists, usually gives an easy-to-read threshold. Choose a comparison rate on a sound basis and check the cash schedule, capacity and budget before deciding. [OpenStax, the IRR method](https://openstax.org/books/principles-finance-2e/pages/16-3-internal-rate-of-return-irr-method)

| Option | Outlay at day 0 | Receipt at end of year 1 | IRR | NPV at 10% |
|---|---:|---:|---:|---:|
| A | 10 | 14 | 40% | 2.73 |
| B | 30 | 38 | 26.67% | 4.55 |

Assume the two options are mutually exclusive, carry the same risk and B meets the constraints. At 10%, B creates about 1.82 more present value. The incremental flow of B over A is −20 at day 0 and +24 at year end. The rate at which the two NPVs are equal is 24/20 − 1 = 20%. Above 20%, A ranks ahead of B by NPV. If no option is positive at the chosen rate, consider the status quo.

## F09.02 · When there are two solutions

A cash flow series can change sign several times. For example, pay 100 now, receive 230 at the end of year 1, then pay 132 at the end of year 2 to restore the site. The equation NPV equals 0 is `−100 + 230/(1+r) − 132/(1+r)^2 = 0`. Set `x = 1+r`, multiply by `x²` and solve `100x² − 230x + 132 = 0`. The two solutions for `x` are 1.10 and 1.20, corresponding to IRRs of 10% and 20%.

Calculate NPV directly at the relevant rates instead of accepting one solution by default in a spreadsheet. For example, at 15%, NPV is about 0.19. At 0%, NPV equals −2. To check, add up all signed cash flows when the rate is 0. For cash flows recorded on actual dates, choose daily discounting or the period convention set by the contract, and state the convention clearly. Results using even periods can differ from results by date.

## F09.03 · Putting different lives on the same annual basis

Assume a 2-year machine has an NPV of 4 and a 3-year machine has an NPV of 5. Both meet the same need, a similar machine can be bought at the end of each life, and the economic conditions repeat as assumed. At 10%, the equivalent annual value equals NPV divided by the sum of the discount factors for the year-end amounts. The results are about 2.30 per year and 2.01 per year.

If the need lasts only three years, or the 2-year machine cannot be bought again on the old terms, build the cash flows over the real decision horizon. Put the missing time, replacement cost, short-term rental terms and residual value in the correct periods. Comparing annual values is useful when the repetition assumption has a sound basis. [OpenStax, choosing between projects of different length and scale](https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects)

### Exercise F09-E1 · The budget changes the feasible ranking

At 10%, the budget allows at most 22 to be spent at day 0, and there is no financing commitment yet. Choose among A, B and the status quo.

<details>
<summary>Solution F09-E1</summary>

B is outside the budget. A has an NPV of about 2.73 and is the highest-value choice in the feasible set, given the data. Report separately why B has a higher NPV but is excluded by the initial outlay constraint. If financing appears, recheck its cost and the date the cash actually arrives before adding B to the feasible set.

</details>

### Exercise F09-E2 · Reading both sides of the sign change

Calculate the NPV of the series −100, +230, −132 at 5% and 25%. Why is knowing only "IRR above 5%" not enough?

<details>
<summary>Solution F09-E2</summary>

At 5% NPV is about −0.68, at 25% about −0.48. At both rates NPV is negative, even though the example has IRR solutions above 5%. Cash flows that change sign twice give the NPV curve two crossing points. Use NPV at a rate with a sound basis and a range of rates to see the sensitivity.

</details>

### Exercise F09-E3 · Resetting the repetition condition

If the service must last exactly three years, machine A runs only two years and the rental cost for the final year is unknown, which lines must you add?

<details>
<summary>Solution F09-E3</summary>

Lay out A's two-year cash flows, the recovery value at the end of year 2 if any, rental and operating costs in year 3, and any change in timing and service quality. Compare with B over the same three-year horizon. Record the pending rental price range and find the price at which the two NPVs are equal, so you know how precise a quote you need to collect.

</details>
