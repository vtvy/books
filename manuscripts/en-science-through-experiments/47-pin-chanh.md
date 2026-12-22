Push a piece of zinc and a piece of copper into a lemon, connect a meter, and it reads nearly 0.9 volts. So could two lemons light a torch bulb? No. This chapter asks why there can be enough volts and still no light, and where the electricity really comes from. The measurements are invented, of the same size as those in the source. [Lemon battery, English Wikipedia](https://en.wikipedia.org/wiki/Lemon_battery)

## Three parts of a battery

*Zinc*, such as a galvanised nail: it slowly dissolves and gives up electrons. *Copper*: where the electrons arrive through the wire. *Lemon juice*: the electrolyte, which lets ions move between the two metals.

The two pieces must not touch inside the lemon. Throw the lemon away afterwards: it contains dissolved zinc and must not be eaten.

## Volts are not everything

A lemon resists current strongly. We treat a battery as an ideal source in series with an *internal resistance*. With nothing connected, the meter sees the full voltage. With a device connected, part of the voltage is lost inside the lemon.

Measured: open, 0.90 V. With a 1,000 Ω resistor connected, 0.50 V.

### Exercise S47-E1 · Internal resistance

Calculate the current through the 1,000 Ω resistor and the internal resistance of the lemon. What is the largest current it can give? Why does a torch bulb that needs 200 mA not light?

<details>
<summary>Solution S47-E1</summary>

I = 0.50 / 1,000 = 0.00050 A = 0.50 mA. Voltage lost inside: 0.90 − 0.50 = 0.40 V, so the internal resistance is 0.40 / 0.00050 = 800 Ω.

The largest current, when short-circuited: 0.90 / 800 ≈ 1.1 mA. The bulb needs nearly 180 times as much. A few more lemons in series do not help: the voltage rises, but so does the internal resistance.

</details>

### Exercise S47-E2 · Three lemons and an LED

A red LED needs about 1.8 V. Connect three such lemons in series. Estimate the current through the LED. To make it brighter, should you add lemons or use larger pieces of metal?

<details>
<summary>Solution S47-E2</summary>

Three lemons: 2.70 V and 2,400 Ω. The LED holds about 1.8 V, leaving 0.9 V across the internal resistance: I ≈ 0.9 / 2,400 ≈ 0.38 mA. It glows dimly and must be viewed in the dark. Connected the wrong way round it does not light.

Larger pieces of metal, set closer together, lower the internal resistance and raise the current. Adding a second group of three in parallel also raises it. Two lemons in series give just 1.8 V when open, so there is hardly any current.

</details>

### Exercise S47-E3 · Does the electricity come from the lemon?

A classmate says: “A lemon contains electricity.” Suggest two tests. Then calculate the zinc dissolved if 0.50 mA flows for an hour (each coulomb takes about 0.34 mg of zinc).

<details>
<summary>Solution S47-E3</summary>

Test one: push *two pieces of copper* into the lemon. The meter reads almost 0. The lemon is the same, yet there is no electricity. Test two: replace the lemon with paper soaked in salt water, keeping the zinc and copper. There is still a voltage. So we need two different metals and an electrolyte, not a lemon in particular.

Charge: 0.00050 × 3,600 = 1.8 C. Zinc: 1.8 × 0.34 ≈ 0.6 mg. The energy comes from the reaction of the zinc. A school balance cannot measure 0.6 mg, so it would take a very long time to notice. Zinc also dissolves in acid by itself without giving a current, so the true loss may be larger.

</details>
