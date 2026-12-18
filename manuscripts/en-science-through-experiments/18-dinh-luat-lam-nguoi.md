A cup of hot coffee left on the table cools down, quickly at first and then more slowly. Newton’s law of cooling describes this approximately: the rate of cooling is proportional to the temperature difference between the object and its surroundings. This chapter uses two readings to find the cooling constant, predicts later temperatures and checks the prediction. Take care when working with hot liquids. [Newton’s law of cooling, English Wikipedia](https://en.wikipedia.org/wiki/Newton%27s_law_of_cooling)

## From two readings to a constant

According to the model, T(t) = T_room + (T₀ − T_room) × e^(−k t). The room is at 25 °C and the coffee starts at 90 °C, a difference of 65 °C. After 10 minutes it reads 70 °C, a difference of 45 °C. From 45 = 65 × e^(−10k), k = ln(65/45) / 10 ≈ 0.0368 per minute.

## Prediction and check

After 20 minutes, the model predicts T = 25 + 65 × e^(−0.0368 × 20) ≈ 56 °C. The time for the coffee to reach 50 °C, a difference of 25 °C, is ln(65/25) / 0.0368 ≈ 26 minutes. Measure again at 20 and 26 minutes to check. The model is only approximate: a lid, a draught, stirring or evaporation all change how fast it cools.

### Exercise S18-E1 · After half an hour

According to the model, about what temperature is the coffee after 30 minutes?

<details>
<summary>Solution S18-E1</summary>

T = 25 + 65 × e^(−0.0368 × 30) ≈ 25 + 21.6 ≈ 46.6 °C. Every 10 minutes, the remaining temperature difference falls to about 45/65 ≈ 69% of what it was.

</details>

### Exercise S18-E2 · Never quite cool

According to the model, does the coffee ever reach exactly 25 °C?

<details>
<summary>Solution S18-E2</summary>

Mathematically, the temperature difference keeps shrinking but never reaches zero. In practice, after a while the difference is smaller than the thermometer can measure, so we treat the coffee as having reached room temperature.

</details>

### Exercise S18-E3 · A reading that misses the model

At 20 minutes, the thermometer reads 60 °C instead of 56 °C. Give two causes.

<details>
<summary>Solution S18-E3</summary>

The cup may have been covered or moved out of a draught after 10 minutes, slowing the cooling. The thermometer may have been placed at a different point in the cup, where the liquid is warmer. Record the measuring conditions and keep them the same throughout the experiment.

</details>
