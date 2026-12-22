“We had a hundred-year flood last year, so the next one must be nearly a hundred years away.” That sounds reasonable and is wrong. A “hundred-year flood” is a level with a 1% chance of being reached or exceeded in *each* year, not an appointment. This chapter calculates the chance of a flood over many years and looks at how the period is estimated from records. [100-year flood, English Wikipedia](https://en.wikipedia.org/wiki/100-year_flood)

## Probability over many years

If the chance of reaching that level is 1% in any year, the chance of *not* reaching it in one year is 0.99. Assuming the years are independent, the chance of not reaching it in n years is 0.99 multiplied by itself n times. So:

chance of at least one = 1 − 0.99ⁿ

Over 30 years: 1 − 0.99³⁰ ≈ 26%. Over 100 years: about 63%, not 100%. A house in the hundred-year flood zone that is used for 30 years has more than a one in four chance of being flooded at least once.

Many rivers taken together are another matter. If a country has 200 independent rivers, on average 2 of them have a hundred-year flood every year. Newspapers can report a “hundred-year flood” almost every year without anyone being wrong.

## Estimating from a short record

Few places have a hundred years of data. People take the highest water level of each year, rank the levels from highest to lowest and use an approximate formula:

T = (n + 1) / m

Here n is the number of years of data and m is the rank. With an invented record of 19 years, the highest flood (m = 1) has T = 20 years and the second has T = 10 years. To say anything about a hundred-year flood from 19 years of data, you must extend the curve beyond what was measured, and the error grows quickly. Changes in the climate and the river bed also make old data less representative of the future.

### Exercise G31-E1 · The twenty-year flood

A temporary bridge can withstand anything below the twenty-year flood (a 5% chance each year) and will be used for 10 years. Calculate the chance that this level is reached or exceeded at least once. Why can you not take 5% × 10 = 50%?

<details>
<summary>Solution G31-E1</summary>

1 − 0.95¹⁰ ≈ 1 − 0.599 = 0.401, about 40%. Multiplying 5% × 10 gives the average number of floods in 10 years, which is 0.5. It counts cases with two or more floods more than once. Try 30 years and the mistake is obvious: 5% × 30 = 150%, which cannot be a probability.

</details>

### Exercise G31-E2 · After a big flood

A town has just had a hundred-year flood. Someone selling land says: “Don't worry, the next one is a long way off.” What is the chance of reaching that level next year? Could the recent flood mean that the figure of 1% has to change?

<details>
<summary>Solution G31-E2</summary>

If the years are independent and the estimate is right, the chance is still 1%. The river does not remember last year's flood, just as in S29 the first child's blood group does not change the odds for the next.

But the flood is new data. If there have been two “hundred-year” floods in 19 years, the level given that name may have been set too low, or conditions in the basin may have changed, for example through loss of forest. Then the calculation must be redone, and the true chance may be above 1%. Either way, “a long way off” has no basis.

</details>

### Exercise G31-E3 · Rewriting a warning sign

A sign by the river says: “100-year flood level: 6.2 m.” Residents take it to mean once in a hundred years. Rewrite it so that a house buyer understands it correctly, using the figure for 30 years.

<details>
<summary>Solution G31-E3</summary>

One version: “Each year there is a 1% chance that the water will reach 6.2 m or higher. Over 30 years the chance of this happening at least once is about 26%, or roughly 1 in 4. It can happen two years running. Estimated from 19 years of data, so the true level may differ.” The new sign drops “100-year”, gives the chance over the time people often stay in one house, and states how long the record is. Keep the mark at 6.2 m on the post, because the number is useful only if readers can picture how high it is.

</details>
