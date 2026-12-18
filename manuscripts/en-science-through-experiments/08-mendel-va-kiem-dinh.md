Gregor Mendel crossed pea plants and counted the seeds in the offspring generation. In the paper he published in 1866, for the seed shape trait, he counted 5,474 round seeds and 1,850 wrinkled seeds, a ratio of about 2.96 : 1. For cotyledon colour, he counted 6,022 yellow seeds and 2,001 green seeds, about 3.01 : 1. This chapter uses the chi-squared test to ask: do these numbers fit the theoretical 3 : 1 ratio? [Mendel's paper on MendelWeb](https://cs.brown.edu/people/rblumber/MendelWeb/Mendel.html)

## The chi-squared test

The total number of seeds scored for shape is 7,324. Under a 3 : 1 ratio, the expected counts are 5,493 round and 1,831 wrinkled. The statistic is χ² = Σ (observed − expected)² / expected = 19² / 5,493 + 19² / 1,831 ≈ 0.066 + 0.197 = 0.263. With two groups, there is 1 degree of freedom. The critical value at the 5% significance level is 3.84. The value 0.263 is much smaller, so the data fit the 3 : 1 ratio.

The test does not “prove” the 3 : 1 ratio. It only shows that the data do not contradict that hypothesis.

## Data too good?

In 1936, the statistician Ronald Fisher analysed all of Mendel's data and argued that they fit the theory more closely than chance usually allows. The debate about the cause continues. The lesson is that a data set can be suspicious because it fits too well, not only because it deviates too much.

### Exercise S08-E1 · Cotyledon colour

Calculate χ² for 6,022 yellow and 2,001 green against a 3 : 1 ratio.

<details>
<summary>Solution S08-E1</summary>

Total 8,023. Expected 6,017.25 and 2,005.75. The difference is 4.75 in both groups. χ² = 4.75² / 6,017.25 + 4.75² / 2,005.75 ≈ 0.004 + 0.011 = 0.015. Very small compared with 3.84.

</details>

### Exercise S08-E2 · A class cross

A class counts 70 round seeds and 30 wrinkled seeds. Does this fit 3 : 1?

<details>
<summary>Solution S08-E2</summary>

Expected 75 and 25. χ² = 25/75 + 25/25 ≈ 0.333 + 1 = 1.33, less than 3.84. The data still fit. A sample of 100 seeds is small, so a deviation from 75 : 25 is not surprising.

</details>

### Exercise S08-E3 · What “too good a fit” means

If ten classes each count 100 seeds and all report exactly 75 : 25, what should a reviewer think?

<details>
<summary>Solution S08-E3</summary>

With 100 seeds, the number of round seeds usually varies by a few seeds around 75. Ten classes all getting exactly 75 is unlikely by chance. Ask how the seeds were counted, how hard-to-classify seeds were sorted, and whether anyone rounded the results.

</details>
