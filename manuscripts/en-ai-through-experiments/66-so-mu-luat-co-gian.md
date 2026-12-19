T17 measured that loss falls as a power law of the number of parameters and the amount of data, over many orders of magnitude. But why a power law, and where does the exponent come from? This is an open theoretical question. This chapter reads the two main explanations and works out their consequences by hand. [The Quantization Model of Neural Scaling paper](https://arxiv.org/abs/2303.13506)

## The quantization model

Michaud et al. in 2023 assume that the knowledge a model needs is split into discrete pieces, called quanta. Each quantum is a small skill, such as recognizing a grammatical structure or remembering a fact. The kth quantum is used with frequency pₖ ∝ k^−(α+1), a Zipf distribution: a few quanta are used very often, while a great many are rarely used. The model learns the frequent quanta first. Once it has learned the first n quanta, the remaining excess loss comes from the quanta not yet learned, and their total frequency is proportional to n^−α. If the number of quanta learned is proportional to the number of parameters, the parameter exponent is α_N = α, and the data exponent is α_D = α / (α + 1). On the Pythia models, the authors measured α_N ≈ 0.083, close to the 0.076 that Kaplan et al. measured in 2020.

This model also connects scaling laws to the emergent abilities of T32. For each quantum, the loss on the sentences that need it drops suddenly once it is learned. The smooth curve of T17 is the average of a great many small jumps like this.

```mermaid
%% alt: The quantization model of scaling laws. Knowledge is split into discrete quanta, used with Zipf-law frequencies. The model learns the frequent quanta first. For each quantum, the loss drops suddenly once it is learned. Averaged over a great many quanta, this gives a smooth power-law curve.
flowchart TD
  Q[Knowledge split into discrete quanta] --> Z[Use frequency follows Zipf’s law:<br>pₖ proportional to k to the −α−1]
  Z --> L[The model learns frequent quanta first]
  L --> J[Each quantum: loss drops suddenly<br>on the sentences that need it]
  J ==> S[Averaged over a great many quanta:<br>a smooth curve, excess loss proportional to n to the −α]
```

## The data manifold

Sharma and Kaplan in 2020 offered a different explanation. Real data, though it has a great many dimensions, usually lies near a manifold whose intrinsic dimension d is much smaller. If a neural network is essentially doing regression on that manifold, the scaling exponent is α ≈ 4/d. The authors tested this theory by fixing d in advance in random “teacher” networks, then measuring both d and α, and also tried it on image classifiers and GPT-style language models. [A Neural Scaling Law from the Dimension of the Data Manifold paper](https://arxiv.org/abs/2004.10802)

![Curve of the exponent α = 4/d by intrinsic dimension d from 0 to 100. The point d = 8 corresponds to α = 0.5. The point α = 0.076 corresponds to d of about 53.](hinh/t66-so-mu-co-gian.svg)

The two explanations predict the same power-law form but for different reasons. No theory can yet compute the exponents of language models from first principles, so the exponents still have to be measured, as in T17.

### Exercise T66-E1 · From the parameter exponent to the data exponent

Under the quantization model, α_D = α_N / (α_N + 1). Compute α_D when α_N = 0.083 and when α_N = 0.076. Which exponent is larger? What does this mean when choosing between more parameters and more data?

<details>
<summary>Solution T66-E1</summary>

0.083 / 1.083 ≈ 0.077 and 0.076 / 1.076 ≈ 0.071. α_D is always smaller than α_N because it is divided by a number greater than 1. Under this model, each doubling of data reduces the excess loss slightly less than a doubling of parameters. The conclusion holds only within the model; choosing the real ratio of parameters to data still relies on experiments such as Chinchilla in T17.

</details>

### Exercise T66-E2 · Halving the excess loss

The excess loss is proportional to n^−α. To halve it, by what factor must n grow? Compute it for α = 0.076 and α = 0.083. What if α = 0.5? Relate this to T34.

<details>
<summary>Solution T66-E2</summary>

We need n^−α = 1/2, so n must grow by a factor of 2^(1/α). α = 0.076: 2^13.2 ≈ 9,100 times. α = 0.083: 2^12.0 ≈ 4,200 times. α = 0.5: 2² = 4 times. With an exponent as small as that of language models, each halving of the excess loss needs a scale-up of thousands of times. That is why T34 asks how long data, compute and energy can keep up.

</details>

### Exercise T66-E3 · Intrinsic dimension

According to Sharma and Kaplan, α ≈ 4/d. Infer d from α = 0.076 and α = 0.083. How many dimensions does a 28 × 28 pixel image have? Why is the intrinsic dimension of handwritten digit images much smaller?

<details>
<summary>Solution T66-E3</summary>

d ≈ 4 / 0.076 ≈ 53 and 4 / 0.083 ≈ 48. A 28 × 28 image has 784 dimensions, one per pixel. But real digit images vary in only a few ways: thick or thin strokes, how much slant, large or small. Most combinations of 784 values are just noise, not digits. So real data lies near a manifold with far fewer dimensions. Note: d ≈ 53 is an inference made backwards within this theory, not a direct measurement.

</details>
