A team wants cash to replace equipment at the end of the third quarter. Each quarter the team sets aside 10 million VND. Two schedules both contribute 30 million, but the amount available when the equipment is bought depends on each contribution date. Use a compound interest model of 2% per quarter, held constant throughout, with interest added to principal, ignoring fees and tax. This is an assumption for practising building a cash flow schedule. [Annuity, English Wikipedia](https://en.wikipedia.org/wiki/Annuity)

## Draw the timeline before using a formula

Put today at point 0 and the end of the three quarters at points 1, 2 and 3. If you contribute at the end of each quarter, the first contribution earns interest for two quarters, the next for one quarter, and the last has just been contributed at the measurement date. The value at point 3 equals 10 × 1.02² + 10 × 1.02 + 10 = **30.604 million**. To catch off-by-one-period errors yourself, write the exponent under each arrow. The exponent is the number of periods from the contribution to the measurement date.

If you contribute at the start of each quarter, cash comes in at points 0, 1 and 2. Each contribution earns exactly one more quarter. The final total is 30.604 × 1.02 = **31.21608 million**. The increase of 0.61208 million is the interest from putting all three contributions in earlier. The practical condition is that the first contribution must be available today.

## Working back from the target

If you need 31 million at point 3 and choose to contribute at the end of each quarter, call each contribution A. The common accumulation factor is 1.02² + 1.02 + 1 = 3.0604. Solving A = 31 / 3.0604 gives about 10.1294 million. If you can only contribute in multiples of 10,000 VND, round up to 10.13 million, then substitute back to get 31.001852 million. When the interest rate changes between quarters, multiply each contribution by the factors for exactly the periods remaining.

### Exercise F18-E1 · One quarter late

On the end-of-quarter schedule, the 10 million contribution at point 1 is moved to point 2. By how much does the balance at point 3 fall?

<details>
<summary>Solution F18-E1</summary>

Two contributions arrive together at point 2. The final amount is 20 × 1.02 + 10 = 30.4 million. The shortfall of 0.204 million equals 10 × (1.02² − 1.02).

</details>

### Exercise F18-E2 · Changing the interest rate

Contribute at the end of each quarter as before. The second quarter earns 1%, the third quarter 3%. What is the final total?

<details>
<summary>Solution F18-E2</summary>

The first contribution grows to 10 × 1.01 × 1.03 = 10.403 million. The second contribution grows to 10.3 million. Adding the last contribution gives 30.703 million. The first quarter's interest does not enter the calculation, because the cash arrives only at the end of the first quarter.

</details>

### Exercise F18-E3 · Changing the measurement date

You still contribute at the end of each quarter, but you must transfer the cash to buy the equipment just before the third contribution. How much is available?

<details>
<summary>Solution F18-E3</summary>

At that point the first two contributions have grown to 10.404 and 10.2 million, if interest has been credited. Only 20.604 million is available. Record the order of interest crediting, the transfer and the receipt of the contribution if all three happen on the same day.

</details>
