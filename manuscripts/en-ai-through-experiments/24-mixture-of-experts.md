From this part on, the book moves to what is happening at the frontier of the field. The larger the model, the more computation each token costs, as in T16. Mixture of experts (MoE) separates the two: the model keeps a great many parameters, but each token passes through only a small part of them. This chapter counts the total and active parameters of an MoE layer, then looks at the price to pay. [Switch Transformers paper](https://arxiv.org/abs/2101.03961)

## The router and the experts

In an ordinary transformer block, every token passes through the same two-layer network. In an MoE block, the two-layer network is copied many times, and each copy is called an expert. A small router scores the experts for each token and picks only the few with the highest scores. The output is a weighted sum of the chosen experts, with the weights taken from the softmax of the scores as in T07.

Take d = 4,096. From T16, each two-layer network has 8d² ≈ 134 million parameters. A layer with 8 experts holds 8 × 134 million ≈ 1.07 billion parameters. If each token picks 2 experts, it uses only about 268 million. The attention part, 4d² ≈ 67 million parameters, is used by every token. The Mixtral 8x7B model uses exactly this kind of 2-of-8 choice: 47 billion parameters in total, with 13 billion used per token. DeepSeek-V3 goes further, with 671 billion total parameters and 37 billion active parameters. [Mixtral paper](https://arxiv.org/abs/2401.04088) · [DeepSeek-V3 report](https://arxiv.org/abs/2412.19437)

![Two pairs of horizontal bars. Mixtral 8x7B has 47 billion total parameters and 13 billion active, or 27.7%. DeepSeek-V3 has 671 billion total parameters and 37 billion active, or 5.5%.](hinh/t24-moe.svg)

## The price of MoE

The computation per token is proportional to the number of active parameters, so an MoE model with 47 billion parameters runs almost as fast as a dense model with 13 billion. But the memory must hold all 47 billion parameters, because the next token may pick different experts. At 2 bytes per parameter, that is about 94 GB compared with 26 GB. MoE trades memory for speed.

The second problem is load balancing. If the router sends most tokens to a few experts, those experts are overloaded while the rest sit idle and learn little. Systems set a capacity for each expert and add a mechanism that encourages an even split. Tokens beyond the capacity skip that layer or are sent elsewhere. DeepSeek-V3 uses a load-balancing method that needs no extra auxiliary loss function.

### Exercise T24-E1 · The active share

Calculate the share of active parameters for Mixtral and for DeepSeek-V3. How many times more computation does each DeepSeek-V3 token use than each Mixtral token?

<details>
<summary>Solution T24-E1</summary>

Mixtral: 13 / 47 ≈ 27.7%. DeepSeek-V3: 37 / 671 ≈ 5.5%. The computation per token is proportional to the active parameters, so DeepSeek-V3 costs about 37 / 13 ≈ 2.8 times as much, even though its total number of parameters is about 14 times larger.

</details>

### Exercise T24-E2 · Memory and speed

Compare an MoE model with 47 billion parameters, 13 billion of them active, with a dense model of 13 billion parameters. Both are stored at 2 bytes per parameter. Compare the memory needed to hold the weights and the computation per token.

<details>
<summary>Solution T24-E2</summary>

Memory: the MoE model needs 47 × 2 = 94 GB, and the dense model needs 13 × 2 = 26 GB, so the MoE model needs about 3.6 times as much. The computation per token is almost the same, about 2 × 13 billion operations for one forward pass. In return, the MoE model is usually better, because it can learn more knowledge in 47 billion parameters.

</details>

### Exercise T24-E3 · Overload

A batch has 1,000 tokens, and each token picks 2 of 8 experts. If the split is even, how many slots does each expert get? The capacity is set at 1.25 times the even level. One expert is picked by 600 tokens. How many slots overflow?

<details>
<summary>Solution T24-E3</summary>

The total number of slots is 1,000 × 2 = 2,000, so an even split is 250 per expert. The capacity is 1.25 × 250 ≈ 312. The expert that gets 600 overflows by about 288 slots, nearly half. Those tokens are not processed by this expert in this layer. So load balancing directly affects quality.

</details>
