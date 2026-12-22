Standing on a beach, how far can you see? With your eyes 1.6 m above the water, the answer is about 4.5 km, closer than many people think. The Earth is curved, so the surface of the sea drops below your line of sight. This chapter calculates the distance to the horizon, explains why a departing ship loses its hull first and its mast last, and works out from where a lighthouse can be seen. [Horizon, English Wikipedia](https://en.wikipedia.org/wiki/Horizon)

## A short formula

The line of sight to the horizon touches the surface at one point and is at right angles to the Earth's radius there. From that right-angled triangle, with a radius of 6,371 km and an eye height h very much smaller than the radius, we get:

d ≈ 3.57 × √h

with h in metres and d in kilometres.

| Position of the eye | h (m) | d (km) |
| --- | --- | --- |
| Standing on a beach | 1.6 | 4.5 |
| Deck of a ship | 10 | 11.3 |
| Top of a hill | 100 | 35.7 |

The square root makes d grow slowly: to see twice as far, you must climb four times as high.

## Adding two horizons

Two objects can see each other when the straight line between them just skims the sea. The greatest distance is the sum of the two horizon distances:

D ≈ 3.57 × (√h₁ + √h₂)

The formula ignores refraction. Air near the sea bends light downwards slightly, so in practice you can often see a few per cent further. On the other hand, haze and dust often cut the view much shorter. The formula gives the limit set by the shape of the Earth; it does not promise a clear day.

### Exercise G35-E1 · The lighthouse

A lighthouse lamp is 49 m above the sea. From how far at most can it be seen by someone on the beach with eyes at 1.6 m? And by someone on a ship's deck with eyes at 10 m?

<details>
<summary>Solution G35-E1</summary>

From the beach: 3.57 × (√1.6 + √49) = 3.57 × (1.26 + 7) ≈ 29.5 km. From the deck: 3.57 × (3.16 + 7) ≈ 36.3 km. Most of the distance comes from the height of the lamp, not of the observer. That is why lighthouses are built tall or placed on hills. The lamp must also be bright enough to be seen from that far.

</details>

### Exercise G35-E2 · The hidden part of an island

Your eyes are 4 m above the sea. An island is 20 km away. How many metres of its lower part are hidden? A classmate takes a photo that shows the hilltop but not the harbour and blames the camera. Explain.

<details>
<summary>Solution G35-E2</summary>

Your horizon: 3.57 × √4 = 7.14 km. The rest: 20 − 7.14 = 12.86 km. Hidden height: (12.86 / 3.57)² ≈ 13 m. Everything lower than about 13 m, including the harbour and low houses, is below the line of sight. A better lens only enlarges what is already visible; it cannot lift what is hidden. Climb higher and more appears: that is how to test the explanation.

</details>

### Exercise G35-E3 · Can you see the sea from Fansipan?

Fansipan is about 3,143 m high. Calculate the horizon distance from the formula. The nearest coast is about 350 km away. Can the sea be seen? What else does the formula assume that is not true here?

<details>
<summary>Solution G35-E3</summary>

3.57 × √3,143 ≈ 200 km. The coast is further, so the surface of the sea cannot be seen, however clear the day. A few per cent more from refraction is not enough.

The formula assumes that between the observer and the horizon lies a smooth surface like the sea, at 0 m. Around Fansipan there are mountains, so in many directions the view is blocked sooner. To find out what can really be seen, draw a terrain profile from contour lines as in G04. The figure of 350 km should also be measured again on a map with the method in G02.

</details>
