If a map were a weightless sheet of card and every inhabitant weighed the same, where would the card balance? That point is called the centre of population. In the United States it lay in Maryland, near the Atlantic coast, in 1790; by 1980 it was in Missouri, deep inland. This chapter calculates the centre of an invented province and asks what we may conclude when it moves. [Center of population, English Wikipedia](https://en.wikipedia.org/wiki/Center_of_population) · [Mean center of the United States population, English Wikipedia](https://en.wikipedia.org/wiki/Mean_center_of_the_United_States_population)

## A weighted average

Lay a square grid over the map, with x to the east and y to the north, in km. The province has four districts:

| District | x | y | Population 2010 (thousands) | Population 2020 (thousands) |
| --- | --- | --- | --- | --- |
| A | 0 | 0 | 40 | 40 |
| B | 30 | 0 | 20 | 60 |
| C | 10 | 40 | 20 | 20 |
| D | 40 | 30 | 20 | 30 |

Multiply each district's coordinates by its population, add them up and divide by the total population. In 2010: x = (0 + 600 + 200 + 800) / 100 = 16; y = (0 + 0 + 800 + 600) / 100 = 14. The centre is (16, 14).

A square grid works only for a small area. For a whole country you have to allow for the curve of the Earth, and each method gives a slightly different point.

## The centre is not the most convenient place

The centre of population makes the total of the *squared* distances as small as possible. It does not make the total distance travelled as small as possible. The point that does is the geometric median. On a straight road, that is simply the ordinary median.

Nor does anyone have to live at the centre. It can fall in the middle of a lake, on a mountain, or in a field between two cities.

### Exercise G30-E1 · The centre in 2020

Calculate the centre in 2020 and how far it has moved since 2010. In which direction did it move?

<details>
<summary>Solution G30-E1</summary>

The total population is 150 thousand. x = (0 + 1,800 + 200 + 1,200) / 150 ≈ 21.3. y = (0 + 0 + 800 + 900) / 150 ≈ 11.3. The new centre is (21.3, 11.3).

It moved 5.3 km east and 2.7 km south. The distance is √(5.33² + 2.67²) ≈ 6.0 km, to the east-south-east, towards district B, which gained the most people.

</details>

### Exercise G30-E2 · Where to put the market?

Five villages with equal populations lie along a road, at km 0, 1, 2, 3 and 44. Calculate the mean position and the median. For each, find the total distance from the five villages. Where should the market go?

<details>
<summary>Solution G30-E2</summary>

Mean: (0 + 1 + 2 + 3 + 44) / 5 = 10. Median: km 2. Total distance to km 10: 10 + 9 + 8 + 7 + 34 = 68 km. To km 2: 2 + 1 + 0 + 1 + 42 = 46 km.

At km 2 the total distance is shorter. The mean is pulled by the village at km 44 to a spot where there is no village at all. But that village still has to travel 42 km, so it may need a small market of its own. These are the two different criteria you met in G28.

</details>

### Exercise G30-E3 · The centre moved; did the people?

A news report says: “The centre of population moved 6 km to the east-south-east, which shows that people are moving house in that direction.” Check it against the table. Can the population change a great deal while the centre stays still?

<details>
<summary>Solution G30-E3</summary>

No district in the table lost people. District B gained 40 thousand, perhaps because births exceeded deaths, because people came from other provinces, or both. The centre only tells us that the distribution of population changed, not where any person went. To say something about migration you need migration data, as in G21.

The centre can stay still when changes balance. For example, take two towns 100 km apart with 50 thousand people each, both growing to 500 thousand: the population is ten times larger and the centre is still at km 50. So read the centre together with the population table, never alone.

</details>
