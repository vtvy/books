The commune of Suối Trong has a small reservoir. Before the rainy season it needs to know how much the reservoir holds, how much one storm brings and how fast the outlet can empty it. This capstone answers with a map, rain readings and an orange, reusing G39 to G42. The commune, reservoir and data are invented. [Reservoir, English Wikipedia](https://en.wikipedia.org/wiki/Reservoir)

## The file

*Reservoir.* On a 1:10,000 map, a grid of dots 1 cm apart gives 23 dots inside and 8 on the shore. When full, its average depth is 3 m.

*Rain.* The basin covers 20 km². Gauge P in the hills measured 90 mm; its Thiessen polygon is 8 km². Gauge Q lower down measured 40 mm; its polygon is 12 km². About 40% of the rain runs into the reservoir.

*Stream below the outlet.* Cross-section 1.5 m². An orange drifts 10 m in 12.5 seconds. The stream is 9 km long to the village downstream, with its ends 6 km apart. Someone proposes straightening it to 6.3 km “so that water drains fast and everyone gains”.

## From numbers to a decision

The three calculations are linked: a mistake in the first follows you to the last. So write beside each result what makes it uncertain. The final conclusion is not a number but something to do before it rains.

### Exercise G43-E1 · How much does the reservoir hold?

How many hectares does each dot stand for? Calculate the area of the reservoir and its volume when full. Which is less certain, the area or the depth?

<details>
<summary>Solution G43-E1</summary>

1 cm is 100 m, so each dot is 1 ha. Dots: 23 + 8 / 2 = 27, so the area is about 27 ha = 270,000 m². Volume 270,000 × 3 = 810,000 m³.

The depth is less certain: the bed is not flat, and settling mud makes it shallower. If the true average depth is 2.5 m, the volume is only 675,000 m³, 17% less. Measure the depth at many points with a marked line, from a boat, with life jackets and an adult. A grid of 27 dots is also rather coarse; place it several times and average.

</details>

### Exercise G43-E2 · How much does the storm bring?

Calculate the weighted average rain and the water reaching the reservoir. If it already holds 450,000 m³, will it overflow? What if the simple average is used?

<details>
<summary>Solution G43-E2</summary>

Average rain: (90 × 8 + 40 × 12) / 20 = 1,200 / 20 = 60 mm. Water fallen: 60 × 20 × 1,000 = 1,200,000 m³. 40% reaches the reservoir: 480,000 m³. It would hold 450,000 + 480,000 = 930,000 m³, about 120,000 m³ above its 810,000 m³ if nothing is released.

The simple average is 65 mm, giving 520,000 m³, only 8% more. Here the two methods are close because the polygons do not differ much, unlike in G42. The least certain item is the 40%: soil that is already saturated may send in far more. At 60% the inflow is 720,000 m³.

</details>

### Exercise G43-E3 · Releasing early, and should the stream be straightened?

Calculate the discharge of the stream (factor 0.8). How long does it take to release 120,000 m³? Calculate the sinuosity before and after straightening, and the time water takes to reach the village if its velocity stays the same. Write advice for the commune in three sentences.

<details>
<summary>Solution G43-E3</summary>

Surface velocity 10 / 12.5 = 0.80 m/s; average 0.64 m/s. Discharge 1.5 × 0.64 = 0.96 m³/s, about 83,000 m³ a day. Releasing 120,000 m³ takes 125,000 seconds, about 1.4 days.

Sinuosity: 9 / 6 = 1.5, meandering; after straightening 6.3 / 6 = 1.05, winding. Time: 9,000 / 0.64 ≈ 3.9 hours; 6,300 / 0.64 ≈ 2.7 hours. In fact the straightened stream is steeper, so the water would run faster still. The village downstream would have over an hour less to prepare, so it is not true that “everyone gains”.

Advice: “Release at least 120,000 m³ before the rain, which means starting about two days ahead, and warn the village downstream before opening the outlet. Measure the depth of the reservoir and the flow of the stream again, because both are only estimates. Do not straighten the stream before calculating the floods for the village downstream and asking its people.”

</details>
