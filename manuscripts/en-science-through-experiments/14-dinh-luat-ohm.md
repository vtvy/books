A simple LED circuit has a battery, a resistor and a lamp. The resistor limits the current so the LED is not damaged. Ohm’s law relates voltage U, current I and resistance R: U = I × R. This chapter calculates current, chooses a resistor and calculates the heat given off. Only practise with small batteries under 9 V. Never experiment with mains electricity. [Ohm’s law, English Wikipedia](https://en.wikipedia.org/wiki/Ohm%27s_law)

## Calculating current

A 4.5 V battery pack is connected to a 220 Ω resistor, with no LED. The current is I = U / R = 4.5 / 220 ≈ 0.0205 A, about 20.5 mA. If you add an LED that needs about 2.0 V to light, the voltage left across the resistor is 4.5 − 2.0 = 2.5 V. The current in the circuit is then 2.5 / 220 ≈ 11.4 mA. The LED must be connected the right way round to light.

## Heat given off

A resistor turns electrical energy into heat. The power is P = U × I. With 2.5 V and 11.4 mA, P ≈ 0.0285 W, about 28 mW. An ordinary resistor can handle 0.25 W, so there is plenty of margin. With a 22 Ω resistor instead, the current rises tenfold to about 114 mA, far more than many small LEDs can take, and the LED may fail.

### Exercise S14-E1 · Choosing a resistor

To get about 15 mA through the LED with a 4.5 V battery and an LED that needs 2.0 V, what resistance do you need?

<details>
<summary>Solution S14-E1</summary>

The voltage across the resistor is 2.5 V. R = 2.5 / 0.015 ≈ 167 Ω. Resistors come in standard values, so choose the nearest larger one, such as 180 Ω, so the current does not exceed the target.

</details>

### Exercise S14-E2 · Checking the power

With the 180 Ω resistor from E1, how much power does the resistor give off as heat?

<details>
<summary>Solution S14-E2</summary>

I = 2.5 / 180 ≈ 13.9 mA. P = 2.5 × 0.0139 ≈ 0.035 W, about 35 mW, far below 0.25 W.

</details>

### Exercise S14-E3 · The LED does not light

The circuit matches the calculation, but the LED does not light. Name three causes to check.

<details>
<summary>Solution S14-E3</summary>

The LED is connected the wrong way round. The battery is flat, giving less than the 2.0 V the LED needs. A loose connection has opened the circuit. Check each cause in turn, and use a multimeter if you have one.

</details>
