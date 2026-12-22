In 1852 Francis Guthrie was colouring a map of the counties of England and noticed that four colours were enough to keep neighbours from sharing a colour. Is that true of every map? The question sounds like a children's game, but nobody proved it until 1976, and then only with a computer. This chapter colours a few maps and then sees when a real map needs more than four. The maps in the exercises are invented. [Four color theorem, English Wikipedia](https://en.wikipedia.org/wiki/Four_color_theorem)

## The rules

Two regions are “neighbours” when they share a *stretch* of border. Touching at a single point does not count; if it did, a pie cut into ten slices would need ten colours. Each region must be in one piece.

Under those rules the theorem says: four colours are always enough. Some maps need only two, like a chessboard; some need exactly four.

## A disputed proof

Kenneth Appel and Wolfgang Haken split the problem into a very large number of cases and had a computer check them. No human being could check them all by hand, so at first many mathematicians would not accept it. In 2005 proof-checking software verified the whole. A map had raised a question about *trust*: do we believe a proof because we have read and understood it, or because it was properly checked?

### Exercise G57-E1 · A lake and the villages round it

A lake lies in the middle with four villages in a ring around it, each bordering the lake and the two villages beside it. What is the smallest number of colours? What if there are five villages? Find a rule.

<details>
<summary>Solution G57-E1</summary>

The lake has a colour to itself, since it borders every village. The four villages alternate: 1, 2, 1, 2. That makes three colours.

Five villages: with 1, 2, 1, 2 the fifth borders both a 2 and a 1, so it needs a third colour. With the lake that makes four.

The rule: an even number of villages needs three colours, an odd number (three or more) needs four. How many villages there are does not matter; whether the number is even or odd does.

</details>

### Exercise G57-E2 · Could five ever be needed?

Draw four regions each of which borders the other three. Try to add a fifth that borders all four. Do ten failures prove anything? A friend produces a map that “needs five colours”: one country has a detached piece of land. How do you reply?

<details>
<summary>Solution G57-E2</summary>

Four regions: one in the middle and three wrapped round it, the three bordering one another in pairs. The middle one is now enclosed, so a fifth outside cannot touch it.

Ten failures prove nothing; we may not be clever enough. And proving that “no five regions can all border one another” is still *not* the four-colour theorem: a map may be hard to colour because of how the whole is connected, like the ring of five villages above.

The detached piece breaks the rule “in one piece”. If it must have the same colour as its mother country, five or more may be needed. The theorem is not wrong; that map lies outside its conditions.

</details>

### Exercise G57-E3 · From maps to timetables

Real mapmakers often use more than four colours. Give three reasons. Then solve this: there are five clubs, A, B, C, D and E; shared members mean that the pairs A–B, B–C, C–D, D–E and E–A cannot meet at the same time. What is the smallest number of time slots?

<details>
<summary>Solution G57-E3</summary>

The sea usually keeps blue to itself; detached pieces must match their mother country; colours should be balanced, easy to print and distinguishable to people who are colour-blind. Four colours are *enough*, not *best*.

Clubs: treat each club as a region, each clashing pair as a border and each slot as a colour. This is a ring of five: three are needed. For instance A and C in slot 1, B and D in slot 2, E in slot 3.

A map problem has become a timetable problem. But here nothing guarantees that four slots are always enough: if all five clubs clash with one another, five are needed. A network of clubs need not be one that can be drawn as a map.

</details>
