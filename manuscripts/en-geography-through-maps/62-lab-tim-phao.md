A wave-measuring buoy has broken its mooring and drifted away. The research station on island A has an old boat, a clock that keeps Greenwich time and a list of things that islanders have picked up. This capstone reuses ocean currents and beach finds from G59, the seven bridges from G60 and the longitude clock from G61. The islands and all the figures are invented. [Longitude, English Wikipedia](https://en.wikipedia.org/wiki/Longitude) · [Eulerian path, English Wikipedia](https://en.wikipedia.org/wiki/Eulerian_path)

## The station's file

*The boat's position.* The positioning device is broken. At local noon the Greenwich clock on board shows 7:00. The measured latitude is 20° South. The clock may be wrong by up to 1 minute.

*Routes between the four islands (km):*

| AB | BC | CD | DA | AC | BD |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 5 | 7 | 4 | 8 | 9 |

*Drift cards.* To learn about the current, the station released 1,200 wooden cards at a point 90 km from North Beach. The first washed up on North Beach after 10 days. Results so far:

| Beach | Cards found | Search effort (people × hours) |
| --- | ---: | ---: |
| North | 30 | 20 |
| South | 12 | 4 |

### Exercise G62-E1 · Where is the boat?

Calculate the longitude of the boat, ignoring the equation of time. How many kilometres does a clock error of 1 minute make at this latitude? Take 1° ≈ 111 km at the equator. Is ignoring the equation of time a small matter?

<details>
<summary>Solution G62-E1</summary>

Local noon comes 5 hours before noon at Greenwich, so the boat is to the east: 5 × 15 = 75° East.

An error of 1 minute is 0.25°. At 20° South a degree of longitude is 111 × cos 20° ≈ 104.3 km, so the error is about 26 km either way. The area to search is up to 52 km wide from west to east.

Ignoring the equation of time is not a small matter. Depending on the date, the real Sun can be up to about 16 minutes ahead of or behind the mean Sun. That is 4° of longitude, more than 400 km here. An exercise may leave it out; a sailor may not, and must look it up for the date. Reread G61.

</details>

### Exercise G62-E2 · Patrolling six routes

The boat wants to travel along every route at least once to look for the buoy. Can it use each route exactly once? If it starts and ends at A, what is the shortest distance? If one route may be left out, starting at A and ending at C, which should it be?

<details>
<summary>Solution G62-E2</summary>

Every island has three routes. All four are odd, and at most two may be. It cannot be done.

The six routes add up to 39 km. To return to A, every island must be even, so some routes have to be repeated, joining the four islands in two pairs:

| Pairs | Extra distance |
| --- | ---: |
| AB and CD | 6 + 7 = 13 km |
| AC and BD | 8 + 9 = 17 km |
| DA and BC | 4 + 5 = 9 km |

Choose DA and BC: 39 + 9 = 48 km. One tour is A–B–C–B–D–C–A–D–A. No detour here is shorter than the direct route, so nothing more needs checking.

To go from A to C, only A and C may be odd, so leave out BD, which joins the other two. That leaves 30 km, for example A–B–C–D–A–C. Luckily BD is also the longest route; but if the buoy is likely to be there, this is a poor choice. Counting tells you whether a tour is possible, not where to look. Reread G60.

</details>

### Exercise G62-E3 · Which beach has more cards?

Calculate the average speed of the first card in m/s. Calculate the share of cards found. The head of the station writes: “The current brings more things to North Beach, so look for the buoy there.” Do the figures support this? Write a proposal in three sentences.

<details>
<summary>Solution G62-E3</summary>

90 km / 10 days = 9 km a day ≈ 0.10 m/s. This is the lowest reasonable figure for that card: it may have taken a winding path, and may have lain on the beach before anyone saw it.

42 / 1,200 = 3.5% have been found. Nobody knows where the other 96% and more are.

North Beach: 30 / 20 = 1.5 cards per person-hour. South Beach: 12 / 4 = 3 cards per person-hour. North Beach has more cards because more people searched there. For the same effort, South Beach gave twice as many. But four person-hours is little, and the easiest cards are usually picked up first, so the opposite conclusion is not certain either.

Proposal: “This week, give each beach the same number of people and hours, and record the searches that find nothing. Let the boat patrol the routes in the meantime. Remember that a buoy stands high and catches more wind than a wooden card, so it may drift in another direction.” Reread G59.

</details>
