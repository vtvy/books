**Output.** Choose a product mix with one limited machine, calculate the benefit of buying extra hours and recognise when a simple ranking does not give the best solution. The exercise uses the Mây workshop's figures in thousand VND and the contribution margin basis from [F02](02-bien-dong-gop.md).

## F13.01 · Choosing the denominator by the resource that is truly scarce

The cutting machine has 240 minutes today. A carries a contribution margin of 90 and uses 45 minutes per unit. B carries 72 and uses 24 minutes. Demand for B is at most 6 and for A at most 3. Contribution margin is the part of the net selling price left after variable costs, as assumed in this exercise. Calculate the margin per machine minute: A = 2, B = 3. B is higher per minute even though A is higher per unit. When the bottleneck is machine time, the goal of maximising total contribution must be read per minute. [OpenStax, making decisions under resource constraints](https://openstax.org/books/principles-managerial-accounting/pages/10-6-evaluate-and-determine-how-to-make-decisions-when-resources-are-constrained)

| Option | Minutes used | Contribution |
|---|---:|---:|
| 6 B and 2 A | 234 | 612 |
| 5 B and 2 A | 210 | 540 |
| 4 B and 3 A | 231 | 558 |

Because A and B cannot be split, the optimality check at this scale is to list the number of B from 0 to 6 and the maximum whole number of A still possible, capped at 3. In this table, 6 B + 2 A is best. If several machines are limited at once, or changeover time depends on sequence, you need a constraint model instead of ranking a single column.

## F13.02 · Buying an extra shift as an alternative option

If you buy 60 more minutes at a cost of 60 and demand for A remains, capacity becomes 300. You can make 6 B + 3 A, using 279 minutes. Total contribution is 702, up 90 from 612. After the 60 fee, the increase is 30. Assume the normal costs for A are already in the margin, the 60 is the incremental amount and the new shift creates no other adverse conditions. Check that the extra units can be sold and the conditions downstream of the cutting machine.

An extra minute does not by itself create two or three thousand unless there is enough to make up a complete unit. The value changes with load, remaining idle time, orders and limits at the next stage. Read [F11 on the cash schedule](11-dong-tien-khi-ra-mat.md) if you must pay for the extra shift before collecting cash.

## F13.03 · A counterexample to choosing by ratio

The machine has 6 minutes left. X uses 4 minutes and contributes 12. Y uses 3 minutes and contributes 8. Each has enough demand. X earns 3 per minute, higher than Y at about 2.67 per minute. Choosing X first reaches only 12, because 2 minutes remain. Making two Y reaches 16. Use ratios to form a hypothesis, then check the whole-number options, especially when leftover time is large or the ratio gap is small.

### Exercise F13-E1 · Changing the target by bottleneck

If B is at most 4 and A at most 3, with capacity still 240, which mix is best?

<details>
<summary>Solution F13-E1</summary>

Making all 4 B and 3 A uses 96 + 135 = 231 minutes and contributes 288 + 270 = 558. Both demands are met and both margins are positive. Contribution cannot increase within the data, because both products have reached their demand limits.

</details>

### Exercise F13-E2 · A shift with fewer minutes

With demand as in the original exercise, buy 30 minutes, so capacity becomes 270. List one best option and the extra margin before the fee.

<details>
<summary>Solution F13-E2</summary>

6 B + 2 A still reaches 612. 5 B + 3 A uses 255 minutes and reaches 630, which is 18 higher. 6 B + 3 A needs 279 minutes, so it is not possible. With demand for A at exactly 3, every option with fewer than 5 B and no more than 3 A is worse. If demand for A could exceed 3, also try 4 A with 3 B (252 minutes, 576) and 5 A with 1 B (249 minutes, 522), which are also worse. Buying more adds positive value only if the fee and side costs are below 18, as assumed.

</details>

### Exercise F13-E3 · Finding the value of 39 minutes

From a capacity of 240, how many extra minutes do you need at minimum to keep 6 B and go from 2 to 3 A? Calculate the contribution margin of the extra A unit.

<details>
<summary>Solution F13-E3</summary>

6 B and 3 A need 144 + 135 = 279, so you need at least 39 more. The increase in contribution is 90 before extra costs. If two options to hire a 39-minute or a 60-minute slot both allow exactly one more A, compare price and other benefits instead of assuming higher value just because more time is bought.

</details>
