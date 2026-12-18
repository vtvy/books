In a low-lying delta, a water level just a few tens of centimetres higher can flood a large extra area. To estimate it, people use a table of land area by elevation. This chapter builds a cumulative table for a simulated coastal district, reads the area below a water level, interpolates and lists what the calculation leaves out. The data in this chapter are simulated. [Sea level rise, English Wikipedia](https://en.wikipedia.org/wiki/Sea_level_rise)

## A table of area by elevation

The simulated district covers 600 km². From an elevation map, the area in each band is: below 0.5 m, 120 km²; 0.5 to 1.0 m, 180 km²; 1.0 to 1.5 m, 150 km²; 1.5 to 2.0 m, 90 km²; above 2.0 m, 60 km². Adding up from the bottom: below 0.5 m is 120 km² (20%), below 1.0 m is 300 km² (50%), below 1.5 m is 450 km² (75%), below 2.0 m is 540 km² (90%).

When a spring tide plus a storm surge pushes the water up to 1.0 m, and if there are no dykes or sluices, about 300 km², half the district, lies below the water level. The cumulative table answers “how much area lies below level x” at once, without measuring the map again.

## Interpolation and limits

Suppose the mean sea level rises by another 0.3 m. The same spring tide would bring the water to 1.3 m. This level lies between 1.0 m and 1.5 m. If the area in the 1.0–1.5 m band is spread evenly by elevation, then 0.3 / 0.5 = 60% of 150 km², or 90 km², lies below 1.3 m. The total area below the water level is 300 + 90 = 390 km², about 65% of the district.

This is a “bathtub” estimate, filling by elevation. It ignores dykes, sluices and drainage canals, which can keep water out or let it in. It treats the water as rising instantly, while a tide lasts only a few hours. It also treats the ground as fixed, while many deltas are sinking. The result shows which areas are at risk, not an exact flood map.

### Exercise G20-E1 · A level of 1.5 m

A large spring tide brings the water to 1.5 m. What percentage of the district lies below the water level? Where is the land that stays dry?

<details>
<summary>Solution G20-E1</summary>

Below 1.5 m is 450 km², or 75% of the district. The dry land is the 150 km² at 1.5 m or higher, made up of 90 km² in the 1.5–2.0 m band and 60 km² above 2.0 m. That is where evacuation points and supply stores should go.

</details>

### Exercise G20-E2 · Subsidence

If the ground across the district sinks evenly by 0.2 m over ten years, while the sea level rises by 0.3 m, what level relative to today’s ground does the same spring tide reach? How much area lies below the water level?

<details>
<summary>Solution G20-E2</summary>

Relative to the ground, the water is 0.3 + 0.2 = 0.5 m higher, so the equivalent level is 1.0 + 0.5 = 1.5 m. By the table, the area below that level is 450 km², or 75%. Subsidence and sea level rise add together. For the ground, sinking land is the same as rising water.

</details>

### Exercise G20-E3 · Reading a flood map

A newspaper prints a map shading 65% of the district in red with the caption: “By then 65% of the district will be underwater.” Correct the caption.

<details>
<summary>Solution G20-E3</summary>

“Ignoring dykes and drainage, 65% of the district lies below the water level during a spring tide with a surge reaching 1.3 m.” The new caption makes clear that this is the peak level of one event, not permanent flooding, and states the assumption about dykes.

</details>
