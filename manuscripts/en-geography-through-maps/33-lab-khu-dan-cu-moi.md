This capstone comments on a plan for new housing by a river. A commune will grow from 1,000 to 2,000 people and has to choose a site, reconsider where to put its school and see whether there is enough water. The commune and the data are invented. It reuses G29, G30, G31 and G32. [100-year flood, English Wikipedia](https://en.wikipedia.org/wiki/100-year_flood)

## The project file

*Two sites.* Site X is beside the river, below the level of the fifty-year flood (a 2% chance of flooding each year). Site Y is further from the river, with a 0.5% chance each year. The person selling site X says: “The big flood was only three years ago, so the next one must be nearly fifty years away.”

*Population.* On a square grid in km, the commune has three hamlets: hamlet 1 at (0, 0) with 300 people, hamlet 2 at (6, 0) with 500 and hamlet 3 at (3, 6) with 200. Site Y, at (9, 3), will receive 1,000 people from elsewhere.

*Water.* The commune has 2.4 million m³ of water a year, 25% of which arrives in the 6 months of the dry season.

*Temperature.* At 2 a.m. the station in the town, at an altitude of 5 m, reads 28.4 °C; the station on the hill, at 205 m, reads 25.2 °C. The advertisement says: “It is 3.2 °C cooler here than in town because there is no concrete.”

## Reading the file with three questions

How many years does this figure cover? How many people? And where was it measured? Most of the mistakes in the file come from taking a correct figure and applying it to a different period, population or place.

### Exercise G33-E1 · Choosing the site

Calculate the chance that each site is flooded at least once in 25 years. Answer the seller of site X.

<details>
<summary>Solution G33-E1</summary>

Site X: 1 − 0.98²⁵ ≈ 40%. Site Y: 1 − 0.995²⁵ ≈ 12%. Site Y is much safer, but not free of risk.

Answer to the seller: the chance next year is still about 2%, even though there was a flood three years ago. “Fifty-year” is a way of stating a probability, not the gap between two floods. Ask also how many years of data the figure of 2% was estimated from. Reread G31.

</details>

### Exercise G33-E2 · The new centre

Calculate the centre of population before and after site Y has 1,000 people. How far does it move? Can we say that the people of the three hamlets are moving east? Should the school be built exactly at the new centre?

<details>
<summary>Solution G33-E2</summary>

Before: x = (0 + 3,000 + 600) / 1,000 = 3.6; y = (0 + 0 + 1,200) / 1,000 = 1.2. After: x = (3,600 + 9,000) / 2,000 = 6.3; y = (1,200 + 3,000) / 2,000 = 2.1. The centre moves 2.7 km east and 0.9 km north, about 2.8 km.

Nobody in the three hamlets moved house; the centre moved because new people arrived. Nor is the centre necessarily a good place for the school: it does not make the total distance smallest, and it may lie in the middle of a field with no road. Use it as a starting point, then compare a few real sites by travelling distance. Reread G30.

</details>

### Exercise G33-E3 · Water and cool air

Calculate the water per person per year before and after the project, then the water per person per month in the dry season after it. Compare with the Falkenmark thresholds. Then check the advertisement's claim about temperature.

<details>
<summary>Solution G33-E3</summary>

Before: 2.4 million / 1,000 = 2,400 m³. After: 2.4 million / 2,000 = 1,200 m³, which is water stress, from 1,000 to under 1,700. Dry season: 1,200 × 0.25 / 6 = 50 m³ a month, against about 142 m³ if the threshold of 1,700 is spread evenly. The project needs a reservoir or another source before more people arrive. The threshold includes irrigation, so ask what the commune uses its water for.

Temperature: the hill station is 200 m higher, so altitude alone makes it about 1.3 °C cooler. Adjusted to the same altitude it reads 26.5 °C, and the town is about 1.9 °C warmer, not 3.2 °C. When 1,000 people arrive with houses and asphalt roads, part of that difference will disappear too. One night's reading is not enough for an advertisement. Reread G29 and G32.

</details>
