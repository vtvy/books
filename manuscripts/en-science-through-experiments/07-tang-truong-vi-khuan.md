Under favourable culture conditions, some bacteria such as *E. coli* can divide about once every 20 minutes. Exponential growth makes the number rise very fast, but it does not last forever. This chapter calculates cell numbers from the generation time, uses logarithms to find time, and reads the phases of the growth curve. [Bacterial growth, English Wikipedia](https://en.wikipedia.org/wiki/Bacterial_growth)

## The exponential phase

If each cell divides in two after every generation time g, the number of cells after time t is N = N₀ × 2^(t/g). Starting with 1,000 cells and g = 20 minutes, after 3 hours there are 9 generations: 1,000 × 2⁹ = 512,000 cells. To find the time to reach a given number, take logarithms: t = g × log₂(N / N₀). Going from 1,000 to 1,000,000 needs log₂(1,000) ≈ 9.97 generations, about 199 minutes.

## The four phases of the curve

In a closed culture, the curve usually has four phases. Lag phase: the cells adapt and barely increase. Exponential phase: growth follows the exponential formula. Stationary phase: nutrients run out and waste builds up, so the cell number stays almost constant. Death phase: the number of living cells falls. The exponential formula applies only in the exponential phase. Extending it beyond that phase gives numbers that are not real.

### Exercise S07-E1 · How long to grow 1,000-fold

With g = 30 minutes, how long does it take for the number of cells to increase 1,000-fold?

<details>
<summary>Solution S07-E1</summary>

About 9.97 generations × 30 minutes ≈ 299 minutes, nearly 5 hours.

</details>

### Exercise S07-E2 · Estimating the generation time

A sample grows from 2 × 10⁴ to 3.2 × 10⁵ cells in 80 minutes in the exponential phase. What is the generation time?

<details>
<summary>Solution S07-E2</summary>

The ratio is 16 = 2⁴, so there are 4 generations in 80 minutes. g = 20 minutes.

</details>

### Exercise S07-E3 · An absurd extrapolation

A student calculates that after 48 hours with g = 20 minutes, one cell becomes 2¹⁴⁴ cells, heavier than the Earth. What is wrong?

<details>
<summary>Solution S07-E3</summary>

The calculation applies the exponential phase to all 48 hours. In a real culture, limits on nutrients and space push the population into the stationary phase much earlier. A formula is correct within the range of its conditions, and a report must state that range.

</details>
