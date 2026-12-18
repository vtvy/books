The first step in creating a model such as GPT or Claude is pretraining: have the model guess the next token, like the bigram model in T06, but on trillions of tokens of text. The result is a base model, which knows how to continue text but does not yet know how to be an assistant. This chapter estimates the amount of computation needed for pretraining and reads the scaling laws, the patterns that tell how the loss falls as computation grows. [Neural scaling law, English Wikipedia](https://en.wikipedia.org/wiki/Neural_scaling_law)

## Counting operations

Each training token needs one forward pass and one backward pass through the model. In 2020, Kaplan et al. estimated a total of about 6 floating-point operations (FLOP) per parameter per token. With N parameters and D tokens, the amount of computation is C ≈ 6ND. [Kaplan et al.'s paper](https://arxiv.org/abs/2001.08361)

In 2022, Hoffmann's team trained more than 400 models and concluded that, for a fixed compute budget, the number of parameters and the number of tokens should grow at the same pace. Their Chinchilla model has 70 billion parameters and learned from 1.4 trillion tokens, about 20 tokens per parameter. The amount of computation is 6 × 70 × 10⁹ × 1.4 × 10¹² ≈ 5.9 × 10²³ FLOP. With the same budget as the 280-billion-parameter Gopher model, Chinchilla beat Gopher on many tests. A larger model is not automatically better if it learns from too little data. [Hoffmann et al.'s paper](https://arxiv.org/abs/2203.15556)

## Power laws and diminishing returns

These studies found that the loss falls as a power of the amount of computation, over a wide range of many orders of magnitude. On a log axis, the line is almost straight. The figure below is an illustrative curve of the form L(C) = 1.7 + 2 × (C / 10¹⁸)^(−0.15), not measurements of any model. The 1.7 part is a floor that cannot be reduced, because text by nature has a part that cannot be predicted. The rest is the “excess loss”. Each time computation grows 10 times, the excess loss is multiplied by 10^(−0.15) ≈ 0.708, that is, it falls by about 29%.

![Illustrative curve of loss against computation on a log scale, from 10¹⁸ to 10²⁴ FLOP. The loss falls from 3.70 to 2.41 and then 1.95, gradually approaching the floor of 1.7 drawn as a dashed line.](hinh/t17-luat-co-gian.svg)

Scaling laws help labs predict the result of one large training run from many small ones. But a lower loss does not turn into a specific skill by itself, and the laws hold only within the range that was measured. Recently, much progress has also come from the steps after pretraining, as in T18, and from letting the model use more computation when it answers.

### Exercise T17-E1 · Training a 7-billion-parameter model

A 7-billion-parameter model learns from 140 billion tokens, at the ratio of 20 tokens per parameter. Calculate the amount of computation. If one accelerator actually performs 4 × 10¹⁴ FLOP per second, how long does one accelerator take? What about 1,000 accelerators running perfectly in parallel?

<details>
<summary>Solution T17-E1</summary>

C ≈ 6 × 7 × 10⁹ × 1.4 × 10¹¹ ≈ 5.9 × 10²¹ FLOP. One accelerator: 5.88 × 10²¹ / (4 × 10¹⁴) ≈ 1.47 × 10⁷ seconds, about 170 days. 1,000 accelerators: about 4.1 hours. In practice, time is also spent moving data between the accelerators, and training usually takes many trial runs, so the total cost is much higher.

</details>

### Exercise T17-E2 · Halving the excess loss

By the illustrative curve, each 10 times more computation multiplies the excess loss by 0.708. By how many times must computation grow for the excess loss to be cut in half?

<details>
<summary>Solution T17-E2</summary>

You need 0.708ᵏ = 0.5, that is, k = log 0.5 / log 0.708 ≈ 2.0. So you need 10² = 100 times the computation. This is what “diminishing returns” means: each step forward of the same size demands a multiplied cost.

</details>

### Exercise T17-E3 · “Bigger is better”

An article says: “A 280-billion-parameter model is surely better than a 70-billion-parameter model.” Use the Chinchilla result to correct the sentence.

<details>
<summary>Solution T17-E3</summary>

“With the same compute budget, a 70-billion-parameter model that learned from about four times as much data beat a 280-billion-parameter model on many tests.” Size is only one factor. The amount and quality of data, the training that comes after, and the way of measuring all matter. To compare two models, compare them on the same test, as in T04 and T10.

</details>
