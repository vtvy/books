T02 and T67 used gradient descent with one learning rate shared by every parameter. But almost every large language model is trained with Adam or its variant AdamW, where each parameter has its own learning rate. On transformers, SGD, plain stochastic gradient descent, does markedly worse than Adam, and the reason is still not clear. Since 2025, a new optimizer called Muon has started to beat AdamW at scale. This chapter works through one step of Adam by hand and reads the explanation available so far. [Adam: A Method for Stochastic Optimization paper](https://arxiv.org/abs/1412.6980)

## One step of Adam

Kingma and Ba proposed Adam in 2014. With gradient g at step t, Adam keeps two moving averages for each parameter: m = β₁ m + (1 − β₁) g, the average of the gradient, and v = β₂ v + (1 − β₂) g², the average of the squared gradient. Because m and v start at 0, they are corrected: m̂ = m / (1 − β₁^t) and v̂ = v / (1 − β₂^t). The update is θ ← θ − α m̂ / (√v̂ + ε). The default values are α = 0.001, β₁ = 0.9, β₂ = 0.999 and ε = 10⁻⁸. Dividing by √v̂ gives each parameter its own step size: parameters with large gradients take smaller steps, and parameters with small gradients take larger ones.

```mermaid
%% alt: One step of Adam. From the gradient, Adam updates the average of the gradient and the average of the squared gradient, corrects both because they start at 0, then divides the average gradient by the root of the average square. The result is a separate step size for each parameter.
flowchart TD
  G[Gradient g of each parameter] --> M[m: moving average of g]
  G --> V[v: moving average of g squared]
  M --> H[Correct for starting at 0:<br>m̂ and v̂]
  V --> H
  H ==> S[Step = α times m̂ divided by root v̂]
  S ==> R[Each parameter gets its own step size]
```

## Why transformers need Adam

Zhang et al. in 2024 offered an explanation through the Hessian matrix of T67. In a transformer, the curvature differs enormously between blocks of parameters, such as attention layers, MLP layers and the embedding layer. They call this block heterogeneity. SGD has only one learning rate, so it must be small enough for the steepest block, and the flat blocks barely move. On problems without this heterogeneity, SGD does as well as Adam. This is still an initial analysis, not a complete theorem. [Why Transformers Need Adam: A Hessian Perspective paper](https://arxiv.org/abs/2402.16788)

![Three lines of the distance to the bottom on a log scale over 100 steps. With one shared learning rate of 0.019, the flat block with curvature 1 only shrinks to about 0.15, while the steep block with curvature 100 shrinks fast. With a separate learning rate for each block, both blocks shrink very fast.](hinh/t70-hai-khoi.svg)

Muon, proposed by Jordan et al. in 2024, goes further: it treats each weight matrix as a block and updates it with an orthogonalized momentum gradient, computed approximately by Newton–Schulz iteration. Liu et al. in 2025 added weight decay and adjusted the step size per parameter so that it works at scale. According to their scaling-law experiments, Muon matches AdamW’s quality with about 52% of the training compute. They trained Moonlight, a mixture-of-experts model with 3 billion active parameters out of 16 billion in total, on 5.7 trillion tokens. Why Muon is better, and by how much, is still an open question. [Muon is Scalable for LLM Training paper](https://arxiv.org/abs/2502.16982)

### Exercise T70-E1 · Adam’s first step

At step t = 1, with m and v starting at 0, compute m, v, m̂ and v̂ in terms of g. Ignoring ε, what is the update? Compare the step of Adam with that of SGD at learning rate 0.001 when g = 0.01 and when g = 100.

<details>
<summary>Solution T70-E1</summary>

m = 0.1 g and v = 0.001 g². m̂ = 0.1 g / 0.1 = g and v̂ = 0.001 g² / 0.001 = g². The step is α × g / |g| = 0.001 times the sign of g. Adam moves 0.001 for both gradients. SGD moves 0.001 × 0.01 = 0.00001 and 0.001 × 100 = 0.1, a ten-thousand-fold difference. Without the correction, m̂ would be only a tenth of g at the first step, so the opening steps would be too small.

</details>

### Exercise T70-E2 · Two blocks, one learning rate

Two blocks of parameters have curvature 1 and 100. According to T67, how small must the shared learning rate be? With η = 0.019, compute the factor per step and the distance left after 100 steps for each block. If each block used learning rate 0.5/a, how much would be left after 10 steps?

<details>
<summary>Solution T70-E2</summary>

The threshold is 2/100 = 0.02. With η = 0.019: the flat block has factor 1 − 0.019 = 0.981, leaving 0.981^100 ≈ 0.15 after 100 steps. The steep block has factor 1 − 1.9 = −0.9, leaving 0.9^100 ≈ 0.00003 after 100 steps. With the per-block rate 0.5/a, both blocks have factor 0.5, leaving 0.5^10 ≈ 0.001 after 10 steps. The steep block sets the shared learning rate, and the flat block pays with slowness. A separate learning rate per parameter, as in Adam, removes this bottleneck.

</details>

### Exercise T70-E3 · How much Muon saves

Muon needs about 52% of AdamW’s compute. How many times more efficient is that? Using the 6ND rule of T17 with N the number of active parameters, estimate the training compute of Moonlight. What share of the parameters is active? Relate this to T24.

<details>
<summary>Solution T70-E3</summary>

1 / 0.52 ≈ 1.9 times, matching the authors’ figure of about 2 times. 6 × 3 × 10⁹ × 5.7 × 10¹² ≈ 1.0 × 10²³ operations. With AdamW, the same quality would need about 1.0 × 10²³ / 0.52 ≈ 2.0 × 10²³. The active share is 3 / 16 ≈ 19%: as in T24, each token passes through only some of the experts, so compute follows the active parameters, not the total.

</details>
