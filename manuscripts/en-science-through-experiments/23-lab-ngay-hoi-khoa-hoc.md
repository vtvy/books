This capstone reads three reports from a school science day. Each report has real measurements and a wrong conclusion. Your job is to recalculate, identify the assumption that was broken and suggest how to measure again. It reuses experiment design from S10, uncertainty from S02 and the three measurements in S19, S20 and S22. Work through all three exercises before opening the solutions, then note which chapter to reread for each mistake. [Scientific method, English Wikipedia](https://en.wikipedia.org/wiki/Scientific_method)

## Three reports

Group A repeated Eratosthenes’ measurement with a school in Vinh. The stick was 1.000 m tall, the shortest shadow was 0.384 m in Hanoi and 0.338 m in Vinh. The group took the driving distance between the two places from a map, 290 km, and concluded: “The Earth’s circumference is about 44,800 km, so the textbook is wrong.”

Group B estimated the number of snails in a vegetable bed. The group caught 40 snails, marked them with varnish and released them straight back in the middle of the bed. Ten minutes later it caught 40 snails in the same spot and found 20 marked. Conclusion: “The bed holds about 80 snails.”

Group C tested the inverse-square law with a ceiling LED panel 60 cm wide. After subtracting the background, the illuminance was 900 lx at 0.30 m, 420 lx at 0.60 m and 160 lx at 1.20 m. Conclusion: “Illuminance does not fall with the square of the distance, so the law is wrong.”

## How to read a report

For each report, ask four questions. Which measurements can be used? Is the calculation right? Which assumptions does the model or formula rest on, and did the experiment keep them? If not, in which direction is the result wrong? A good conclusion states its scope, “under these conditions the measurements do or do not agree with the model”, rather than “the law is wrong” or “the book is wrong”.

### Exercise S23-E1 · Which distance?

Recalculate Group A’s result and find the mistake. What is the correct result?

<details>
<summary>Solution S23-E1</summary>

The angle difference is arctan(0.384) − arctan(0.338) ≈ 21.01° − 18.68° = 2.33°. With 290 km, C ≈ 360 / 2.33 × 290 ≈ 44,800 km, so the arithmetic is right. The mistake is the distance. The formula needs the north–south distance along the meridian, about 259 km, not a winding road. With 259 km, C ≈ 40,000 km. Reread S19. The group should also state its uncertainty: as S19-E2 showed, just 5 mm of shadow shifts the result by more than 12%.

</details>

### Exercise S23-E2 · Snails that had not mixed in

Calculate Group B’s estimate with Lincoln–Petersen and Chapman. Which assumption was broken, and in which direction is the estimate wrong?

<details>
<summary>Solution S23-E2</summary>

Lincoln–Petersen: 40 × 40 / 20 = 80 snails. Chapman: 41 × 41 / 21 − 1 ≈ 79.0, so 79 snails. The arithmetic is right, but the even-mixing assumption was broken. After 10 minutes the marked snails were still near where they were released, so the second catch in the same spot found too many marked snails. A k that is too large makes N too small. Wait a night or two and catch across the whole bed. Reread S20.

</details>

### Exercise S23-E3 · A source that is not a point

Calculate E × d² for Group C’s three readings. Why do the readings not follow the law, and how should the group measure again?

<details>
<summary>Solution S23-E3</summary>

The three products are 900 × 0.30² = 81, 420 × 0.60² ≈ 151 and 160 × 1.20² ≈ 230 lx·m². The products rise steeply, so the illuminance falls more slowly than 1/d². The law holds only for a point source. The panel is 60 cm wide, so by the one-fifth rule the group must measure from about 3 m or more. Up close, the sensor receives light from the whole broad panel, so the illuminance falls more slowly as it moves back. The correct conclusion is: “Between 0.3 and 1.2 m, the panel does not behave like a point source.” Measure again from 3 m or more, or use a small bulb as in S22. Following S10, repeat each distance a few times as well.

</details>
