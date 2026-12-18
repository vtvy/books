**Output.** Compare two proposals that serve the same need for two years, calculate the threshold rental price and check on which dates you need enough cash. Figures are assumed, in million VND, the nominal rate is 10% per year, and cash flows occur at year end except items marked day 0. This exercise compares incremental cash, separate from the accounting treatment of the lease.

## F14.01 · Making the two proposals equivalent in scope

The team needs a machine for exactly two years. The buy option pays 120 plus 5 for installation at day 0, spends 8 on maintenance at the end of each year and receives a net 40 from selling it at the end of year 2. The lease option pays 58 at the end of each year, including maintenance, and returns the machine at the end of the term. Assume equivalent quality, machine availability and demand. Ignore tax and amounts already spent in the past. Before calculating, read the terms on repairs, downtime, transport, deposit, recovery and residual value.

| Costs positive, receipts negative | Day 0 | End of year 1 | End of year 2 |
|---|---:|---:|---:|
| Buy | 125 | 8 | −32 |
| Lease | 0 | 58 | 58 |

The present cost of buying is `125 + 8/1.10 − 32/1.10² ≈ 105.83`. The present cost of leasing is `58/1.10 + 58/1.10² ≈ 100.66`. For the same scope of benefit, leasing has a present cost about 5.17 lower. If the two machines have different output, add a line for the value or the cost of the service shortfall and recheck the scope. [OpenStax, comparing projects by present value](https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects)

## F14.02 · Finding the point where the choice flips

If the year-end rent is the same amount `T`, the present cost of leasing equals `T × (1/1.10 + 1/1.10²)`. Setting it equal to 105.83 before rounding error gives about 60.98 per year. A rent below this level has the advantage in the base case. If the resale price of the purchased machine rises from 40 to 52, the present cost of buying falls by about `12/1.10² ≈ 9.92`, to 95.91. Then buying is cheaper than leasing at 58. Keep evidence from quotes for equivalent equipment, together with transfer fees, instead of using the list price for a new machine.

## F14.03 · Looking separately at cash on day 0 and on due dates

NPV makes the dates comparable. The cash schedule still needs the actual payment amounts. If the fund has 90 available and must keep 20, only 70 is available for day 0. Buying exceeds this by 55 on day 0. Leasing has no day 0 payment in the base case, but needs enough cash at the end of each year. A refundable deposit still ties up cash during the term, has a present value and affects the buffer. [F05, the daily cash schedule](05-von-luu-dong.md) · [F08, decisions by value and constraints](08-lab-quyet-dinh.md)

### Exercise F14-E1 · A fully refunded deposit

Add a deposit of 20 payable at day 0 and fully refunded at the end of year 2 for the lease. Calculate the new present cost.

<details>
<summary>Solution F14-E1</summary>

The present cost of the deposit is `20 − 20/1.10² ≈ 3.47`. Leasing has a present cost of about 104.13. It is still lower than buying at 105.83 under the assumptions, but the gap is only about 1.69. The day 0 schedule must provide 20, and you must check the conditions for the deposit refund.

</details>

### Exercise F14-E2 · Maintenance split out

The lease quote of 58 does not include 4 of maintenance per year, paid at year end. Compare present costs after the adjustment, with no deposit.

<details>
<summary>Solution F14-E2</summary>

Replace 58 with 62 per year. The present cost of leasing becomes about 107.60, about 1.78 higher than buying. Check that the maintenance service in both proposals covers the same level of breakdowns and response time before using a small gap to decide.

</details>

### Exercise F14-E3 · Unexpected financing appears

Buying has the lowest present cost under one scenario, but the fund has only 70 usable on day 0. What must you check to put buying in the feasible set?

<details>
<summary>Solution F14-E3</summary>

You need an additional source of at least 55 exactly on day 0 if the purchase terms stay the same. Check its certainty, disbursement date and repayment schedule, then calculate the effect on the fund and on the option's value in one consistent model. If prices or lease or purchase terms change while you wait, update both options on the same scope.

</details>
