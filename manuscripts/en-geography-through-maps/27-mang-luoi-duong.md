Two districts have the same total length of road, but in one of them a single broken bridge would cut off several communes. The difference is in how the roads connect. This chapter turns a road map into points and links, calculates three simple indices and uses them to decide where a new road would help most. The districts are invented. [Network measures, The Geography of Transport Systems](https://transportgeography.org/contents/methods/graph-theory-measures-indices/)

## From a map to a network

Each commune is a node and each road directly joining two communes is an edge. Let v be the number of nodes and e the number of edges. The beta index is β = e / v, the average number of edges per node. The gamma index is γ = e / (3 × (v − 2)), the edges that exist compared with the maximum in a planar network, one where roads do not cross except at nodes.

East District has 6 communes and 5 roads: the Centre is joined to the other five like the hub of a wheel. β = 5 / 6 ≈ 0.83 and γ = 5 / 12 ≈ 42%. This network joins every commune with as few roads as possible, but it has no way round. If any road fails, one commune is cut off.

West District also has 6 communes, but its 6 roads form a ring. β = 1.00 and γ = 6 / 12 = 50%. If any one road fails, every commune can still be reached, though by a longer route. With just one more road than East District, the network can survive one failure.

## Detours and the limits of the indices

The detour index compares the real route with a straight line: route distance / straight-line distance × 100%. Commune A is at (0, 0) and commune B at (30, 40), in km. The straight line is √(30² + 40²) = 50 km. If you have to go through commune C at (30, 0), the route is 30 + 40 = 70 km and the index is 140%. The closer to 100%, the more direct the road. The source cited at the start of the chapter defines it the other way up, straight line divided by route, so the same example gives 50 / 70 ≈ 0.71. When you read a detour index, first check what is divided by what.

These indices treat every edge as equal. They do not distinguish a paved road from a dirt track, a large bridge from a ford, or a crowded commune from a small one. A network with a high β may still be congested, or flooded in the rainy season. Use the indices to raise questions, then check them by survey.

### Exercise G27-E1 · Two more roads

East District builds two more roads joining outer communes to each other. Recalculate β and γ. Can we now be sure that any single road can fail without cutting off a commune?

<details>
<summary>Solution G27-E1</summary>

e = 7: β = 7 / 6 ≈ 1.17 and γ = 7 / 12 ≈ 58%. We still cannot be sure. There are five outer communes. Two new roads reach at most four of them, if they share no ends, so at least one commune still has only its road to the Centre. If that road fails, the commune is cut off. To give every outer commune at least two roads, you need at least three new ones. A higher index does not tell you where the weak point is.

</details>

### Exercise G27-E2 · A direct road

In the example with communes A, B and C, a direct road 52 km long is planned from A to B. What is the new detour index? How many kilometres does each trip save? What else do you need to know before deciding?

<details>
<summary>Solution G27-E2</summary>

52 / 50 = 104%. Each trip is 70 − 52 = 18 km shorter. Before deciding, find out how many trips a day are made between A and B, the terrain and the cost, whether the road would cross forest, fields or housing, and whether commune C would lose passing trade. The index tells you how much more direct the road is, not whether it is worth building.

</details>

### Exercise G27-E3 · Flood season

In West District the ring runs 1–2–3–4–5–6–1, and each road is 10 km long. The hospital is in commune 1. A flood cuts road 1–2. How does the distance from commune 2 to the hospital change? If the flood also cuts road 4–5, which communes cannot reach the hospital?

<details>
<summary>Solution G27-E3</summary>

Normally commune 2 is 10 km from the hospital. Without road 1–2 the route is 2–3–4–5–6–1, 50 km, five times as far. The network is still connected, but in an emergency “can be reached” and “can be reached in time” are different things. Losing road 4–5 as well breaks the ring into two pieces: communes 5, 6 and 1 stay joined, while communes 2, 3 and 4 cannot reach the hospital. A ring survives one break, not two. It would be wise to station a clinic or a rescue boat near commune 3 in advance.

</details>
