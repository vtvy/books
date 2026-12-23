A seaside town wants to hold a festival on the day when the Sun sets exactly at the end of Main Street. The organisers have sent you the leaflet to read before it is printed. This capstone reuses the Manhattanhenge calculation from G63, Plus Codes from G64 and the three rulers for mountains from G65. The town and all the figures are invented. [Position of the Sun, English Wikipedia](https://en.wikipedia.org/wiki/Position_of_the_Sun) · [Open Location Code, English Wikipedia](https://en.wikipedia.org/wiki/Open_Location_Code)

## The draft leaflet

“*When:* on 18 May the Sun sets exactly at the end of Main Street! *Where:* meet at code 6HJP+C6. *Watch from:* Wind Hill, 300 m high. Sadly, Stone Hill in the north is 900 m high and so farther from the centre of the Earth than ours.”

## The file

- The town is at latitude 12° North. Main Street was measured with a compass, which read 290°. The margin of the map says: the compass needle here points 10° *west* of true north.
- The formula: sin δ = cos φ × cos A. cos 12° ≈ 0.978.

| δ | Going up | Coming down |
| ---: | --- | --- |
| 9.8° | 16 April | 26 August |
| 19.5° | 18 May | 25 July |

- The surveyor's note: the full code of the meeting point is 794F6HJM+C6.
- Sea level at latitude 12° is about 6,377.2 km from the centre of the Earth. Stone Hill is at latitude 17° North, where sea level is about 6,376.3 km from the centre.

### Exercise G66-E1 · Which day is right?

When the compass needle points west of true north, is the reading larger or smaller than the true azimuth? Find the true azimuth of the street, calculate δ and choose the day. Where did the organisers go wrong, and by how many days?

<details>
<summary>Solution G66-E1</summary>

The needle points 10° to the left of true north, so every angle read from it is 10° too large. True azimuth: 290 − 10 = 280°.

cos 280° ≈ 0.174. sin δ ≈ 0.978 × 0.174 ≈ 0.170, so δ ≈ 9.8°. The days: about 16 April and 26 August.

The organisers forgot to correct for magnetic declination: with 290°, sin δ ≈ 0.335 and δ ≈ 19.5°, which gives 18 May. That is a month late. Visitors would see the Sun go down well to the north, behind a row of houses.

Before printing, go out on a few evenings around 16 April and look. One observation tests the compass, the formula and the houses at the end of the street all at once. Remember not to look straight at the Sun. Reread G63.

</details>

### Exercise G66-E2 · The code on the leaflet

Compare the code on the leaflet with the surveyor’s note. Which character of the full code is wrong? Does it give latitude or longitude? P comes just after M in the list of characters: how far astray will visitors go, and in which direction? What else is missing?

<details>
<summary>Solution G66-E2</summary>

The full code 794F6HJ**M**+C6 has become 794F6HJ**P**+C6. The eighth character is wrong. Characters in even places give longitude, so visitors are sent one step of 0.0025° to the east. At this latitude: 0.0025 × 111.3 × 0.978 ≈ 0.272 km, about 270 m.

Close enough for nobody to suspect, far enough to stand in the wrong street.

The name of the place is missing. 6HJM+C6 is only a short code, and many places in the world have exactly the same one. Write “6HJM+C6, town of …”, or the full code. Add a landmark that can be seen, such as “in front of the fish market gate”. Reread G64.

</details>

### Exercise G66-E3 · Which hill is farther from the centre?

Check the last sentence of the leaflet. Which hill is higher above the sea, which is farther from the centre of the Earth, and by how much? Does standing on Wind Hill, 300 m above the street, change the day on which the Sun is in line? Rewrite the whole leaflet in four sentences.

<details>
<summary>Solution G66-E3</summary>

Above the sea: Stone Hill, by 600 m. From the centre: Wind Hill 6,377.2 + 0.3 = 6,377.5 km; Stone Hill 6,376.3 + 0.9 = 6,377.2 km. Wind Hill is farther from the centre by about 0.3 km. The leaflet has it the wrong way round.

From the hill the sea horizon lies a little lower, so the Sun sets later and a little farther north, by less than a degree. More important: on the hill you are no longer in the middle of the street. To see the Sun between the two rows of houses you must stand on the line of the street, at a safe place on the pavement.

A sample: “Around 16 April the Sun sets exactly at the end of Main Street. Meet in front of the fish market gate, code 794F6HJM+C6. Please stay on the pavement and do not look straight at the Sun. If it is cloudy, there is another chance around 26 August.”

Leave the hills out altogether: even when correct, they help nobody to get there. Reread G65.

</details>
