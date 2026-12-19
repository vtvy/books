Every language model in this book so far writes from left to right, one token per pass. A diffusion language model works differently: it starts from a sentence of nothing but masked slots, then fills in many slots at once, just as the diffusion model in T29 gradually removes noise from an image. According to the 2026 review of AI research, this is one of the biggest capability variables of the year. This chapter works out by hand how masking and filling work, the gains in direction and in speed, and a newly found limitation. [Large Language Diffusion Models paper](https://arxiv.org/abs/2502.09992)

## Mask, then guess again

Nie et al. in 2025 trained LLaDA 8B from scratch this way. In training, pick a ratio t uniformly at random from 0 to 1, then mask each token independently with probability t. A transformer in which every position sees every other guesses all masked slots at once. This loss is an upper bound on the negative log-likelihood, so it is still a proper way to learn the distribution of text. In generation, start from a fully masked answer. At each step, the model guesses every masked slot, then masks again the slots it is least confident about, and the number of masked slots falls to 0. The number of steps is a knob between speed and quality. Trained on 2.3 trillion tokens, LLaDA 8B scores 65.9 on MMLU, level with LLaMA3 8B at 65.4, even though LLaMA3 learned from 15 trillion tokens. Because it learns to guess masked slots at every position, it barely suffers from the reversal curse of T38: on a poem-completion task, it scores 51.8% forward and 45.6% reversed, while GPT-4o scores 82.7% and 34.3%.

![Bar chart of poem completion in two directions. GPT-4o: forward 82.7%, reversed 34.3%. Qwen2.5 7B: 75.9% and 38.0%. LLaDA 8B, a diffusion model: 51.8% and 45.6%.](hinh/t75-khuech-tan-van-ban.svg)

## Faster, but free order may not help

In 2026, Google released DiffusionGemma, fine-tuned from the mixture-of-experts Gemma 4 model, with 3.8 billion active parameters out of 25.2 billion, using under 10% of the tokens used to train the original model. It refines blocks of 256 tokens in parallel, generating on average about 20 tokens per pass, about 1,500 tokens per second on a single H100 GPU, much faster than token-by-token models even with the speculative decoding of T25. But a January 2026 paper pointed out the flexibility trap: when allowed to fill in any order, the model tends to dodge hard-to-guess tokens, which are exactly where it needs to explore several directions, so its solutions collapse early into one kind. Dropping arbitrary order and using the standard GRPO of T51, they reach 89.1% on GSM8K while keeping parallel decoding. When free order helps reasoning is still an open question. [The Flexibility Trap paper](https://arxiv.org/abs/2601.15165)

```mermaid
%% alt: Two ways of generating text. An autoregressive model writes from left to right, one token per pass, and only learns to guess in one direction. A diffusion model starts from a fully masked sentence, guesses every masked slot each pass and masks again the least confident ones, so it fills many tokens per pass and learns to guess in both directions.
flowchart TD
  Q[A question] --> A[Autoregressive:<br>write from left to right]
  Q --> D[Diffusion:<br>start from a fully masked sentence]
  A --> A2[One token per pass,<br>learns to guess in one direction]
  D --> D1[Guess every masked slot,<br>mask again the least confident]
  D1 ==> D2[Many tokens per pass,<br>learns to guess in both directions]
```

### Exercise T75-E1 · Number of passes

A block of 256 tokens. How many passes does a token-by-token model need? About how many does DiffusionGemma need, at 20 tokens per pass on average? Why do fewer passes not mean exactly that many times cheaper?

<details>
<summary>Solution T75-E1</summary>

Token by token: 256 passes. Diffusion: 256 / 20 = 12.8, about 13 passes, roughly 20 times fewer. But each diffusion pass processes the whole block, and because every position in the block sees every other, it is hard to reuse the KV cache of T16 the way left-to-right writing does. In T25, speculative decoding is also faster by checking several tokens per pass. The real gain is that a GPU usually sits partly idle when generating only one token per pass, so doing more work in one pass costs almost no extra time.

</details>

### Exercise T75-E2 · Mask and fill

A sentence of 10 tokens. In training, with t = 0.3, how many tokens are masked on average? With t uniform from 0 to 1, how many on average? In generation, going from t = 1 to t = 0 in 5 equal steps, each step keeps only 10 × (1 − new t) slots filled. How many slots are filled after each step?

<details>
<summary>Solution T75-E2</summary>

With t = 0.3: on average 10 × 0.3 = 3 tokens are masked. With t uniform from 0 to 1: t averages 0.5, so 5 tokens. In generation, t passes through 0.8, 0.6, 0.4, 0.2 and 0. Filled slots: 10 × 0.2 = 2, then 4, 6, 8 and 10. At each step the model guesses all 10 slots but keeps only those it is most confident about, masking the rest to guess again at the next step.

</details>

### Exercise T75-E3 · The reversal curse

Compute the gap between forward and reversed for GPT-4o, Qwen2.5 7B and LLaDA 8B. Why is the diffusion model nearly direction-free? What price does it pay? Relate this to T38.

<details>
<summary>Solution T75-E3</summary>

GPT-4o: 82.7 − 34.3 = 48.4 points. Qwen2.5 7B: 75.9 − 38.0 = 37.9 points. LLaDA 8B: 51.8 − 45.6 = 6.2 points. According to T38, a left-to-right model only learns to guess the next token from the previous ones, so knowing “A is B” does not guarantee it can infer “B is A”. A diffusion model learns to guess masked slots at any position, so it learns both directions equally. But its forward score is much lower, 51.8% against 82.7%, and GPT-4o is larger and learned from far more data. The comparison shows that the training method affects the balance between directions, not which method is better.

</details>
