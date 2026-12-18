The last part of the book looks at the frontier areas that are moving fastest. The first is AI in science. In 2024, one half of the Nobel Prize in Chemistry went to Demis Hassabis and John Jumper of Google DeepMind “for protein structure prediction” with AlphaFold, and the other half to David Baker for computational protein design. This chapter works out by hand why protein folding is a hard problem, and how small AlphaFold’s error is. [Nobel Prize in Chemistry 2024 press release](https://www.nobelprize.org/prizes/chemistry/2024/press-release/)

## Why you cannot try every option

A protein is a chain of amino acids that folds into a three-dimensional shape, and that shape determines what it does. In 1969, Cyrus Levinthal pointed out a paradox. Suppose each amino acid has only 3 conformations. A protein of 100 amino acids then has 3¹⁰⁰ ≈ 5 × 10⁴⁷ ways to fold. Trying 10¹³ ways per second would still take about 5 × 10³⁴ seconds, about 10¹⁷ times the age of the universe, which is 4.4 × 10¹⁷ seconds. Yet real proteins finish folding in a few thousandths of a second. So nature does not try every way, and a prediction method cannot do that either. [Levinthal’s paradox, English Wikipedia](https://en.wikipedia.org/wiki/Levinthal%27s_paradox)

AlphaFold learns from structures that have been measured by experiment, together with information about related protein sequences in nature. From this it predicts the positions of the atoms directly, without searching through every way of folding. According to the Nobel Committee, AlphaFold2 has predicted the structure of virtually all of the 200 million proteins that researchers have identified, and it has been used by more than two million people in 190 countries.

## Errors measured in ångströms

The accuracy of a predicted structure is measured by the root-mean-square deviation, or RMSD. After the predicted structure is superimposed on the real one, take the distance between each pair of matching atoms, square it, take the mean, then take the square root. At the CASP14 competition in 2020, AlphaFold’s structures had a median backbone RMSD of 0.96 Å, while the next best method had 2.8 Å. One ångström is 10⁻¹⁰ metres. A bond between two carbon atoms is about 1.54 Å long. [AlphaFold paper in Nature](https://www.nature.com/articles/s41586-021-03819-2)

![Bar chart. AlphaFold has a median error of 0.96 Å, and the “next best method” 2.80 Å. A dashed line marks “C–C bond ≈ 1.54 Å”, which lies between the two bars.](hinh/t43-alphafold.svg)

This is a real step forward, but not an answer to every question about proteins. AlphaFold predicts a static structure, while many proteins change shape as they work. Scientists still need experiments to check, especially before using a predicted structure to design drugs.

### Exercise T43-E1 · Levinthal’s paradox

A small protein has 50 amino acids, and each amino acid has 3 conformations. How many ways can it fold? At 10¹³ ways per second, how long would it take to try them all? Compare this with one year, about 3.2 × 10⁷ seconds.

<details>
<summary>Solution T43-E1</summary>

3⁵⁰ ≈ 7.2 × 10²³ ways. Dividing by 10¹³ gives about 7.2 × 10¹⁰ seconds, or about 2,300 years. Even a small protein would need thousands of years if every way were tried. With 100 amino acids, the number goes far beyond the age of the universe. The number of ways grows exponentially with the length of the chain.

</details>

### Exercise T43-E2 · Calculating RMSD

After two structures are superimposed, four atoms are off by 0.5, 1.0, 0.8 and 1.5 Å respectively. Calculate the RMSD. Which atom contributes the most?

<details>
<summary>Solution T43-E2</summary>

Squares: 0.25, 1, 0.64 and 2.25, with a sum of 4.14. The mean is 1.035, and its square root gives RMSD ≈ 1.02 Å. The atom that is off by 1.5 Å contributes 2.25 out of 4.14, more than half the total. Because of the squaring, RMSD is sensitive to large deviations, like the mean squared error in T02.

</details>

### Exercise T43-E3 · Using a predicted structure

A team wants to use a structure predicted by AlphaFold to find drug molecules that bind to a protein. Based on this chapter, give two things they need to do before trusting the result.

<details>
<summary>Solution T43-E3</summary>

One: check how confident the prediction is in the exact region where the drug will bind, because a small median error does not mean that every region is accurate. Two: confirm by experiment, such as measuring the real structure or testing whether the molecule binds, because the protein may change shape when it binds to the drug, and a static structure does not show this.

</details>
