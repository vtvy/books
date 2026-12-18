Every point on Earth is located by its latitude and longitude. Central Hanoi is at about 21.03° N, 105.85° E. Central Ho Chi Minh City is at about 10.82° N, 106.63° E. This chapter reads coordinates, calculates the great-circle distance on a sphere and compares it with the real travel distance. [Haversine formula, English Wikipedia](https://en.wikipedia.org/wiki/Haversine_formula)

## How long is one degree

Treat Earth as a sphere with a mean radius of about 6,371 km. One degree of latitude is about 2π × 6,371 / 360 ≈ 111.2 km in the north–south direction. The two cities are about 10.2 degrees of latitude apart, so the north–south part alone is about 1,135 km. One degree of longitude gets shorter towards the poles, because the meridians converge. At latitude φ, one degree of longitude is about 111.2 × cos φ km long.

## The haversine formula

The shortest distance between two points on a sphere follows a great circle. The haversine formula gives that distance from the coordinates of the two points. With the coordinates above, the distance from Hanoi to Ho Chi Minh City is about 1,138 km. The walking or driving distance is much longer, because roads follow the terrain and pass through towns. When you report a distance, state whether it is a straight-line distance or a travel distance.

### Exercise G02-E1 · The east–west part

The two cities are about 0.78 degrees of longitude apart. At a mean latitude of about 16°, how many kilometres long is the east–west part?

<details>
<summary>Solution G02-E1</summary>

111.2 × cos 16° ≈ 106.9 km for one degree. Multiplying by 0.78 gives about 83 km. This part is small compared with the north–south part, so the straight-line distance is only a few kilometres longer than the north–south distance.

</details>

### Exercise G02-E2 · A quick check

Use the Pythagorean theorem on a plane with the north–south and east–west parts. Is the result close to the haversine formula? When is this method badly wrong?

<details>
<summary>Solution G02-E2</summary>

√(1,135² + 83²) ≈ 1,138 km, very close to the haversine result. The flat approximation is badly wrong over long distances, such as between two continents, or near the poles.

</details>

### Exercise G02-E3 · Wrongly written coordinates

A document places Hanoi at 105.85° N, 21.03° E. What went wrong?

<details>
<summary>Solution G02-E3</summary>

The latitude and longitude were swapped. Latitude only runs from 0° to 90°, so 105.85° cannot be a latitude. When you enter coordinates into a digital map, check the order the tool expects, because some tools take longitude first.

</details>
