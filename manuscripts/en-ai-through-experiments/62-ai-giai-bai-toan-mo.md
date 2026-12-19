T53 and T57 looked at Olympiad problems, whose answers someone already knows. In 2026, AI began to solve problems that no one had solved before. Quanta Magazine called a May 2026 result the first historically significant proof produced by an AI model. This chapter works through that problem by hand and reads an experiment that tried to solve hundreds of open problems with formal proofs. [Quanta Magazine article](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/)

## The unit distance problem

Place n points in the plane. At most how many pairs of points are exactly 1 apart? Erdős asked this question in 1946. Arrangements based on a square grid give a number of pairs that grows only a little faster than n, and Erdős conjectured that one cannot do much better: the maximum number of pairs is n^(1+o(1)), where o(1) tends to 0 as n grows. The best upper bound, O(n^(4/3)), dates from 1984 and has barely changed since. [OpenAI’s post on the unit distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)

On 20 May 2026, OpenAI announced that one of its models had disproved this conjecture. For infinitely many values of n, the proof constructs n points with at least n^(1+δ) pairs at distance 1, for some fixed exponent δ > 0. The original proof does not give a specific δ, but a forthcoming improvement by the mathematician Will Sawin gives δ = 0.014. The key idea came from algebraic number theory, a branch of mathematics that no one had applied successfully to this problem. According to Quanta, Tim Gowers said that if a human had written this paper and submitted it to the Annals of Mathematics, he would recommend acceptance without hesitation. Within a few weeks, mathematicians had improved the result further.

![Two curves of the number of pairs divided by n against the number of points n on a log scale. Upper bound: n^(1/3), rising to 10,000 at n = 10¹². New lower bound: n^0.014, rising only slowly: 1.21 at n = 10⁶ and 1.47 at n = 10¹².](hinh/t62-khoang-cach-don-vi.svg)

## Solving open problems in bulk with Lean

Tsoukalas et al. in 2026 tried another approach: let an agent write proofs in Lean, like AlphaProof in T53, then have the Lean checker confirm them. The strongest agent solved 9 of 353 open Erdős problems on its own, each costing a few hundred dollars, and proved 44 of 492 conjectures in the On-Line Encyclopedia of Integer Sequences (OEIS). A simple agent that just alternates between a language model generating proofs and Lean checking them also re-solved those Erdős problems, but at a higher cost on the hardest ones. Because every proof goes through Lean, there is no need to worry about an automatic grader wrongly accepting an answer as in T57. [Advancing Mathematics Research with AI-Driven Formal Proof Search paper](https://arxiv.org/abs/2605.22763)

### Exercise T62-E1 · Counting on a grid

Place k × k points on a square grid with spacing 1. Count the pairs that are exactly 1 apart horizontally and vertically. For k = 3, how many pairs are there? With n = k² points, the number of pairs is about how many times n?

<details>
<summary>Solution T62-E1</summary>

Each row has k − 1 adjacent pairs, so k rows give k(k − 1). The vertical direction is the same. Total: 2k(k − 1). For k = 3: 2 × 3 × 2 = 12 pairs on 9 points. With n = k², the number of pairs is 2k² − 2k ≈ 2n. A grid with spacing 1 only gives a number of pairs proportional to n. Erdős used a cleverly scaled-down grid, so that many pairs share the same distance, to get a little faster than n.

</details>

### Exercise T62-E2 · A small exponent, a big meaning

For n = 10⁶ and n = 10¹², calculate n^0.014 and n^(1/3). By what percentage is the new lower bound above the line n at each n? Why is such a small exponent still enough to disprove the conjecture?

<details>
<summary>Solution T62-E2</summary>

n = 10⁶: n^0.014 = 10^0.084 ≈ 1.21 and n^(1/3) = 100. n = 10¹²: n^0.014 = 10^0.168 ≈ 1.47 and n^(1/3) = 10,000. The new lower bound is about 21% and 47% above the line n. The conjecture says that the part above n grows more slowly than every power n^δ. A fixed δ greater than 0, however small, shows that this is false once n is large enough. The question of the true exponent, somewhere between 0.014 and 1/3, is still open.

</details>

### Exercise T62-E3 · Success rate and cost

Calculate the share of open Erdős problems and the share of OEIS conjectures that the agent solved. If each attempt costs about $300, how much does trying all 353 Erdős problems cost? Why does such a low rate still matter?

<details>
<summary>Solution T62-E3</summary>

9 / 353 ≈ 2.5% and 44 / 492 ≈ 8.9%. Trying all 353 problems: 353 × 300 ≈ $106,000. The rate is low, but these are problems that mathematicians had not solved, some of them open for decades. Every solution is confirmed by Lean, so no wrong solution slips in. As in T27, when there is a reliable checker, many attempts with a low success rate still give trustworthy results.

</details>
