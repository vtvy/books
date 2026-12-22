A piece of charcoal from an ancient hearth can tell us when the tree died. A living tree takes in carbon from the air, including a tiny amount of carbon-14, a radioactive isotope. When the tree dies it stops taking in more, and the carbon-14 it already holds slowly decays. This chapter calculates an age from the amount left, works out the uncertainty and looks at why the method has limits. [Radiocarbon dating, English Wikipedia](https://en.wikipedia.org/wiki/Radiocarbon_dating)

## Half-life and the age formula

The half-life of carbon-14 is about 5,730 years. After 5,730 years 50% is left, after 11,460 years 25%, after 17,190 years 12.5%. If a fraction f remains, the age is t = 5,730 × log₂(1/f), or t ≈ 8,267 × ln(1/f). The figure of 8,267 years is the mean lifetime of a carbon-14 atom, equal to 5,730 / ln 2.

One detail is easy to get wrong. Laboratories still publish a “conventional radiocarbon age” based on the old half-life of 5,568 years, which gives a factor of 8,033, so that new results can be compared with older papers. They then use a calibration curve to convert it to calendar years. The curve also corrects for changes in the carbon-14 content of the air over time. A conventional age is therefore not yet a number of calendar years.

## A coin simulation, and the limits of the method

You can see the pattern with 100 coins. Toss them all, remove the heads, count what is left, and repeat. Each round is like one half-life: on average about 50, 25, then 12 or 13 coins remain. Nobody knows which coin will go, but the number left in the group is fairly predictable. When only a few coins remain, the results swing widely around the prediction.

Very old samples have the same problem. After 50,000 years only about 0.24% of the original amount is left, and a trace of new carbon shifts the result a long way. That is why the method is usually reliable only to about 50,000 years. It also works only on things that were once alive, such as wood, charcoal, bone and seeds. It gives the time when the organism died, not the time when people used it.

### Exercise S24-E1 · One quarter left

A piece of charcoal has 25% of its carbon-14 left. Calculate its age with the 5,730-year half-life and its conventional age with the factor 8,033. By what percentage do the two differ?

<details>
<summary>Solution S24-E1</summary>

With the 5,730-year half-life, 25% is two half-lives, so t = 11,460 years. Conventional age: 8,033 × ln 4 ≈ 11,140 years. They differ by about 320 years, nearly 3%, exactly the gap between the half-lives 5,730 and 5,568. When you read an age, check whether it is conventional or has been calibrated to calendar years.

</details>

### Exercise S24-E2 · Measurement uncertainty

A wood sample has 70% ± 1% of its carbon-14 left. Calculate the conventional age, and its uncertainty by trying both ends, 69% and 71%.

<details>
<summary>Solution S24-E2</summary>

At 70%: 8,033 × ln(1/0.70) ≈ 2,865 years. At 71%: about 2,750 years. At 69%: about 2,980 years. Report the result as 2,870 ± 120 years. One percentage point in the measurement becomes more than a hundred years in the age, so writing “2,865 years” with no uncertainty is false precision.

</details>

### Exercise S24-E3 · One per cent of new carbon

A sample is really 40,000 years old, but 1% of the carbon in it is modern carbon that got in. Calculate the amount of carbon-14 measured and the age it implies with the 5,730-year half-life.

<details>
<summary>Solution S24-E3</summary>

The clean sample has 2^(−40,000/5,730) ≈ 0.79% left. With 1% modern carbon, the measured amount is 0.99 × 0.79% + 1% ≈ 1.78%. The implied age is 5,730 × log₂(1/0.0178) ≈ 33,300 years, nearly 7,000 years too young. In an old sample, the contamination can outweigh the original carbon-14. That is why laboratories clean samples so carefully, and why the person collecting them should not touch them with bare hands.

</details>
