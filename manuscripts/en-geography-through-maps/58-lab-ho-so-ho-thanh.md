Lake Thanh is drying up. The district wants to add a clinic on its shore and print a new map for the communes. The file sent to you holds water data, the coordinates of the measuring stations, a road, and a map not yet coloured. This capstone reuses the Aral Sea of G54, Null Island of G55, Point Nemo of G56 and the four colours of G57. The lake and the data are invented. [Aral Sea, English Wikipedia](https://en.wikipedia.org/wiki/Aral_Sea)

## The file

*Water.* In 1990: area 50 km², volume 0.40 km³, salinity 2 g per litre. This year: area 30 km², salinity 5 g per litre; nobody has measured the volume. No river flows out of the lake.

*Stations* (latitude, longitude): A 12.41, 108.10. B 12.45, 108.14. C 0, 0. D 108.12, 12.43.

*Road.* The lakeside road is 24 km long, from km 0 to km 24. There are clinics at km 2 and km 16. Houses stand all along it.

*Map.* Seven communes form a ring round the lake, each bordering the lake and the two communes beside it.

## Check first, calculate afterwards

A correct calculation on faulty data gives a very neat wrong answer. So mend the table of coordinates before calculating anything that uses it.

### Exercise G58-E1 · Water and coordinates

Estimate this year's volume from the salinity, and state your assumption. Calculate the average depth in both years. What kind of error do C and D have? Which can be mended?

<details>
<summary>Solution G58-E1</summary>

If the amount of salt has not changed: 0.40 × 2 / 5 = 0.16 km³. That may be wrong if salt has settled on the bottom or irrigation water has brought more in.

Depth: 0.40 / 50 = 0.008 km = 8 m; 0.16 / 30 ≈ 0.0053 km = 5.3 m. The area has fallen by 40% but the volume by 60%: satellite pictures alone would underestimate the loss of water.

D has its numbers swapped, since a latitude of 108 is impossible; put back, it is 12.43, 108.12, midway between A and B and very plausible. Still, ask whoever measured it. C is an empty cell turned into zeros: do *not* mend it by guessing. Leave it empty and look for the original notebook.

</details>

### Exercise G58-E2 · The third clinic

At which km is a house now farthest from a clinic? Where should the new clinic go to make the greatest distance as small as possible? What else must you ask besides distance?

<details>
<summary>Solution G58-E2</summary>

Check three places: km 0 is 2 km away; midway between the clinics, km 9, is 7 km away; km 24 is 8 km away. The farthest is km 24. The end of a road is easily forgotten, because we tend to look only for midpoints.

Put the new one anywhere from km 17 to km 24: the end is then no more than 7 km away, but km 9 is still at 7 km. Put it at km 9, and km 24 is still at 8 km. So one clinic cannot bring the greatest distance below 7 km; every place from km 17 to km 24 achieves 7.

Since many answers tie, other criteria decide: how many people live where, whether the road floods, whether vehicles can get through. If people are concentrated around km 22, put it there.

</details>

### Exercise G58-E3 · The new map

What is the smallest number of colours for the lake and the seven communes? The district plans to draw the shoreline of 1990 because it is “prettier”. Write your advice, and suggest how to show both shores.

<details>
<summary>Solution G58-E3</summary>

Seven is odd: the ring needs three colours, and the lake makes four. Keep blue for the lake and choose three that people who are colour-blind can tell apart.

Advice: “The shoreline of 1990 is no longer right: the lake has lost 40% of its area. Readers might look for a landing stage where there is now mud. We suggest drawing today's shore with a solid line and that of 1990 with a dashed line, with the year beside each. Hatch the area between, with the caption ‘land exposed since 1990’. Station C has no coordinates yet, so list it in the table and do not plot it.”

A dashed line does not spoil the map. It shows people what is happening and gives them a reason to ask: where has the water gone?

</details>
