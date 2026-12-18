**Output.** Calculate the same NPV using nominal cash flows and real cash flows, spot unit errors and test a separate price change. All figures are in million VND, and each flow arrives at year end, except the investment at day 0.

## F12.01 · Choosing which day's money to use

A nominal figure is the amount of money recorded at the time of receipt or payment. A real figure in this exercise is purchasing power expressed in day 0 prices. If inflation is a steady 4% per year, an item at 100 in day 0 prices corresponds to 104 after one year and 108.16 after two years under the assumed price index. The price of paper or hired labour alone may change at a different rate. Separate general inflation from relative price changes. [OpenStax on real and nominal rates](https://openstax.org/books/principles-finance/pages/7-4-applications-of-tvm-in-finance)

If the real rate is 6% and assumed inflation is 4%, the consistent nominal rate satisfies `(1 + r_nominal) = (1 + r_real)(1 + inflation)`. This gives 1.06 × 1.04 − 1 = 10.24%. Adding 6% + 4% is an approximation that drops the 0.24-point cross term. Choose a rate with the same period and the same way of expressing money, then keep it as the model's contract.

## F12.02 · Running two columns and comparing results

The materials fund can spend 180 now to receive net 100 per year for two years, measured in day 0 purchasing power. Apply a fixed 4% inflation to both net receipts in the example.

| Method | Day 0 | Year 1 | Year 2 | Rate |
|---|---:|---:|---:|---:|
| Real cash | −180 | 100 | 100 | 6% |
| Nominal cash | −180 | 104 | 108.16 | 10.24% |

Both methods give an NPV of about 3.34. The inflation factor in the numerator exactly offsets the rate conversion in the denominator. If you take 104 and 108.16 and use 6%, NPV wrongly rises to about 14.38. If you take 100 and 100 discounted at 10.24%, NPV wrongly falls to about −7.00. Record the price unit, base date and source of the assumption for each line.

## F12.03 · Separating a cost line with its own price increase

In year 1, an option has nominal receipts of 150, fixed by contract. The cost of materials at day 0 prices is 50 and rises by its own 8% in year 1. The nominal flow is 150 − 54 = 96. If the model's nominal rate is still 10.24%, the present value is 96/1.1024 ≈ 87.08. Converting 96 into real money by dividing by 1.04 and then discounting at 6% gives the same result. Put the fixed price terms in the correct line, and avoid inflating them again with the general index. The cash schedule still uses the nominal amount payable on the due date.

### Exercise F12-E1 · Calculating in the right unit

A service pays 121 at the end of year 2 under a nominal contract. Inflation is 10% per year. Calculate the day 0 purchasing power and the present value if the real rate is 5%.

<details>
<summary>Solution F12-E1</summary>

The day 0 purchasing power of the amount on the receipt date is 121/1.1² = 100. The present value at the real rate is 100/1.05² ≈ 90.70. Using the nominal rate 1.1 × 1.05 − 1 = 15.5% to discount 121 gives the same result.

</details>

### Exercise F12-E2 · The rate must be stated clearly

A table says "12% per year" and records cash flows in day 0 prices, but does not say which kind of rate. Write the question to ask and a quick cross-check.

<details>
<summary>Solution F12-E2</summary>

Ask whether 12% is a real or nominal rate, which criterion it was chosen from, what inflation it is compared with and what period it uses. Then create a conversion column and check one line both ways. If the inputs use a nominal rate with real cash, convert the flows or the rate to a consistent model before reading NPV.

</details>

### Exercise F12-E3 · Keeping a budget in actual cash

Rent is 50 at current prices and rises 8% at the next payment. The budget for that period has only 53 million VND nominal. Calculate the shortfall.

<details>
<summary>Solution F12-E3</summary>

The nominal payment needed is 50 × 1.08 = 54, a shortfall of 1. The daily cash flow forecast uses 54. Real value and present value are useful when comparing options, but a payment milestone needs the full nominal amount under the contract.

</details>
