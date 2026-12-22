Rain falls on a basin of 100 km², but there are only three gauges. Averaging the three numbers is easy, but the gauges do not represent three areas of equal size. In 1911 the American meteorologist Alfred Thiessen used a way of dividing the map: every point takes the reading of the gauge nearest to it. This chapter draws those polygons and looks at where they fail. The basin and its data are invented. [Voronoi diagram, English Wikipedia](https://en.wikipedia.org/wiki/Voronoi_diagram)

## Drawing the boundaries

Join two neighbouring gauges with a straight line. Draw its perpendicular bisector: every point on it is equally far from both gauges. The bisectors meet and divide the map into polygons, each with one gauge. Measure the area of each polygon that lies inside the basin, for example with the dot grid of G40.

## A weighted average

| Gauge | Rain (mm) | Area of polygon (km²) |
| --- | --- | --- |
| A, on the mountain | 120 | 10 |
| B, at its foot | 60 | 30 |
| C, on the plain | 30 | 60 |

Average rain = (120 × 10 + 60 × 30 + 30 × 60) / 100 = 4,800 / 100 = 48 mm.

The simple average is (120 + 60 + 30) / 3 = 70 mm. It is much higher because it gives gauge A, which represents only 10 km², the same weight as gauge C.

### Exercise G42-E1 · How much water?

1 mm of rain on 1 km² is 1,000 m³. Calculate the water that fell on the basin by each average. How large is the difference? If the figure is used to run a reservoir, which direction of error is more dangerous?

<details>
<summary>Solution G42-E1</summary>

48 × 100 × 1,000 = 4.8 million m³. 70 × 100 × 1,000 = 7.0 million m³. The difference is 2.2 million m³, or about 46% more.

An overestimate may lead to an unnecessary release of water, causing flooding downstream and a shortage later. An underestimate may leave no room in the reservoir for a flood. Both do harm, so report a margin of error with the figure. Not all the rain reaches the reservoir: some sinks in and some evaporates, as in G08.

</details>

### Exercise G42-E2 · A one-dimensional valley

A narrow valley is 12 km long and of even width. Gauge A is at km 0 (120 mm), B at km 4 (60 mm) and C at km 10 (30 mm). Find the boundaries of the zones and the average rain.

<details>
<summary>Solution G42-E2</summary>

Between A and B: km 2. Between B and C: km 7. A covers 2 km, B 5 km and C 5 km. Average = (120 × 2 + 60 × 5 + 30 × 5) / 12 = 690 / 12 = 57.5 mm. Because the width is even, length can stand in for area.

</details>

### Exercise G42-E3 · Gauge B breaks down

In the valley of E2 gauge B loses its data. Recalculate with A and C only. How much does the result change? Why is the method weak in mountains, and what can be done?

<details>
<summary>Solution G42-E3</summary>

The A–C boundary is at km 5. Average = (120 × 5 + 30 × 7) / 12 = 810 / 12 = 67.5 mm, 10 mm or about 17% higher, although the rain was the same. When comparing years, check whether the network of gauges has changed; if so, an “increase” may come only from the gauges.

In mountains rain varies with height and with the direction of the slope, while the method knows only distance. Rain also jumps suddenly at the edge of a polygon, which does not happen on the ground. You can add gauges at different heights, use rain radar, or calculate from the relation between rain and height. When nothing else is available, Thiessen polygons are still better than a simple average if the gauges are unevenly spread.

</details>
