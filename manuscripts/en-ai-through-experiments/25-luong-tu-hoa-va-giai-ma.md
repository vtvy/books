After training, a model still has to serve millions of people, and the cost of running a model is often larger than the cost of training it. This chapter looks at two techniques that make a model cheaper and faster when it answers. Quantization stores the weights with fewer bits. Speculative decoding lets a small model guess a few tokens ahead so that the large model checks them in one go. [LLM.int8() paper](https://arxiv.org/abs/2208.07339)

## Quantization

Each weight is usually stored in 16 bits, or 2 bytes. A model with 70 billion parameters needs 140 GB. Stored as 8-bit integers it needs 70 GB, and at 4 bits it needs 35 GB. The simplest method is symmetric quantization: choose a scale s = max|w| / 7, then store each weight as an integer q = round(w / s), from −7 to 7. When the weight is used, recover w ≈ q × s.

The four weights 0.42, −1.30, 0.07, 0.95 have max|w| = 1.30, so s ≈ 0.186. The stored integers are 2, −7, 0, 5. Recovering them gives 0.371, −1.30, 0, 0.929. The largest error is 0.07, on the weight 0.07, which is rounded to 0. Dettmers et al. showed in 2022 a difficulty with large models: a few very large outlier values inflate the scale s and pull the small numbers to 0. They separate out the outliers and keep them at higher precision.

Quantization does more than save memory. When generating each token, the model must read all its weights from memory, so speed is often limited by memory bandwidth rather than by computation. With an assumed bandwidth of 3 TB/s, reading 140 GB takes about 47 ms, which means at most about 21 tokens per second for one user. At 4 bits, reading 35 GB takes about 12 ms, which means at most about 86 tokens per second.

## Speculative decoding

A large model generates tokens one at a time, but it can check many tokens in parallel in one pass. Speculative decoding makes use of that. A small draft model guesses the next γ tokens. The large model runs one pass to check all γ tokens, keeps the correct tokens from the start of the sequence up to the first wrong one, then generates one more token itself. The sampling is designed so that the result has exactly the same distribution as when the large model generates on its own. Leviathan et al. reported speedups of 2 to 3 times on the T5-XXL model. [Speculative decoding paper](https://arxiv.org/abs/2211.17192)

If each draft token is accepted with probability α, independently of the others, then the expected number of tokens each time the large model runs is (1 − α^(γ+1)) / (1 − α). With α = 0.8 and γ = 4, this number is (1 − 0.8⁵) / 0.2 ≈ 3.36. Each run of the large model gives on average more than three tokens instead of one.

![Three curves of the expected number of tokens per check by acceptance rate α from 0 to 0.95, with γ = 2, 4 and 8. At α = 0.8 and γ = 4, the value is 3.36.](hinh/t25-giai-ma-suy-doan.svg)

### Exercise T25-E1 · An outlier value

Add the weight 6.0 to the four weights in the chapter. Quantize the five weights again to integers from −7 to 7. What happens to the small weights?

<details>
<summary>Solution T25-E1</summary>

s = 6.0 / 7 ≈ 0.857. The integers are 0, −2, 0, 1, 7. Recovering them gives 0, −1.714, 0, 0.857, 6.0. The weight 0.42 is lost entirely, −1.30 becomes −1.71, and 0.95 becomes 0.86. One outlier ruins the precision of the whole group. That is why weights are quantized in small groups and the outliers are handled separately.

</details>

### Exercise T25-E2 · Fitting on one accelerator

An accelerator has 80 GB of memory. Does a model with 70 billion parameters fit at 16 bits, 8 bits and 4 bits? Assume 20% of the memory must be kept free for the KV cache and other things.

<details>
<summary>Solution T25-E2</summary>

The memory available for the weights is 80 × 0.8 = 64 GB. 16 bits needs 140 GB, which does not fit. 8 bits needs 70 GB, which still does not fit. 4 bits needs 35 GB, which fits with room to spare. That is why 4-bit versions of open models are very popular, even though quality may drop a little. You have to measure quality again on your own test, as in T10.

</details>

### Exercise T25-E3 · Choosing γ

With α = 0.6, calculate the expected number of tokens per pass when γ = 2, 4 and 8. Why is increasing γ not always worth it?

<details>
<summary>Solution T25-E3</summary>

γ = 2: (1 − 0.6³) / 0.4 ≈ 1.96. γ = 4: (1 − 0.6⁵) / 0.4 ≈ 2.31. γ = 8: (1 − 0.6⁹) / 0.4 ≈ 2.48. Going from 4 to 8 adds only about 0.17 tokens, because distant draft tokens are very rarely still accepted. Meanwhile, the draft model has to run 4 more times and the large model has to check 4 more tokens. When α is low, a small γ is usually better.

</details>
