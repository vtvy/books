Where do people who live between two cities go shopping? In 1931 William J. Reilly proposed a rule borrowed from the law of gravity: the larger a city, the stronger its pull; the further away, the weaker, falling with the square of the distance. This chapter calculates the boundary between two trade areas, puts it on a map and looks at what the rule leaves out. The cities in the chapter are invented. [Reilly's law of retail gravitation, English Wikipedia](https://en.wikipedia.org/wiki/Reilly%27s_law_of_retail_gravitation)

## The breaking point

Let P be the population of each city and d the distance to it. At the boundary the two pulls are equal: P_A / d_A² = P_B / d_B². It follows that d_A / d_B = √(P_A / P_B). If the cities are D apart, then:

d_A = D / (1 + √(P_B / P_A))

City A has 900,000 people, city B has 100,000, and they are 80 km apart. The ratio of populations is 9 and its square root is 3, so d_A is 3 times d_B. The boundary is 60 km from A and 20 km from B. A has 9 times the people, but its share of the road between them is only 3 times as long, because distance is squared.

## From a number to a map

On a 1:500,000 map, 60 km is 12 cm. Mark that point on the line from A to B, then do the same with neighbouring cities. Joining the boundary points around A gives a rough picture of its trade area.

The rule assumes flat land with no rivers, mountains or motorways, and shoppers who care only about size and distance. In reality people think in travel time, not straight lines. A single ferry crossing can move the boundary by tens of kilometres. Online shopping also makes distance matter less for many goods. So treat the result as a hypothesis to test by asking residents, not as a real border.

### Exercise G26-E1 · Two towns

Town A has 400,000 people, town B has 100,000, and they are 60 km apart. Find the boundary point. How far from A is it on a 1:300,000 map?

<details>
<summary>Solution G26-E1</summary>

√(100,000 / 400,000) = 0.5, so d_A = 60 / 1.5 = 40 km and d_B = 20 km. Check: 400,000 / 40² = 250 and 100,000 / 20² = 250, equal. On a 1:300,000 map 1 cm stands for 3 km, so 40 km is about 13.3 cm.

</details>

### Exercise G26-E2 · Time instead of distance

Take the same two towns. From any point on the road between them, you can drive towards A at 80 km/h but towards B at only 40 km/h. Use time instead of distance in the rule. Where is the new boundary?

<details>
<summary>Solution G26-E2</summary>

The time to A must be √4 = 2 times the time to B. Let x be the distance to A: x / 80 = 2 × (60 − x) / 40. So x = 4 × (60 − x), giving x = 48 km. The boundary moves out from 40 km to 48 km, and A's trade area grows by 8 km. The populations have not changed. A better road has made A “closer”.

</details>

### Exercise G26-E3 · Flows of people

The gravity model estimates travel between two places as proportional to P₁ × P₂ / d². From A (400,000 people) it is 60 km to B (100,000) and 25 km to C (50,000). Which flow is larger, and by how many times? A real survey finds that the A–B flow is larger. Suggest two possible reasons.

<details>
<summary>Solution G26-E3</summary>

Leave out P_A, which is common to both: A–B is proportional to 100,000 / 60² ≈ 27.8 and A–C to 50,000 / 25² = 80. The model predicts that the A–C flow is about 2.9 times larger. The survey may disagree because B has something that population does not show, such as a university, a large hospital or an industrial zone; or because mountains or a river make the road to C slow. The places where a model fails are often the ones most worth studying.

</details>
