T41 filters out personal information and removes duplicate text before training, and T79 shows that a model memorizes part of its data. But filtering is never perfectly clean. Differential privacy gives a mathematical promise: the result barely changes whether or not anyone’s data is included. This chapter works out that promise by hand, then looks at the cost of applying it to a whole language model. Google Research’s 2026 year in review highlights a new generation of federated learning with verifiable anonymization guarantees, used by the Gboard keyboard. [Deep Learning with Differential Privacy paper](https://arxiv.org/abs/1607.00133)

## The promise and the noise

A randomized mechanism M is (ε, δ)-differentially private if, for every pair of datasets D and D′ that differ in exactly one sample, and every set of outcomes S, P(M(D) ∈ S) ≤ e^ε × P(M(D′) ∈ S) + δ. The smaller ε is, the harder it is to tell the two worlds apart, with you and without you; δ is the small probability with which the promise may fail. The simplest example is counting: adding or removing one person changes the count by at most 1. Adding Laplace noise with scale 1/ε to the count achieves ε, with δ = 0. To train neural networks, Abadi et al. in 2016 proposed DP-SGD: at each step, clip each sample’s gradient to a maximum norm C, add Gaussian noise, then use an accountant to add up the privacy loss over all steps. On MNIST, they reach 90%, 95% and 97% test accuracy at ε of 0.5, 2 and 8, with δ = 10⁻⁵; on CIFAR-10, 73% at ε = 8.

![Two Laplace distributions with ε = 1, one around the count 100 of dataset D, one around 101 of dataset D′ with one more person. The curves nearly overlap, and at every point their ratio lies between 1/e and e.](hinh/t82-rieng-tu-vi-phan.svg)

## A private language model

VaultGemma, released in October 2025, is a 1-billion-parameter model trained from scratch with DP-SGD on the same data mixture as Gemma 2. Its guarantee is ε ≤ 2.0 and δ ≤ 1.1 × 10⁻¹⁰, with one sequence of 1,024 tokens as the privacy unit; training ran for 100,000 steps with an expected batch size of 517,989 sequences and a noise multiplier of about 0.61. The authors tried to extract about 1 million training samples using 50-token prefixes: every non-private Gemma had detectable memorization, while VaultGemma showed none they could detect. The cost is quality: VaultGemma scores 26.45 on ARC-C, against 38.31 for Gemma 3 1B, and overall it is on par with similar-sized non-private models from about five years earlier, such as GPT-2 1.5B. Closing that quality gap, and protecting a person whose data is spread over many sequences, remain open questions. [VaultGemma paper](https://arxiv.org/abs/2510.15001)

```mermaid
%% alt: Differentially private training. At each step, each sample's gradient is clipped to a maximum norm, then Gaussian noise is added, and the accountant adds up the privacy loss into a pair ε, δ. The result is no detectable memorization, but lower quality, as VaultGemma matches non-private models from about five years earlier.
flowchart TD
  G[Each sample’s gradient] --> C[Clip to maximum norm C]
  C --> N[Add Gaussian noise]
  N --> A[Accountant adds up over all steps:<br>ε, δ]
  A ==> R[No detectable memorization]
  A --> Q[The cost: quality on par with<br>non-private models from about five years earlier]
```

### Exercise T82-E1 · Laplace noise

The true count of dataset D is 100, and of dataset D′ with one more person, 101. With ε = 1, the Laplace noise has scale b = 1 and density (1/2b) × e^(−|x − μ|/b). Compute the ratio of the densities of D to D′ at x = 100 and at x = 103. The standard deviation of Laplace noise is √2 × b; compute it for ε = 1 and for ε = 0.1.

<details>
<summary>Solution T82-E1</summary>

The ratio is e^(−|x − 100| + |x − 101|). At x = 100: e^(0 + 1) = e ≈ 2.72. At x = 103: e^(−3 + 2) = e^(−1) ≈ 0.37. Because |x − 101| − |x − 100| always lies between −1 and 1, the ratio always lies between 1/e and e, exactly the promise ε = 1. The standard deviation with ε = 1 is √2 ≈ 1.41, small next to 100. With ε = 0.1, the scale is b = 10 and the standard deviation ≈ 14.1: ten times stronger privacy means ten times larger noise.

</details>

### Exercise T82-E2 · Adding up privacy loss

By simple composition, running k mechanisms that each achieve ε gives k × ε for the whole process. Answering 10 queries at ε = 0.2 each gives what total ε? On MNIST, going from ε = 2 to ε = 8, by what factor does e^ε in the promise grow, and from what to what does the error rate fall?

<details>
<summary>Solution T82-E2</summary>

10 × 0.2 = 2. The factor e^8 / e^2 = e^6 ≈ 403: the promise becomes much weaker. The error rate only falls from 5% to 3%. That is the central trade-off of differential privacy. Simple composition is very pessimistic; training over tens of thousands of steps while keeping ε small is possible thanks to a tighter accountant and to each step sampling only a small fraction of the data.

</details>

### Exercise T82-E3 · One person, many sequences

VaultGemma guarantees ε ≤ 2 per sequence. By group privacy, if one person’s data is in 5 sequences, ε for that person rises to about 5 × 2 = 10. Compute e^2 and e^10. What percentage of Gemma 3 1B’s ARC-C score does VaultGemma reach?

<details>
<summary>Solution T82-E3</summary>

e^2 ≈ 7.39, while e^10 ≈ 22,026: for a person with data in 5 sequences, the promise becomes much weaker, and δ grows too. That is why the privacy unit, whether a sequence, a document or a user, is an important choice. ARC-C: 26.45 / 38.31 ≈ 69%, a loss of about 11.9 points. Real privacy has a cost, and that cost can be measured.

</details>
