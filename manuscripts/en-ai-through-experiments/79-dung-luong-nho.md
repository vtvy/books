T54 is about making a model forget data it has learned. But first, how much can a model remember? Morris et al. measured this by having models memorize completely random data, where there is no pattern to generalize. The paper received an honourable mention in the ICML 2026 Outstanding Paper awards. This chapter works out that capacity by hand, and what happens when the data exceeds it. [How much do language models memorize? paper](https://arxiv.org/abs/2505.24832)

## 3.6 bits per parameter

The authors split the information a model holds about a dataset into two parts: unintended memorization, about the particular samples, and generalization, about the process that generates the data. With uniformly random data there is no pattern, so everything the model learns is memorization. Each sequence has 64 tokens drawn at random from a vocabulary of 2,048 tokens, so it holds 64 × log₂ 2,048 = 64 × 11 = 704 bits. They trained GPT-style models from 100 thousand to 20 million parameters on growing numbers of sequences. The number of bits memorized rises with the data and then levels off at a level proportional to the number of parameters, about 3.5 to 3.6 bits per parameter. Training in bfloat16 precision gives 3.51 bits; doubling the bits to float32 only raises it to 3.83 bits. Because gradient descent is not guaranteed to find the best solution, this is a lower bound on capacity.

![Illustration of bits memorized against the number of random sequences for three models with 1, 4 and 8 million parameters: rising along the same line, then levelling off at 3.6, 14.4 and 28.8 million bits.](hinh/t79-dung-luong-nho.svg)

## When the data exceeds capacity

With real text, a model both memorizes and generalizes. The authors found that models memorize until their capacity is full; after that, the grokking of T31 begins, unintended memorization falls and the model shifts to generalizing. The double descent of T31 happens exactly when the dataset size starts to exceed the model’s capacity. They also derived a scaling law for guessing whether a sample was in the training data: the larger the data relative to capacity, the harder this guess becomes, tending to chance as the data grows without limit. According to that law, most current language models are trained on too much data for reliable guessing on an average sample. But not every sample is equal: documents with many rare words are typically the most memorized.

```mermaid
%% alt: Memorization capacity. With random data, a model can only memorize, and it levels off at about 3.6 bits per parameter. With real text, a model memorizes until its capacity is full; when the data exceeds capacity, double descent happens, unintended memorization falls and the model shifts to generalizing.
flowchart TD
  D[Training data] --> R[Random sequences:<br>can only memorize]
  D --> T[Real text:<br>memorizes and generalizes]
  R ==> C[Levels off at about 3.6 bits per parameter]
  T --> F[Memorizes until capacity is full]
  F ==> G[Data exceeds capacity:<br>double descent, shift to generalizing]
```

### Exercise T79-E1 · How many sequences it can store

A model with 8 million parameters stores 3.6 bits per parameter. What is its capacity in bits? Each random sequence holds 704 bits. About how many whole sequences can it memorize? What about a model with 1 million parameters?

<details>
<summary>Solution T79-E1</summary>

8,000,000 × 3.6 = 28,800,000 bits, that is 28.8 million bits, about 3.6 megabytes. Sequences: 28,800,000 / 704 ≈ 40,900 sequences. With 1 million parameters: 3.6 million bits, about 3,600,000 / 704 ≈ 5,100 sequences. Capacity is proportional to the number of parameters, so 8 times the parameters memorize 8 times as much.

</details>

### Exercise T79-E2 · Numerical precision

A parameter stored in bfloat16 takes 16 bits, in float32 32 bits. In each case, what percentage of the stored bits can the model use for memorization? By what percentage does doubling the bits raise capacity?

<details>
<summary>Solution T79-E2</summary>

bfloat16: 3.51 / 16 ≈ 22%. float32: 3.83 / 32 ≈ 12%. Doubling the bits only raises capacity by (3.83 − 3.51) / 3.51 ≈ 9%. Most of the bits in each parameter carry no memorizable information, which fits with the way quantization in T25 cuts the number of bits while the model loses little.

</details>

### Exercise T79-E3 · A large model

A model with 8 billion parameters learns from 15 trillion tokens. Suppose each token of text carries on average about 1 bit of unpredictable information. What is the model’s memorization capacity in bits? How many times larger is the information in the data? What does that say about guessing whether a sample was in the training data?

<details>
<summary>Solution T79-E3</summary>

Capacity: 8 × 10^9 × 3.6 ≈ 2.9 × 10^10 bits. Data: 15 × 10^12 × 1 = 1.5 × 10^13 bits, about 520 times larger. The model cannot memorize it all, so it must generalize, and by the paper’s scaling law it is hard to guess reliably whether an average sample was in the training data. The figure of 1 bit per token is only an assumption for the calculation; but the conclusion holds unless the assumption is off by hundreds of times. Samples with many rare words are different: they are typically memorized far more than average.

</details>
