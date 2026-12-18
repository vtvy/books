In 1854, cholera broke out in London. Most of the medical profession at the time believed the disease spread through “bad air” (miasma). Dr John Snow believed it spread through water. To test the idea, he compared the number of deaths among households supplied by two water companies in south London. This piece of health history is an early example of using a controlled comparison to answer a causal question.

## Snow’s table

The Southwark and Vauxhall Company drew water from a polluted stretch of the Thames. The Lambeth Company had moved its intake upstream to cleaner water. The two companies’ supplies were intermixed in the same neighbourhoods, so their customers were alike in many ways. In his book *On the Mode of Communication of Cholera*, printed in 1855, Snow recorded that Southwark and Vauxhall supplied 40,046 houses with 1,263 deaths from cholera, and Lambeth supplied 26,107 houses with 98 deaths. [Data 8, University of Chicago: Snow’s grand experiment](https://data8.datascience.uchicago.edu/chapters/02/2/snow-s-grand-experiment)

Per 10,000 houses: 1,263 / 40,046 × 10,000 ≈ 315 and 98 / 26,107 × 10,000 ≈ 38. Snow’s table gives the second figure as 37, that is, it drops the fraction instead of rounding. The ratio is about 8.4 times. Some books say “fourteen times”, possibly because they use a different table or period. When you cite a ratio, recalculate it from the original table.

## Why this comparison is convincing

Snow did not choose who used dirty water and who used clean water. Which company supplied which household was largely decided by pipes laid earlier. The comparison groups were therefore nearly alike except for the water source. Snow’s reasoning resembles the idea of a modern randomised trial, even though there was no true random assignment.

### Exercise H07-E1 · Recalculating the rates

Calculate the deaths per 10,000 houses for each company and the ratio between the two figures.

<details>
<summary>Solution H07-E1</summary>

Southwark and Vauxhall about 315.4. Lambeth about 37.5. The ratio is about 8.4. If you use the two rounded figures 315 and 37, the ratio is about 8.5. State clearly which figures you are using.

</details>

### Exercise H07-E2 · The denominator

Why did Snow calculate per house instead of just comparing 1,263 with 98?

<details>
<summary>Solution H07-E2</summary>

The two companies supplied different numbers of houses. Comparing absolute numbers of deaths would mix the effect of the water source with the size of the customer base. The number of houses is not the number of people, so a rate per house can still be biased if household size differs between the two companies.

</details>

### Exercise H07-E3 · A rebuttal

Someone at the time says: “Southwark and Vauxhall customers were poorer, so more of them died.” How could Snow answer, based on the design of the comparison?

<details>
<summary>Solution H07-E3</summary>

The two companies’ supplies were intermixed in the same neighbourhoods, and many neighbouring houses used different sources. If poverty were the main cause, neighbouring houses should have similar rates regardless of the water company. To strengthen the case, you need more data comparing living standards between the two groups of customers.

</details>
