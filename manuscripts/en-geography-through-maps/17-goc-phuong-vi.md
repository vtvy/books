In the field, “head north-east” is not enough to arrive at the right place. People using a map and compass give directions as a bearing, measured clockwise from north, from 0° to 360°. This chapter measures a bearing and a distance on a 1:25,000 map, works out the back bearing and corrects for the difference between grid north and magnetic north. The map and the points in this chapter are simulated. [Azimuth, English Wikipedia](https://en.wikipedia.org/wiki/Azimuth)

## A bearing from map coordinates

On a map with a square grid, measure how far the destination lies from the starting point: Δe to the east and Δn to the north, in centimetres. The map distance is √(Δe² + Δn²). The bearing is the angle whose tangent is Δe / Δn, placed in the correct quadrant: north is 0°, east 90°, south 180°, west 270°.

From point A, point B lies 3 cm east and 4 cm north. The map distance is √(9 + 16) = 5 cm. At 1:25,000, 1 cm represents 250 m, so the real distance is 1.25 km. The bearing is arctan(3/4) ≈ 36.9°, rounded to 37°. To return from B, follow the back bearing, adding or subtracting 180°: 37° + 180° = 217°.

## Three norths

A map can use three norths. True north points to the geographic North Pole. Grid north is the direction of the vertical grid lines. Magnetic north is where the compass needle points, and it differs from true north by an angle called the magnetic declination, which varies with place and year. The margin of a topographic map usually gives the differences between the norths. [Magnetic declination, English Wikipedia](https://en.wikipedia.org/wiki/Magnetic_declination)

Suppose the map margin says magnetic north is 1° west of grid north. The compass needle points 1° to the left, so every bearing read on the compass is 1° larger than the bearing measured on the grid. To go from A to B, set the compass to 37° + 1° = 38°. One degree sounds small, but the error in direction builds up with distance.

### Exercise G17-E1 · Point C

Point C lies 2 cm west and 2 cm north of A. Calculate the bearing and the real distance from A to C.

<details>
<summary>Solution G17-E1</summary>

The map distance is √(4 + 4) ≈ 2.83 cm, about 0.71 km. The direction is halfway between west and north, 45° from each, so the bearing is 360° − 45° = 315°.

</details>

### Exercise G17-E2 · Five degrees off

Someone walks from A towards B but sets the compass 5° off. After 1.25 km, about how many metres to the side of B are they?

<details>
<summary>Solution G17-E2</summary>

The sideways error is about 1,250 × sin 5° ≈ 109 m. In a forest or in hills, 100 m is enough to miss a footpath. That is why walkers pick a landmark that is easy to see along the bearing, walk to it, then take the bearing again.

</details>

### Exercise G17-E3 · Point D and the compass

Point D lies 5 cm east and 1 cm south of A. Calculate the grid bearing, the compass bearing with magnetic north 1° west of grid north, and the real distance.

<details>
<summary>Solution G17-E3</summary>

The direction is a little south of east: grid bearing = 90° + arctan(1/5) ≈ 90° + 11.3° = 101.3°. The compass bearing is ≈ 102.3°, so set the compass to about 102°. The map distance is √(25 + 1) ≈ 5.10 cm, about 1.27 km.

</details>
