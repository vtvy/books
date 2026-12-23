On a few days each year New Yorkers crowd the crossings and look west. The Sun goes down exactly between two rows of buildings, at the end of the street, as if in a gunsight. People call it *Manhattanhenge*. Nobody built the city to greet the Sun. All it takes is a straight street and an azimuth. This chapter works out the day for a real city, and then for your own street. [Manhattanhenge, English Wikipedia](https://en.wikipedia.org/wiki/Manhattanhenge) · [Position of the Sun, English Wikipedia](https://en.wikipedia.org/wiki/Position_of_the_Sun)

## The Sun does not set due west

Only around the two equinoxes does the Sun set close to due west, at azimuth 270°. In the northern summer it sets north of west, in winter south of west. Let φ be the latitude, δ the declination of the Sun on that day and A the azimuth at sunset. With a flat horizon and no refraction:

sin δ = cos φ × cos A

Under the plan of 1811 the cross streets of Manhattan are turned 29° from true east–west. The end of the street is therefore at azimuth 270 + 29 = 299°. With φ = 40.75°: cos 299° ≈ 0.485, sin δ ≈ 0.758 × 0.485 ≈ 0.367, and δ ≈ 21.5°.

## Two days, not one

The declination rises to 23.44° at the summer solstice and then falls. It passes 21.5° twice: around 28 May and around 13 July. The two days lie almost evenly on either side of the solstice. The source above gives these same two dates.

An approximate table for the exercises:

| δ | Going up | Coming down |
| ---: | --- | --- |
| 21.5° | 28 May | 14 July |
| 15.2° | 2 May | 10 August |
| 14.4° | 29 April | 13 August |

Safety: never look straight at the Sun, nor at the Sun through binoculars or a camera viewfinder, and do not stand in the road.

### Exercise G63-E1 · A street in a small town

An invented town at 16° North has a straight street pointing to azimuth 285°. Calculate δ and the two days on which the Sun sets at its end. What about another street pointing to 300°?

<details>
<summary>Solution G63-E1</summary>

cos 285° ≈ 0.259 and cos 16° ≈ 0.961. sin δ ≈ 0.249, so δ ≈ 14.4°. From the table: about 29 April and 13 August.

The 300° street: sin δ = 0.961 × 0.5 ≈ 0.481, so δ ≈ 28.7°. The Sun never goes beyond 23.44°, so that street never has such a day.

The limit at 16° North: cos A = sin 23.44° / cos 16° ≈ 0.414, so A runs from about 245.6° to 294.4°. In New York the northern limit is about 301.7°, so 299° only just fits. The farther from the equator, the farther from due west the Sun can set.

</details>

### Exercise G63-E2 · The other end of the street

Where does the other end of the 285° street point? When does the Sun *rise* exactly at that end? Why do the sunrise days in Manhattan fall in winter, around 5 December and 8 January?

<details>
<summary>Solution G63-E2</summary>

The other end: 285 − 180 = 105°. cos 105° ≈ −0.259, so sin δ ≈ −0.249 and δ ≈ −14.4°. The Sun has that declination around 28 October and 11 February.

Because the street is straight, its two ends are 180° apart and the cosine changes sign. A street that meets the setting Sun in summer meets the rising Sun in winter. In Manhattan, 299 − 180 = 119°, which goes with δ ≈ −21.5°. The two sunrise days lie on either side of the winter solstice, just as the sunset days lie on either side of the summer one.

</details>

### Exercise G63-E3 · A hill at the end of the street

The 285° street ends not at the sea but at hills that rise 3° above the horizon. The Sun must then be seen at a height of 3° and still at azimuth 285°, and the calculation gives δ ≈ 15.2°. How do the two days change? Compare what the source records for Manhattan: in 2023 the full disc was seen just above the horizon on 30 May and 12 July, and half the disc on 29 May and 13 July. Name two more things that the formula leaves out.

<details>
<summary>Solution G63-E3</summary>

From the table: about 2 May instead of 29 April, and 10 August instead of 13 August. Both days move about three days closer to the solstice.

The reason: in the northern hemisphere the Sun goes down on a slant towards the right. While it is still 3° up, it has not finished moving north, so we must wait for a day with a larger declination. Manhattan shows the same kind of shift: to see the full disc, with the Sun a little higher, the day also moves about one day closer to the solstice.

The formula also leaves out these: air bends light, so that near the horizon the Sun appears about half a degree higher than it is; and the Sun is not a point but about half a degree wide. Besides, a real street may not be perfectly straight, and an azimuth taken with a compass must be corrected for magnetic declination, as in G17. An error of 1° is an error of about three days. So write “about” before each date, and go out to check a few days early.

</details>
