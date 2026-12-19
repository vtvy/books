T31 asks why huge neural networks still generalize, but does not say how classical learning theory answers the question “when can we learn?”. This chapter works out by hand the central idea of that theory, the VC dimension, then moves to a 2026 result that settles a question open since the late 1990s for real-valued functions. This result is one of the Best Papers of NeurIPS 2026. [NeurIPS 2026 Best Paper Awards announcement](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)

## Counting labelings

A family of classifiers shatters a set of n points if, for every way of labelling those n points 0 and 1, some classifier in the family gives exactly those labels. There are 2^n labelings in all. The VC dimension, named after Vapnik and Chervonenkis, is the largest number of points the family can shatter. The family of thresholds on the number line, labelling 1 every x ≥ t, has VC dimension 1. The family of intervals, labelling 1 the points inside an interval, has VC dimension 2. Sauer’s lemma says that if the VC dimension is d, then on n points the family can realize at most C(n, 0) + C(n, 1) + … + C(n, d) labelings, about n^d, growing polynomially instead of as 2^n. From this comes the fundamental theorem of PAC learning for two-label problems: a finite VC dimension is equivalent to the training error converging uniformly to the true error, and equivalent to learnability. Ignoring constants and log factors, the gap between the two errors is about the square root of d divided by n.

![Log-scale plot for n from 1 to 12: 2^n labelings against the n(n + 1)/2 + 1 labelings intervals can realize. The two lines are equal up to n = 2, then pull apart; at n = 10 it is 1,024 against 56.](hinh/t78-chieu-vc.svg)

## Real-valued functions and the scale γ

Regression or probability prediction outputs real numbers, so counting 0 and 1 labelings is not enough. Instead, we require shattering with a margin γ: each point has a reference level, and for every choice of “above” or “below”, some function in the family is at least γ above that level or at least γ below it. The largest number of points shattered this way is the fat-shattering dimension at scale γ. Since 1999, people knew these notions were linked but not at exactly which scales. Aiyer et al. in 2026 proved that, for bounded function families, uniform convergence at scale γ, agnostic learnability at scale γ/2, and a finite fat-shattering dimension at every scale above γ are three equivalent conditions. The result refutes a conjecture that a factor-of-two gap between the scales is unavoidable. But for neural networks, the VC dimension is at least about the number of parameters, so when parameters outnumber examples as in T31, the classical bounds no longer say anything. Why deep networks still generalize remains an open question. [Scale-Sensitive Shattering paper](https://arxiv.org/abs/2605.13684)

```mermaid
%% alt: Classical learning theory. For two-label problems, a finite VC dimension is equivalent to uniform convergence and to learnability. For real-valued functions, the fat-shattering dimension at scale γ plays that role, and the 2026 result pins down the exact scales. But for deep networks, the VC dimension is about the number of parameters, so the bounds cannot explain why networks generalize well.
flowchart TD
  B[Two-label problem] --> V[Finite VC dimension]
  V ==> U[Uniform convergence and learnability]
  R[Real-valued functions] --> F[Fat-shattering dimension at scale γ]
  F ==> U2[2026: scales γ, γ/2 and above γ are equivalent]
  U --> D[Deep networks: VC dimension about the number of parameters,<br>the bounds no longer say anything]
```

### Exercise T78-E1 · How many points can be shattered

Show that thresholds shatter 1 point but not 2 points. Show that intervals shatter 2 points but not 3 points.

<details>
<summary>Solution T78-E1</summary>

Thresholds: for one point x, pick t ≤ x to get label 1, t > x to get label 0. For two points x₁ < x₂, the labelling (1, 0) is impossible, because if x₁ ≥ t then x₂ > x₁ ≥ t also gets label 1. So the VC dimension is 1. Intervals: for x₁ < x₂, the four labelings (0, 0), (1, 0), (0, 1), (1, 1) are all possible with an empty interval, an interval containing only x₁, only x₂, or both. For three points x₁ < x₂ < x₃, the labelling (1, 0, 1) is impossible, because any interval containing x₁ and x₃ also contains x₂. So the VC dimension is 2.

</details>

### Exercise T78-E2 · Sauer’s lemma

For intervals, d = 2. Compute C(n, 0) + C(n, 1) + C(n, 2) for n = 3, 10 and 100, and compare with 2^n. Check that this sum equals n(n + 1)/2 + 1.

<details>
<summary>Solution T78-E2</summary>

The sum is 1 + n + n(n − 1)/2 = n(n + 1)/2 + 1. For n = 3: 7 against 8; exactly the labelling (1, 0, 1) is missing. For n = 10: 56 against 1,024. For n = 100: 5,051 against 2^100 ≈ 1.27 × 10^30. Because the number of labelings grows polynomially, only a tiny fraction of all labelings can fit the data by chance, so fitting the training set well actually means something.

</details>

### Exercise T78-E3 · When the bound says nothing

Use the rough estimate: the gap between training error and true error is about √(d/n). Compute it for d = 1,000 and n = 100,000. Compute it for d = 1 million and n = 50,000. Why does the second result say nothing? Relate this to T31.

<details>
<summary>Solution T78-E3</summary>

√(1,000/100,000) = √0.01 = 0.1: the true error is at most about 10 percentage points above the training error, a useful promise. √(1,000,000/50,000) = √20 ≈ 4.5: larger than 1, while an error only ranges from 0 to 1, so the bound is true but useless. T31 shows that networks with more parameters than examples still generalize well on real data, even though the same networks can memorize random labels. Because the bound depends only on the family of models, not on the data or on how training works, it cannot tell the two cases apart, so the explanation must lie elsewhere.

</details>
