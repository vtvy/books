Nobody can count every snail in a garden. Ecologists estimate the number of animals by catching a group, marking them, releasing them and then catching again. The share of marked animals in the second catch tells you how large the whole population is. This chapter tries the method on a jar of beans, where the true answer can be checked, and then applies it to snails. [Mark and recapture, English Wikipedia](https://en.wikipedia.org/wiki/Mark_and_recapture)

## The share in the sample equals the share in the population

On the first visit, catch and mark n animals, then release them. On the second visit, catch K animals, of which k carry a mark. If the marked animals have mixed evenly, the share k / K in the sample is close to the share n / N in the whole population. That gives the Lincoln–Petersen estimate: N ≈ n × K / k.

When k is small, this formula tends to give results that are too large. The Chapman estimate, N ≈ (n + 1)(K + 1) / (k + 1) − 1, is less biased for small samples. Keep the whole-number part of the result, without rounding up. Both formulas rest on the same assumptions. The population is closed: no animals are born, die, arrive or leave between the two visits. Marks are not lost. Marked and unmarked animals are equally likely to be caught.

## A jar of beans and a garden of snails

A jar holds white beans. Take out 50 beans, mark them with a pen, put them back and shake well. On the second draw, take 60 beans and find 10 with marks. The Lincoln–Petersen estimate is 50 × 60 / 10 = 300 beans. Tipping the jar out and counting shows how far off the estimate is. Repeat a few times and you will see k change from draw to draw. With the same n and K, k = 8 gives 375 beans and k = 12 gives 250 beans.

In a garden, a group catches 60 snails after an evening rain, dabs nail varnish on their shells and releases them where they were found. Two nights later the group catches 45 snails, 9 of them marked. Lincoln–Petersen gives 60 × 45 / 9 = 300 snails. Chapman gives 61 × 46 / 10 − 1 = 279.6, so about 279 snails. The group should report “about 280–300 snails” along with the assumptions, not a figure precise to a single snail.

### Exercise S20-E1 · The real jar

Tipping the jar out gives 312 beans. For the draw with k = 10, by what percentage do the Lincoln–Petersen and Chapman estimates differ from the true count?

<details>
<summary>Solution S20-E1</summary>

Lincoln–Petersen gives 300 beans, off by (300 − 312) / 312 ≈ −3.8%. Chapman gives (51 × 61) / 11 − 1 ≈ 281.8, whole-number part 281 beans, off by about −9.9%. One draw is not enough to say which formula is better. You need many repeats and the average of each method.

</details>

### Exercise S20-E2 · Rain washes off the varnish

Heavy rain falls between the two visits and some of the varnish washes off. The second catch shows only 6 marked snails instead of 9. How does the estimate change, and in which direction is it wrong?

<details>
<summary>Solution S20-E2</summary>

N ≈ 60 × 45 / 6 = 450 snails, more than 300. Lost marks make k smaller, so the estimate is too large. You can test how long the marks last on a few snails kept separately, or use two different kinds of mark to check how many are lost.

</details>

### Exercise S20-E3 · Too small a sample

Another group marks 20 snails and catches 15 on the second visit. Calculate the Lincoln–Petersen estimate for k = 2 and for k = 3. What does this say about sample size?

<details>
<summary>Solution S20-E3</summary>

k = 2 gives 20 × 15 / 2 = 150 snails. k = 3 gives 20 × 15 / 3 = 100 snails. A single snail changes the estimate by 50%. When k is only a few animals, the result is almost useless. Mark more animals or catch more on the second visit, so that k reaches a few dozen.

</details>
