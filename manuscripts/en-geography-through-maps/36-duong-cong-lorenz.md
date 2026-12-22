Two communes have the same average area of farmland per household. In one, the households are all much alike; in the other, a few hold half the land. The average cannot tell the two apart. The Lorenz curve and the Gini coefficient can, up to a point. This chapter draws the curve, calculates the coefficient and shows what both of them still hide. The communes and their data are invented. [Gini coefficient, English Wikipedia](https://en.wikipedia.org/wiki/Gini_coefficient) · [Gini index for Vietnam, World Bank](https://data.worldbank.org/indicator/SI.POV.GINI?locations=VN)

## Line up, then add up

Line up the households from least land to most, divide them into five groups of equal size and add up their shares of the land. In commune A:

| Group of households | Share of land | Running total |
| --- | --- | --- |
| Lowest 20% | 5% | 5% |
| Next 20% | 10% | 15% |
| Middle 20% | 15% | 30% |
| Next 20% | 20% | 50% |
| Highest 20% | 50% | 100% |

Plot the percentage of households along the horizontal axis and the running total of land up the vertical one. That is the Lorenz curve. If all households were equal, it would be the diagonal. The more it sags, the more the land is concentrated.

## From a curve to a number

The Gini coefficient is the area between the diagonal and the curve, divided by the whole area under the diagonal. It runs from 0 (complete equality) to 1 (one household holds everything). With five equal groups:

Gini = 1 − (sum of [running total at the start of each group + running total at its end]) / 5

Commune A: (0 + 0.05) + (0.05 + 0.15) + (0.15 + 0.30) + (0.30 + 0.50) + (0.50 + 1) = 3.00. Gini = 1 − 3.00 / 5 = 0.40.

The World Bank publishes the figure for whole countries on a scale from 0 to 100. In 2022 Vietnam's was 36.1, Brazil's 51.9 and Sweden's 31.6. These measure people's living standards, not land. Some countries survey income and others spending, so check the notes before comparing.

### Exercise G36-E1 · Commune B

The land shares of the five groups in commune B are 10, 15, 20, 25 and 30%. Calculate the running totals and the Gini coefficient. Compare with commune A.

<details>
<summary>Solution G36-E1</summary>

Running totals: 10, 25, 45, 70, 100%. Sum: 0.10 + 0.35 + 0.70 + 1.15 + 1.70 = 4.00. Gini = 1 − 4.00 / 5 = 0.20. Land in commune B is shared much more evenly than in A. Because it uses five groups, this figure is slightly lower than one calculated household by household: it treats all households in a group as alike.

</details>

### Exercise G36-E2 · One number, two communes

Commune P: 5, 10, 15, 30, 40%. Commune Q: 8, 8, 8, 38, 38%. Calculate the two coefficients. Which group should be helped in each commune?

<details>
<summary>Solution G36-E2</summary>

Commune P: running totals 5, 15, 30, 60, 100. Sum 0.05 + 0.20 + 0.45 + 0.90 + 1.60 = 3.20, Gini = 0.36. Commune Q: running totals 8, 16, 24, 62, 100. Sum 0.08 + 0.24 + 0.40 + 0.86 + 1.62 = 3.20, Gini = 0.36.

The coefficients are equal but the curves have different shapes. In P the poorest group has only 5%, so it needs attention of its own. In Q 60% of households share the same low level, so a programme aimed only at the poorest 20% would miss another 40% in exactly the same position. The coefficient tells you *how much* inequality there is; the curve tells you *where* it lies.

</details>

### Exercise G36-E3 · Is a falling Gini good?

After a great flood, the Gini coefficient for usable farmland in commune A falls from 0.40 to 0.30. A report says: “People's lives have become fairer.” Describe one way in which Gini could fall without anyone being better off. What other data are needed?

<details>
<summary>Solution G36-E3</summary>

The flood may have ruined the riverside fields of the households with most land. They lost a great deal, those with little gained nothing, and Gini still fell. Everyone can be poorer and yet more equal.

The coefficient speaks only of how the cake is divided, not of how big it is. You also need the average usable area before and after the flood, the income of the poorest group and the number of households that lost all their land. Nor is land the whole of life: some households live by other work. A correct version: “Usable farmland is more evenly divided, mainly because households with much land lost some of it.”

</details>
