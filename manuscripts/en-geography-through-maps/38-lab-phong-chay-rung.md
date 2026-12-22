The commune of Đồi Thông is preparing for the dry season. Its committee has received a forest-fire plan in three parts: a lookout tower, satellite images and water tanks. This capstone reviews the plan, reusing NDVI from G34, the horizon from G35, the Gini coefficient from G36 and drainage density from G37. The commune, its maps and its data are invented. [Wildfire, English Wikipedia](https://en.wikipedia.org/wiki/Wildfire)

## The plan

*Part 1 · Lookout tower.* “The tower puts the lookout's eyes 36 m above a flat plain. The furthest edge of the forest is 25 km away, beyond the horizon, so the tower is useless for that area.” The trees at the edge are 4 m tall. A column of smoke is usually clear once it reaches 100 m.

*Part 2 · Satellite images.* “The NDVI of forest plot 7 fell from 0.71 in September last year to 0.45 in March this year. The forest has been cleared.” The file: March this year, near-infrared 0.29 and red 0.11; March last year, 0.30 and 0.11. Plot 7 is a forest that sheds its leaves in the dry season.

*Part 3 · Water tanks.* Five hamlets with equal numbers of households have 4, 6, 10, 30 and 50 tanks. The commune has money for 20 more. “Giving each hamlet 4 is the fairest. Besides, the 1:250,000 map shows a drainage density of only 0.8 km/km², so stream water cannot be used.” On the 1:50,000 map the density is 2.0 km/km².

## How to review

For each part, recalculate the figure and ask which question it answers. If a fire plan is wrong, the people who suffer live in the commune itself, so every comment must end with something to check on the ground.

### Exercise G38-E1 · The lookout tower

How far is the tower's horizon? Can treetops 25 km away be seen from it? From how far at most can a 100 m column of smoke be seen? What does the formula leave out?

<details>
<summary>Solution G38-E1</summary>

Horizon: 3.57 × √36 ≈ 21.4 km. Treetops at 4 m: 3.57 × (6 + 2) ≈ 28.6 km, more than 25 km, so they are still within range. Smoke at 100 m: 3.57 × (6 + 10) ≈ 57.1 km. The plan is wrong because it uses only one horizon, when two have to be added.

The formula assumes smooth ground and clear air. A hill, a row of trees near the tower or dry haze can cut the view much shorter. What to do: make controlled smoke or hang a coloured flag at the forest edge, and look from the planned height on a hazy day.

</details>

### Exercise G38-E2 · Forest plot 7

Calculate the NDVI for the two Marches. Does the conclusion “the forest has been cleared” hold? How is the number still useful for fire prevention?

<details>
<summary>Solution G38-E2</summary>

This year: 0.18 / 0.40 = 0.45. Last year: 0.19 / 0.41 ≈ 0.46. The same month in the two years is almost equal. The fall from September to March comes from the dry-season loss of leaves. There is no sign of clearing, although one comparison cannot rule out small patches inside the plot.

The number is still useful: a low NDVI tells you that the canopy has thinned, and dry fallen leaves may be covering the ground. Visit plot 7, check how much dry litter there is and then decide about clearing firebreaks. NDVI does not directly measure how dry the leaves on the ground are.

</details>

### Exercise G38-E3 · Twenty water tanks

Calculate the Gini coefficient now, after giving 4 tanks to each hamlet, and after giving 10 to each of the two hamlets with fewest. Which option reduces inequality more? Is Gini enough for the decision? Check the sentence about stream water too.

<details>
<summary>Solution G38-E3</summary>

Now (100 tanks): running totals 4, 10, 20, 50, 100%. Sum 0.04 + 0.14 + 0.30 + 0.70 + 1.50 = 2.68; Gini = 1 − 2.68 / 5 ≈ 0.46.

Equal shares: 8, 10, 14, 34, 54 tanks out of 120. Running totals 8, 18, 32, 66, 120. Sum (8 + 26 + 50 + 98 + 186) / 120 ≈ 3.07; Gini ≈ 0.39.

Adding to the two lowest: 14, 16, 10, 30, 50; in order 10, 14, 16, 30, 50. Running totals 10, 24, 40, 70, 120. Sum (10 + 34 + 64 + 110 + 190) / 120 = 3.40; Gini = 0.32. This option reduces it more.

Gini is not enough: a hamlet right beside the forest may need more tanks even with the same number of households, and an empty tank does not count. Look at the distance to the forest and the water level in the tanks.

On streams: the figure 0.8 comes from a map that leaves out small streams. With 2.0 km/km², the average distance to a stream is about 1 / (2 × 2.0) = 0.25 km. But many may be dry in exactly the fire season, so go and look in March before writing them into the plan.

</details>
