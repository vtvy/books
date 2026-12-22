There is an “island” that turns up in a great many map datasets: photographs taken in Hanoi, restaurants in Paris and running routes in Brazil all lie on it. It is at latitude 0, longitude 0, in the Gulf of Guinea, where the sea is nearly 5 km deep. There is no island. Null Island is where lost coordinates wash up. This chapter uses it to learn how to find errors in map data. The list in the exercises is invented. [Null Island, English Wikipedia](https://en.wikipedia.org/wiki/Null_Island)

## A useful joke

In computing “null” means *no data*. But many programs turn an empty cell into the number 0. So “we don't know where” becomes “at 0°, 0°”, which is a real place. In about 2010 the Natural Earth dataset added an island of one square metre at that point, to help mapmakers notice errors.

Something real did once float there: a weather buoy called Soul, 3.8 m high, moved away in 2021.

## Errors leave traces

Each kind of error pushes a point to a place of its own. Hanoi is at about 21.0° north, 105.8° east.

| Error | Coordinates recorded | Where the point lands |
| --- | --- | --- |
| Empty cell becomes 0 | 0, 0 | Null Island |
| Longitude forgotten | 21.0, 0 | the Sahara |
| Wrong sign for longitude | 21.0, −105.8 | near the west coast of Mexico |
| The two swapped | 105.8, 21.0 | nowhere at all |

### Exercise G55-E1 · Why is swapping easy to see?

Why is (105.8, 21.0) certainly wrong? If you swapped the coordinates of Paris, (48.9, 2.4), would a computer complain? Draw out a rule.

<details>
<summary>Solution G55-E1</summary>

Latitude runs only from −90 to 90, so 105.8 is impossible. Paris swapped gives (2.4, 48.9): both numbers are valid, and the point falls in the Indian Ocean off Somalia. The computer says nothing.

The rule: checking “is the number valid?” catches only some errors. Check “is it plausible?” too: is the restaurant on land, in the right country? In mainland Vietnam latitude is about 8–24 and longitude about 102–110, so the two are hard to confuse.

</details>

### Exercise G55-E2 · One zero drags the average

The latitudes of five schools: 21.02, 21.04, 20.98, 21.00, 0. Calculate the average latitude with and without the 0. How many km is the wrong average from the right one, if a degree of latitude is about 111 km?

<details>
<summary>Solution G55-E2</summary>

With it: 84.04 / 5 = 16.81. Without: 84.04 / 4 = 21.01. They differ by 4.20 degrees ≈ 466 km: “the centre of Hanoi's schools” lands as far south as Huế and Đà Nẵng, if the longitude is still right.

The median does better: in order 0, 20.98, 21.00, 21.02, 21.04, the middle value is 21.00. But a median only hides the error and does not mend it. Plot the points before calculating: the eye finds the stray at once.

</details>

### Exercise G55-E3 · Delete every 0, 0?

A classmate writes a command that deletes every row containing a 0. The data include ocean stations, schools and restaurants all over the world. What would be deleted by mistake? Write a better rule. And why do some people enter 0, 0 on purpose?

<details>
<summary>Solution G55-E3</summary>

Deleted by mistake: real places exactly on the equator or the prime meridian, and the Soul buoy before 2021.

The rule: if *both* are 0, mark the row “to check” and do not delete it; if one is 0, check whether it fits the address. Keep the original and record every change. Best of all, mend it at the source: allow empty cells, and leave a cell empty when you do not know. “Unknown” is a correct answer; 0 is not.

Some users of running apps enter 0, 0 to hide where they live. So an “error” may be a choice that protects privacy: do not try to work out their real address.

</details>
