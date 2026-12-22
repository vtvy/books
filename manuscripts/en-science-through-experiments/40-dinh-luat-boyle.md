Block the end of a syringe without a needle and push the plunger: the further you push, the harder it gets. Let go and the plunger springs back. The gas inside, squeezed into a smaller space, pushes harder. In 1662 Robert Boyle published the rule for that push. This chapter tests it with invented measurements and finds a volume hidden in the apparatus. [Boyle's law, English Wikipedia](https://en.wikipedia.org/wiki/Boyle%27s_law)

## Pressure times volume

When temperature and the amount of gas stay the same, absolute pressure is inversely proportional to volume:

P × V = constant

“Absolute” means including the pressure of the atmosphere, about 101 kPa. Many gauges, such as those on tyre pumps, show only the part above atmospheric; add the rest before using the formula.

Join the syringe to a pressure sensor with a short flexible tube. Push step by step, wait half a minute for the gas to cool again and record:

| V on the syringe (ml) | P (kPa) | P × V |
| --- | --- | --- |
| 60 | 101 | 6,060 |
| 50 | 121 | 6,050 |
| 40 | 150 | 6,000 |
| 30 | 198 | 5,940 |
| 20 | 290 | 5,800 |

## Reading the deviation

The product P × V is almost constant: it falls by about 4% while the pressure nearly triples. But the deviation is not random. It falls steadily in one direction. Random error would jump up and down; a deviation with a direction has a cause.

Two possibilities: gas leaks out when squeezed, or there is a little extra gas in the tube and sensor that the scale does not count.

### Exercise S40-E1 · Predicting

Using the average product of the first two rows, predict the pressure at 25 ml. If you push quickly and do not wait for the gas to cool, will the reading be higher or lower?

<details>
<summary>Solution S40-E1</summary>

Average (6,060 + 6,050) / 2 = 6,055. P ≈ 6,055 / 25 ≈ 242 kPa. Because the product falls down the table, the real reading is probably a little lower.

A quick push warms the gas, so a reading taken at once is higher and then falls as the gas cools. The law holds only while the temperature stays the same.

</details>

### Exercise S40-E2 · The hidden volume

Let v be the volume of gas in the tube. Then it is P × (V + v) that is constant. Use the first and last rows to find v, then test it on the 40 ml row. How can you tell this from a leak?

<details>
<summary>Solution S40-E2</summary>

101 × (60 + v) = 290 × (20 + v). 6,060 + 101v = 5,800 + 290v, so 260 = 189v and v ≈ 1.4 ml. The constant: 101 × 61.4 ≈ 6,201. Test: 6,201 / 41.4 ≈ 150 kPa, which matches the table.

To rule out a leak, pull the plunger back to 60 ml. If the pressure returns to exactly 101 kPa, no gas was lost. If it is lower, gas has leaked. You can also measure v directly: fill the tube with water and pour it into a measuring cylinder.

</details>

### Exercise S40-E3 · Why must divers never hold their breath on the way up?

Every 10 m of water adds about 1 atm of pressure (S27). A diver fills their lungs with 6 litres from a tank at a depth of 10 m, then holds their breath and rises. How many litres will the gas try to occupy at the surface? Which stretch is more dangerous: from 30 m to 20 m, or from 10 m to the surface?

<details>
<summary>Solution S40-E3</summary>

At 10 m the absolute pressure is 2 atm; at the surface 1 atm. 2 × 6 / 1 = 12 litres, twice as much. Lungs cannot stretch that far and may tear. That is why scuba divers are always taught to keep breathing and never to hold their breath.

From 30 m to 20 m the pressure goes from 4 to 3 atm and the volume grows 4 / 3 ≈ 1.33 times. From 10 m to the surface: 2 times. The last stretch near the surface is more dangerous although both are 10 m. This is a calculation for understanding, not a diving guide; diving must be learned from a certified instructor.

</details>
