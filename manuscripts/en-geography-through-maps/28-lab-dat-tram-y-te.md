This capstone chooses a site for a new clinic in a coastal district. The district and the data are invented. It reuses tides from G24, the air quality index from G25, time in place of distance from G26 and road networks from G27. There is no perfect answer: each criterion may choose a different place, and you have to say which you put first. [Network measures, The Geography of Transport Systems](https://transportgeography.org/contents/methods/graph-theory-measures-indices/)

## The district file

The district has five mainland communes, numbered 1 to 5, joined by five roads: 1–2 is 10 km, 2–3 is 8 km, 3–4 is 12 km, 4–1 is 15 km and 3–5 is 6 km. In the rainy season road 2–3 often floods.

Shortest distances between communes when all roads are open, in km:

| From / to | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 10 | 18 | 15 | 24 |
| 2 | 10 | 0 | 8 | 20 | 14 |
| 3 | 18 | 8 | 0 | 12 | 6 |
| 4 | 15 | 20 | 12 | 0 | 18 |
| 5 | 24 | 14 | 6 | 18 | 0 |

Offshore there is a small island. The medical boat can dock there only when the tide is 1.5 m or higher. On the day of the survey, low water was 0.5 m at 7:00, high water 2.9 m at 13:00 and the next low water 0.5 m at 19:00.

Commune 3 has two plots of land. Plot P, beside the highway, measured 60 µg/m³ of PM2.5. Plot Q, 800 m from the road, measured 20 µg/m³. Each was measured on one day only.

## Which criterion?

“Close to people” can mean two things. The first makes the total distance from all communes as small as possible, which is good for the majority. The second makes the longest distance as small as possible, so that no commune is left too far away. The two do not always choose the same place. The table also treats each commune as a single point with the same population, so in a real study you would have to weight by population.

### Exercise G28-E1 · When to sail

Use the rule of twelfths to find when the boat can dock at the island. If each visit needs 5 hours on the island, can the boat leave on the same tide?

<details>
<summary>Solution G28-E1</summary>

The range is 2.4 m, so one twelfth is 0.2 m. Levels: 0.5 at 7:00; 0.7 at 8:00; 1.1 at 9:00; 1.7 at 10:00; 2.3 at 11:00; 2.7 at 12:00; 2.9 m at 13:00. The level 1.5 m falls between 9:00 and 10:00: (1.5 − 1.1) / 0.6 ≈ 0.67 of an hour, so about 9:40. The fall is symmetrical, so the boat can still leave until about 16:20. The window is 6 hours 40 minutes, enough for a 5-hour visit if the boat arrives early.

Leave a safety margin, for example by planning only from 10:00 to 16:00, because the rule is approximate. A real trip must use the official tide table. Reread G24.

</details>

### Exercise G28-E2 · Which commune?

For each commune, calculate the total distance from the others and the longest distance. Choose the site. Then suppose road 2–3 is flooded: which is better, commune 3 or commune 4?

<details>
<summary>Solution G28-E2</summary>

Total and longest distance, in km: commune 1, 67 and 24; commune 2, 52 and 20; commune 3, 44 and 18; commune 4, 65 and 20; commune 5, 62 and 24. Commune 3 is best on both criteria.

Without road 2–3, the way from commune 3 to commune 1 is 3–4–1, 27 km, and to commune 2 it is 37 km. Commune 3's total is 27 + 37 + 12 + 6 = 82, and its longest distance 37. From commune 4 it is 15 to commune 1, 25 to commune 2, 12 to commune 3 and 18 to commune 5, a total of 70 and a longest distance of 25. So in the flood season commune 4 is better on both criteria.

You could put the clinic in commune 3 and raise road 2–3, or put it in commune 3 and open a rainy-season post in commune 1 or 2. The decision depends on how many days a year the road floods and on the cost. Reread G27.

</details>

### Exercise G28-E3 · Which plot?

Use the EPA table in G25 to calculate the AQI of the two plots. A classmate writes: “The AQI at P is more than twice that at Q, so there is more than twice the dust. Choose Q.” Check this and say what is still missing before a decision.

<details>
<summary>Solution G28-E3</summary>

P: 151 + 49 × (60 − 55.5) / 69.9 ≈ 154, unhealthy. Q: 51 + 49 × (20 − 9.1) / 26.3 ≈ 71, moderate. The AQI is about 2.2 times higher, but the concentration is 60 / 20 = 3 times higher. The AQI scale is uneven, so the number of times must be worked out from the concentration.

Choosing Q may be right, but the reasons are not yet enough. Each plot was measured on one day, when wind and traffic may have been unusual. Q is 800 m from the road: how much longer would an ambulance take, and does the access road flood? Suggestion: measure on more days in both seasons, and compare the time needed to reach each plot. Reread G25 and G26.

</details>
