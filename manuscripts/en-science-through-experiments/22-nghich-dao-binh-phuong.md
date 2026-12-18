Stand twice as far from a lamp and the page does not get half as bright but about a quarter as bright. This is the inverse-square law: illuminance from a point source is inversely proportional to the square of the distance. This chapter measures the illuminance from a small LED bulb with a light meter app on a phone, checks the law and looks for reasons why the readings deviate. Do not look straight into the bulb at close range. [Inverse-square law, English Wikipedia](https://en.wikipedia.org/wiki/Inverse-square_law)

## Measuring in a dark room

Put the bulb at the end of a tape measure on a table, in a room with every other light off. Lay the phone face up, with the light sensor at the top edge of the screen facing the bulb. First, switch the bulb off and read the background: 4 lx. Switch the bulb on and measure at four distances from bulb to sensor: 1,924 lx at 0.25 m, 494 lx at 0.50 m, 129 lx at 1.00 m and 62 lx at 1.50 m. After subtracting the background, the illuminance from the bulb is 1,920, 490, 125 and 58 lx.

According to the law, E = I / d², so the product E × d² should stay constant. The four products are 1,920 × 0.25² = 120, then 122.5, 125 and 130.5 lx·m². They are close but grow with distance. One reason is light reflected from the walls and ceiling, which adds to the reading. That part hardly changes with distance, so it makes up a larger share when the bulb is far away.

## When is a bulb a point source?

The law is exact only for a point source. A practical rule says that when the source is smaller than one fifth of the distance to the measuring point, treating it as a point causes an error of less than 1%. The LED chip in the bulb is about 2 cm across, so any distance from 10 cm up is far enough. For a light panel 60 cm wide, you must measure from 3 m or more. A phone app is not precisely calibrated either. So this chapter compares ratios between readings and does not treat any single lux value as correct.

### Exercise S22-E1 · Predicting 2 m

Use the product E × d² at 1.00 m to predict what the phone will show 2.00 m from the bulb.

<details>
<summary>Solution S22-E1</summary>

I ≈ 125 lx·m². At 2.00 m, the illuminance from the bulb is 125 / 2.00² ≈ 31 lx. The phone also reads the 4 lx background, so it shows about 35 lx. Given the rising trend in the products, the real reading may be a little higher because of reflections.

</details>

### Exercise S22-E2 · The exponent from two points

If E is proportional to 1 / dᵖ, calculate p from the readings at 0.25 m and 1.00 m after subtracting the background. Recalculate p if you forget to subtract it.

<details>
<summary>Solution S22-E2</summary>

p = ln(E₁ / E₂) / ln(d₂ / d₁). With the background subtracted: p = ln(1,920 / 125) / ln 4 ≈ 2.732 / 1.386 ≈ 1.97, very close to 2. Without subtracting it: p = ln(1,924 / 129) / ln 4 ≈ 1.95. The background raises the distant readings, so the exponent comes out smaller. The brighter the background, the larger the effect.

</details>

### Exercise S22-E3 · A sensor set back inside the phone

The sensor sits about 1 cm behind the edge of the phone, but the group measured distances to the edge. Recalculate E × d² at 0.25 m and 1.00 m with the corrected distances. Where does this error matter most?

<details>
<summary>Solution S22-E3</summary>

The true distances are 0.26 m and 1.01 m. The new products are 1,920 × 0.26² ≈ 129.8 and 125 × 1.01² ≈ 127.5 lx·m². They are now closer, about 2 apart instead of 5. The same 1 cm is 4% of 0.25 m but only 1% of 1.00 m, and the error is squared, so a distance offset matters most close to the lamp.

</details>
