**Output.** Calculate the expected value of a decision, check whether there is enough cash in each scenario and find the threshold that changes the choice. All amounts are in million VND. Probabilities are assumptions for practice, taken from three scenarios that cover the problem.

## F10.01 · Putting probability on the right question

Changing one cell to see sensitivity is different from putting probabilities on possible worlds. A scenario should link plausible changes, for example slow-paying customers and late installation in the bad case. Choose a set of scenarios that are mutually exclusive, cover the scope of the problem and have probabilities totalling 100%. The source of a probability can be historical data or a reasoned judgement. Record the date and the conditions for updating. Expected value is the probability-weighted average; it can fall between outcomes and need not be any outcome that actually occurs. [OpenStax, expected value](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation)

## F10.02 · Reading two tables, making one decision

Mây compares buying equipment A with renting per use B. All NPVs use the same day 0 and the comparison rate in the example. The lowest-cash table is calculated separately from the weekly cash schedule after committed items. The buffer to keep is 4.

| Scenario | Probability | NPV A | Lowest cash A | NPV B | Lowest cash B |
|---|---:|---:|---:|---:|---:|
| Slow collection and few orders | 25% | −6 | 1 | −2 | 4 |
| Base | 50% | 4 | 5 | 2 | 6 |
| Many orders, on-time collection | 25% | 12 | 7 | 6 | 8 |

Expected NPV of A equals −1.5 + 2 + 3 = **3.5**. For B it equals −0.5 + 1 + 1.5 = **2.0**. In the model, A has a 25% probability of falling below the buffer, with a shortfall of 3 in that scenario. B keeps the buffer in all three scenarios and touches exactly 4 in the bad case. B meets the buffer condition in every scenario considered. If there is a way to raise A's buffer, check its timing, cost, certainty and repayment schedule.

## F10.03 · Testing a threshold that changes the ranking

Let `q` be the probability of the bad case. The remainder keeps the base and good cases in a 2:1 ratio. Then the NPV difference A minus B is −4 in the bad case, +2 in the base case and +6 in the good case. The expected difference equals `−4q + (1−q)(2×2/3 + 6×1/3)`, or `10/3 − (22/3)q`. The two options have equal expected value when `q = 5/11 ≈ 45.45%`. At that point, the cash constraint may still rule out A. Each threshold must state its criterion and which variables are held constant. [Read more on the weekly cash flow model](05-von-luu-dong.md)

### Exercise F10-E1 · The margin instead of the average

Calculate the expected cash shortfall below 4 for A and B. Use `max(4 − lowest cash, 0)` for each scenario.

<details>
<summary>Solution F10-E1</summary>

A is short by 3 only in the bad case. The weighted average is 0.25 × 3 = 0.75. B is 0 in the model. To prevent the shortfall in the bad case, you still need to secure 3 at the right time. The figure 0.75 describes the average shortfall, while 3 is the need in the specific bad case.

</details>

### Exercise F10-E2 · The bad case has a 50% probability

Keep the remaining cases in a 2:1 ratio. Compare the expected NPV of A and B using the difference formula.

<details>
<summary>Solution F10-E2</summary>

The difference is 10/3 − (22/3) × 0.5 = −1/3 million. B ranks ahead on expected value under the new assumption. Then rerun the cash schedule if the scenario or terms change. Changing only the probability will not fix the lowest cash of each scenario.

</details>

### Exercise F10-E3 · The cost of keeping an option open

You can secure an additional 3 before A's shortfall point in the bad case. A certain fee paid now is 0.4; assume the fee covers all incremental payments in the model and the 3 has a repayment schedule that causes no shortfall in later weeks. Calculate the new expected NPV. State one check to make before choosing A.

<details>
<summary>Solution F10-E3</summary>

A's expected NPV falls to 3.1, still 1.1 above B. If the 0.4 fee is drawn from the same fund before the shortfall point, the lowest point in the bad case after adding 3 is only 3.6. You must find a source for the fee or increase the secured amount at the right point. Rebuild the schedule with the fee payment date, the date the 3 is received and the date the capital is repaid under the contract, then check every case. A relative improvement in expected value does not by itself satisfy the cash constraint.

</details>
