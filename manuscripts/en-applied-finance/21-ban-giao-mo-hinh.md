A three-month revenue model is handed over to a new person. The model has a check line "total by month equals total by product", and that line shows a match. Even so, one number has been hard-coded over a formula. This exercise sets up independent checks so the recipient can use the model with confidence. Units are thousand VND. [Financial modeling, English Wikipedia](https://en.wikipedia.org/wiki/Financial_modeling)

## A check that shares the same source does not catch the error

Product P1 sells 100, 120 and 140 units at a price of 50. Product P2 sells 80, 80 and 90 units at a price of 70. P1 revenue is 5,000, 6,000 and 7,000. P2 revenue is 5,600, 5,600 and 6,300. The three-month total is 35,500.

Later, the P2 quantity for month 3 is changed to 100. The corresponding revenue cell should become 7,000. The previous modeller typed 6,300 into that cell by hand, so it does not change. The check line that adds by row and by column still matches, because both methods add the same revenue cells. A check that takes a different route does catch it: total P2 quantity is 260, times a price of 70 gives 18,200. P2 revenue in the model is only 17,500. The difference of 700 points to the hard-coded cell.

## The handover pack

The handover pack has three parts. The first part is the assumptions page: each assumption has a source, an update date and an owner. The second part is a list of intentionally hard-coded cells; outside that list, every calculated cell must be a formula. The third part is the independent checks and a set of sample results. The recipient changes an assumption whose result is known in advance, for example raising the P1 price by 10%, then compares with the expected figure.

### Exercise F21-E1 · Sample result

After fixing the hard-coded cell, raise the P1 price to 55. What must total three-month revenue be?

<details>
<summary>Solution F21-E1</summary>

P1 has 360 units × 55 = 19,800. P2 has 260 units × 70 = 18,200. The total is 38,000. If the model gives a different figure, find the cell that does not read the price from the assumptions page.

</details>

### Exercise F21-E2 · Direction check

Another check requires that revenue does not fall when price rises and quantity stays the same. Why is this check useful even though it does not give a specific figure?

<details>
<summary>Solution F21-E2</summary>

It catches sign errors or wrong references without any prior calculation. For example, a formula that subtracts the price by mistake will make revenue fall when price rises. The direction check supplements the sample results; it does not replace them.

</details>

### Exercise F21-E3 · An assumption without a source

The assumptions page says "P2 grows 12% per month from month 4", with no source. What should the recipient do before using the model for next quarter's plan?

<details>
<summary>Solution F21-E3</summary>

Flag the assumption as unsourced, ask the previous modeller for the basis and run a sensitivity: at 0%, 6% and 12%, how much does next quarter's revenue change? If the decision does not change within that range, the assumption matters little. If the decision changes, you need a source before presenting.

</details>
