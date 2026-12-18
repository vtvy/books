On many wall maps of the world, Greenland looks almost as big as Africa. In reality, Africa covers about 30.37 million km² and Greenland about 2.17 million km², so Africa is about 14 times larger. The distortion comes from the Mercator projection, published in 1569. The projection preserves angles and directions, which is very useful for navigation, but it enlarges areas further from the equator. This chapter calculates the enlargement factor and chooses a projection for a purpose. [Mercator projection, English Wikipedia](https://en.wikipedia.org/wiki/Mercator_projection)

## The enlargement factor

On the Mercator projection, at latitude φ, lengths are stretched about 1 / cos φ times in both directions. Areas are therefore enlarged about 1 / cos² φ times. At 60° latitude, cos 60° = 0.5, so areas are enlarged about 4 times. At 72°, near the middle of Greenland, areas are enlarged about 10.5 times. Africa straddles the equator, so it is hardly enlarged at all. That is why Greenland looks unusually large.

## Choosing a projection for a purpose

No projection preserves area, shape, distance and direction all at once. Mercator preserves angles, so a route with a constant compass bearing is a straight line on the map. An equal-area projection suits maps that compare areas, such as maps of forests or farmland. When you read a world map, check the projection in the legend before comparing the sizes of regions.

### Exercise G13-E1 · Enlargement at another latitude

At 45° latitude, about how many times are areas enlarged on the Mercator projection?

<details>
<summary>Solution G13-E1</summary>

cos 45° ≈ 0.707, so cos² 45° = 0.5. Areas are enlarged about 1 / 0.5 = 2 times.

</details>

### Exercise G13-E2 · The real ratio

Check the figure “Africa is about 14 times larger than Greenland”.

<details>
<summary>Solution G13-E2</summary>

30.37 / 2.17 ≈ 14.0. On a Mercator map, Greenland is enlarged about 10 times, so the two look roughly equal even though they differ by a factor of 14.

</details>

### Exercise G13-E3 · Choosing a map

A group wants to compare countries’ forest areas on a world map. Should they use the Mercator projection?

<details>
<summary>Solution G13-E3</summary>

No. Mercator enlarges the areas of countries at high latitudes, so forests in Canada or Russia will look larger than they really are compared with tropical forests. Use an equal-area projection and name the projection in the legend.

</details>
