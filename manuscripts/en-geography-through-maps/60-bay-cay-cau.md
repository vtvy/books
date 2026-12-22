The city of Königsberg, now Kaliningrad, stood on both banks of the river Pregel and on two large islands, joined by seven bridges. People set one another a puzzle: can you take a walk that crosses each bridge exactly once? In 1736 Leonhard Euler proved that it is impossible. To do so he threw away nearly the whole map. This chapter asks what he threw away, what he kept, and what a letter carrier gains from it. [Seven Bridges of Königsberg, English Wikipedia](https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg)

## Keep only what joins what

The length of the bridges, the shape of the islands, the direction of north: none matters for this puzzle. Each piece of land becomes a *point*, each bridge a *link*. Count the bridges at each point:

| Land | Kneiphof island | North bank | South bank | Lomse island |
| --- | --- | --- | --- | --- |
| Bridges | 5 | 3 | 3 | 3 |

## If you go in you must come out

Passing through a piece of land uses one bridge to enter and one to leave: two each time. So every piece, except where you start and where you finish, must have an *even* number of bridges. At most two may be odd.

### Exercise G60-E1 · Checking

Add the four numbers in the table. Why must the total be twice the number of bridges? Explain why the walk is impossible. What if one bridge were added between the two banks?

<details>
<summary>Solution G60-E1</summary>

5 + 3 + 3 + 3 = 14 = 2 × 7. Each bridge has two ends and so is counted twice. It is a quick check for errors in reading a map.

All four are odd, and only two may be. There is no need to try thousands of routes: counting rules them all out at once.

Add a north–south bridge: the banks become 4, leaving two odd islands (5 and 3). The walk is possible if you start on one island and finish on the other. To return to where you began, you need one more bridge, between the islands.

Today, after war and rebuilding, only five bridges stand at those places: two pieces of land have 2 and the two islands have 3. So the walk *can* now be done, from one island to the other.

</details>

### Exercise G60-E2 · The street sweeper

An invented neighbourhood has four junctions, A, B, C and D. Its streets: AB 300 m, BC 400 m, CD 300 m, DA 400 m and AC 500 m. A sweeper must cover each street once. Can it, and where should it start? If it has to return to A, what is the shortest distance?

<details>
<summary>Solution G60-E2</summary>

Streets at each: A 3, B 2, C 3, D 2. Two odd junctions: it is possible, from A to C or the other way. For example A–B–C–D–A–C, of 300 + 400 + 300 + 400 + 500 = 1,900 m.

To get back to A it must repeat a stretch joining C to A. The shortest is AC itself, 500 m (by B or D it is 700 m). Total 2,400 m. The sweeper repeats 500 m not because the driver is careless but because the shape of the neighbourhood demands it.

</details>

### Exercise G60-E3 · Which map for which job?

A map of points and links drops distance, direction and slope. Name one job it does very well and two that it does very badly. Draw one for your home: rooms are points and doors are links. Can you go through each door exactly once?

<details>
<summary>Solution G60-E3</summary>

Well: telling whether everything can be covered, or which area is cut off if a bridge fails. Badly: estimating travel time; choosing a route for a wheelchair, since it says nothing of slopes and steps.

An example: the living room has doors to the yard, the kitchen and two bedrooms (4); the kitchen has doors to the living room and the yard (2); the yard 2; each bedroom 1. Check: 4 + 2 + 2 + 1 + 1 = 10 = 2 × 5 doors. The two odd points are the bedrooms: it can be done, from one bedroom to the other.

Do not forget to count “outside” as a point. That is the commonest mistake.

</details>
