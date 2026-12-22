T47 shrinks models by distillation, and T73 says fine-tuning makes a model forget what it knew. But most fine-tuning of language models today does not touch all the parameters: it uses LoRA, keeping the original model fixed and learning only a small update. This chapter works out by hand how much LoRA saves, then looks at where it learns less than full fine-tuning, and why for reinforcement learning it gives up almost nothing. [LoRA paper](https://arxiv.org/abs/2106.09685)

## A low-rank update

A weight matrix W₀ of size d × k is kept fixed. LoRA learns the update ΔW = B × A, where B has size d × r and A has size r × k, with rank r much smaller than d and k. The number of parameters to learn is r × (d + k) instead of d × k. B is initialized to 0, so at the start the model is identical to the original. After training, B × A can be added into W₀, so running the model is not slowed down at all. Hu et al. in 2021 applied LoRA to GPT-3 175B: GPU memory during training fell from 1.2 TB to 350 GB, because the Adam optimizer state does not need to be stored for frozen parameters. With r = 4, applied only to the query and value matrices, each fine-tuned version is just 35 MB instead of 350 GB, about 10,000 times smaller, and training is 25% faster. One machine holding a single base model can swap between many fine-tuned versions for different tasks.

![Trainable parameters for one 12,288 × 12,288 matrix of GPT-3: full fine-tuning needs about 151 million, LoRA of rank r needs r × 24,576, for example 98,304 at r = 4.](hinh/t86-lora.svg)

## How much LoRA learns

In 2024, Biderman et al. compared LoRA with full fine-tuning on programming and mathematics. With the usual low-rank settings, LoRA does clearly worse, but it better keeps the base model’s ability on other tasks, that is, it forgets less; full fine-tuning learns updates whose rank is 10 to 100 times higher than typical LoRA configurations. In September 2025, Thinking Machines showed how to use LoRA well: apply it to every layer, especially the MLP layers, not just attention, and use a learning rate about 10 times higher than for full fine-tuning. For reinforcement learning, LoRA fully matches full fine-tuning, even at rank 1. The reason lies in the amount of information: each supervised example gives information at every token, while each reinforcement learning episode gives only about one bit through the advantage. What rank each kind of data needs, a question about capacity like the one in T79, remains open. [LoRA Without Regret article](https://thinkingmachines.ai/blog/lora/)

```mermaid
%% alt: LoRA. The original matrix stays fixed, and only the update B times A with small rank r is learned, so the parameter count falls from d times k to r times d plus k. With supervised learning on lots of data, LoRA learns less but forgets less. With reinforcement learning, each episode gives only about one bit, so rank-1 LoRA already matches full fine-tuning.
flowchart TD
  W[Original matrix W₀ stays fixed] --> L[Learn ΔW = B × A, rank r]
  L ==> P[Parameters: r × d plus k instead of d × k]
  P --> S[Supervised learning on lots of data:<br>learns less, forgets less]
  P ==> R[Reinforcement learning: about one bit per episode,<br>rank 1 already matches full fine-tuning]
```

### Exercise T86-E1 · One matrix

A GPT-3 matrix has size 12,288 × 12,288. How many numbers does full fine-tuning learn? How many does LoRA with r = 4 need? How many times fewer? What about r = 64?

<details>
<summary>Solution T86-E1</summary>

Full: 12,288 × 12,288 = 150,994,944, about 151 million. LoRA r = 4: 4 × (12,288 + 12,288) = 98,304, which is 150,994,944 / 98,304 = 1,536 times fewer. LoRA r = 64: 64 × 24,576 = 1,572,864, 96 times fewer. LoRA’s parameter count grows linearly with r while the full matrix’s is fixed, so with small r the saving is huge.

</details>

### Exercise T86-E2 · The whole GPT-3 model

GPT-3 has 96 layers. LoRA with r = 4 is applied to two matrices, query and value, in each layer. Compute LoRA’s total number of parameters. The model has 175 billion parameters; how many times fewer is that? If each parameter is stored in 2 bytes, how large is the fine-tuned version?

<details>
<summary>Solution T86-E2</summary>

96 × 2 × 98,304 = 18,874,368, about 18.9 million parameters. 175,000,000,000 / 18,874,368 ≈ 9,270 times, matching the paper’s figure of about 10,000 times. At 2 bytes per parameter: 18,874,368 × 2 ≈ 37.7 million bytes, about 36 MiB, close to the 35 MB the paper reports. The fine-tuned version is so small that hundreds can be kept next to one base model.

</details>

### Exercise T86-E3 · One bit per episode

In their reinforcement learning experiment on MATH, Thinking Machines used about 10,000 problems with 32 sampled solutions each. If each solution gives only 1 bit, right or wrong, how many bits is that in total? Rank-1 LoRA on Llama-3.1-8B has about 3 million parameters. Use the figure of 3.6 bits per parameter from T79 to estimate its capacity. How many times larger is that capacity than the amount of information?

<details>
<summary>Solution T86-E3</summary>

10,000 × 32 = 320,000 bits. Capacity: 3,000,000 × 3.6 = 10,800,000 bits, about 10,800,000 / 320,000 ≈ 34 times larger. Reinforcement learning gives too little information to fill even rank-1 LoRA, so a higher rank adds nothing. Supervised learning is different: each example solution, thousands of tokens long, gives information at every token, so it needs a higher rank.

</details>
