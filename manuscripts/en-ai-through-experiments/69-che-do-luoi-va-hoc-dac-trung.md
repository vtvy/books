T31 asks why large neural networks still generalize. One theoretical route is to study infinitely wide networks, where the mathematics becomes much easier. This route has produced elegant theorems, but it also shows its own limit: infinitely wide networks of that kind do not learn features, while real networks do. [Neural Tangent Kernel paper](https://arxiv.org/abs/1806.07572)

## The neural tangent kernel

Jacot et al. in 2018 proved that as the width goes to infinity, training by gradient descent is described by a fixed kernel function, called the Neural Tangent Kernel, or NTK. Lee et al. in 2019 put the same idea in an easier picture: a very wide network evolves like a linear model, taken from the first-order Taylor expansion around the initial weights, f(w) ≈ f(w₀) + ∇f(w₀) · (w − w₀). The reason is that the weights barely change during training. They measured that the relative change of the input and output weights shrinks like 1/√n, and that of the middle-layer weights like 1/n, where n is the width. When the network is linear in its weights, the problem becomes convex and can be solved with familiar tools. [Wide Neural Networks of Any Depth Evolve as Linear Models paper](https://arxiv.org/abs/1902.06720)

![Two lines of the relative change of the weights by width n from 10 to 100,000 on a log scale. Input and output weights shrink like 1/√n. Middle-layer weights shrink like 1/n, faster.](hinh/t69-che-do-luoi.svg)

## Real networks learn features

Chizat et al. in 2019 called this lazy training and showed that it comes from a choice of how the weights are scaled, not from the nature of neural networks. When deep convolutional networks used in computer vision are forced into the lazy regime, they do markedly worse. So the lazy regime is unlikely to be why neural networks succeed. [On Lazy Training in Differentiable Programming paper](https://arxiv.org/abs/1812.07956) Yang and Hu in 2020 proved that neither the standard parametrization nor the NTK parametrization has an infinite-width limit that learns features, while learning features is exactly what makes pretraining in T17 work. They proposed a different parametrization, called μP, that keeps feature learning as the network gets wider. [Feature Learning in Infinite-Width Neural Networks paper](https://arxiv.org/abs/2011.14522)

μP has a practical consequence. Because the network’s behaviour stays stable as the width changes, the best hyperparameters, such as the learning rate, stay the same too. In 2022, Yang et al. tuned hyperparameters on a 40-million-parameter model and then transferred them to the 6.7-billion-parameter GPT-3 model, beating the published results, at a tuning cost of only 7% of the pretraining cost. Even so, a full theory of feature learning in networks of finite width does not yet exist. [Tensor Programs V paper](https://arxiv.org/abs/2203.03466)

```mermaid
%% alt: Two ways of making a network wider. With the standard or NTK parametrization, the weights barely move, the network acts like a linear model and does not learn features. With the μP parametrization, features still change as the network widens, the network learns features and hyperparameters transfer from a small model to a large one.
flowchart TD
  W[Make the network wider] --> N[Standard or NTK parametrization]
  W --> U[μP parametrization]
  N --> L[Weights barely move:<br>the network acts like a linear model]
  L --> X[No feature learning]
  U ==> F[Features still change as it widens]
  F ==> T[Hyperparameters transfer<br>from a small model to a large one]
```

### Exercise T69-E1 · The first-order expansion

Take f(w) = w² and w₀ = 3. Write the first-order expansion f(w) ≈ f(w₀) + f′(w₀)(w − w₀). Compute the exact and approximate values at w = 3.1 and w = 4. What does this explain about the lazy regime?

<details>
<summary>Solution T69-E1</summary>

f(3) = 9, f′(3) = 6, so f(w) ≈ 9 + 6(w − 3). At w = 3.1: exact 9.61, approximate 9.6, error 0.01. At w = 4: exact 16, approximate 15, error 1. When the weights move only a little, the linear approximation is almost perfect. A very wide network in the lazy regime is exactly the case where the weights move only a little, so it acts like a linear model.

</details>

### Exercise T69-E2 · A hundred times wider

A network widens from n = 100 to n = 10,000. Compute 1/√n and 1/n at both widths. By what factor does the relative change of the input weights and of the middle-layer weights fall?

<details>
<summary>Solution T69-E2</summary>

1/√100 = 0.1 and 1/√10,000 = 0.01: a factor of 10. 1/100 = 0.01 and 1/10,000 = 0.0001: a factor of 100. A hundred times wider, the middle-layer weights barely move. Each neuron changes only a little, so the features the middle layers produce stay almost as they were at initialization.

</details>

### Exercise T69-E3 · Cheap hyperparameter tuning

How many times larger is the target model than the model used for tuning, 6.7 billion against 40 million parameters? If instead 20 hyperparameter settings were tried directly on the large model, each costing one pretraining run, how many times more would that cost than μTransfer? Relate this to T17.

<details>
<summary>Solution T69-E3</summary>

6,700 / 40 ≈ 168 times. Trying directly: 20 times the pretraining cost. μTransfer: 0.07 times. The ratio is 20 / 0.07 ≈ 286. As with the scaling laws of T17, the common idea is to measure on small models and predict for large ones. μP gives a theoretical reason to do this with hyperparameters, but only when the network is parametrized the right way.

</details>
