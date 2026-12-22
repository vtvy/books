Satellites look at forests in a kind of light our eyes cannot see. Healthy leaves absorb red light for photosynthesis but strongly reflect near-infrared light. Comparing the two gives one number that shows where there are many leaves: the vegetation index NDVI. This chapter calculates NDVI, reads a map of it and asks when a place that “loses its green” has not lost a forest. The data are invented. [Normalized difference vegetation index, English Wikipedia](https://en.wikipedia.org/wiki/Normalized_difference_vegetation_index)

## A difference divided by a sum

NDVI = (near-infrared − red) / (near-infrared + red)

Both quantities are the share of light reflected, from 0 to 1. The result lies between −1 and 1:

| Surface | Near-infrared | Red | NDVI |
| --- | --- | --- | --- |
| Dense forest | 0.45 | 0.05 | 0.80 |
| Bare soil | 0.25 | 0.20 | 0.11 |
| Lake | 0.02 | 0.05 | −0.43 |

Because we divide by the sum, the index is less affected when sunlight is equally stronger or weaker in both bands. According to the source, shrubs and grassland usually give about 0.2–0.4; dense forest is much higher; rock, sand and snow are near 0; water is usually negative or near 0.

## The number does not know which plant it is

NDVI tells you *how much green leaf there is*, not whether it is natural forest, a rubber plantation or rice about to flower. A rice field can be as green as a forest this month and bare stubble the next. Cloud also pulls the index down.

So people compare images from the same season in different years, look at a whole series over time and check some points on the ground. An NDVI map shows *where to go and look*; it is not yet the answer.

### Exercise G34-E1 · Three pixels

Pixel A: near-infrared 0.40, red 0.08. Pixel B: 0.30 and 0.24. Pixel C: 0.03 and 0.06. Calculate the NDVI and guess the surface. If thin cloud cut both of pixel A's values exactly in half, how would its NDVI change?

<details>
<summary>Solution G34-E1</summary>

A: 0.32 / 0.48 ≈ 0.67, plenty of green leaf. B: 0.06 / 0.54 ≈ 0.11, bare soil or few plants. C: −0.03 / 0.09 ≈ −0.33, perhaps water. With both of A's values halved: (0.20 − 0.04) / (0.20 + 0.04) ≈ 0.67, unchanged. Real cloud does not cut the two bands equally, and it reflects light itself, so cloudy images still have to be discarded or corrected.

</details>

### Exercise G34-E2 · Lost forest or harvested rice?

Two areas have these NDVI values. Area M: 0.78 in May 2024, 0.22 in June 2024, 0.77 in May 2025. Area N: 0.80 in May 2024, 0.30 in June 2024, 0.31 in May 2025. Which may have lost forest? What should be done before reporting it?

<details>
<summary>Solution G34-E2</summary>

Area M falls and is back at its old level a year later, like rice that is harvested and replanted. Area N falls and is still low in the same season the next year, so it may have lost forest or changed to another land use. Before reporting it, look at an ordinary colour image from the same day, check for cloud, look at the months in between and have someone visit the place. Comparing only May with June 2024, you would wrongly call both areas “lost forest”.

</details>

### Exercise G34-E3 · Half trees, half soil

A pixel 30 m wide is half dense forest and half bare soil, with the values in the table. Calculate the NDVI of the whole pixel from the average reflectances. Is it equal to the average of 0.80 and 0.11? What does this tell us about reading the map?

<details>
<summary>Solution G34-E3</summary>

Average near-infrared: (0.45 + 0.25) / 2 = 0.35. Average red: (0.05 + 0.20) / 2 = 0.125. NDVI = 0.225 / 0.475 ≈ 0.47. The average of the two NDVI values is about 0.46: close but not equal, because NDVI is a ratio and cannot simply be averaged.

More important, 0.47 looks like neither dense forest nor bare soil. A reader might take it for an area evenly covered with sparse trees. A large pixel hides the boundary inside it, like the choice of areas in G07.

</details>
