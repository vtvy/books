T16 showed that the cost of attention grows with the square of the context length. To let a model read a whole book or a whole codebase, there are three main approaches. The first is to compute full attention but handle memory more cleverly. The second is to let each token look only at a nearby window. The third is to replace attention with a state of fixed size, as in a state space model. This chapter works out the cost of each approach and its limits. [FlashAttention paper](https://arxiv.org/abs/2205.14135)

## Full attention and sliding windows

FlashAttention does not change the result of attention. It splits the computation into blocks that fit in the fast memory on the chip, so it never has to write the whole n × n matrix out to slow memory. The number of operations still grows with n², but the number of memory reads and writes drops sharply. The authors reported a speedup of about 3 times when training GPT-2 with a context of 1,000 tokens.

Sliding-window attention lets each token look only at the nearest w tokens. The cost drops to about n × w instead of n². With n = 100,000 and w = 4,096, full attention needs 10¹⁰ pairs, while a sliding window needs about 4.1 × 10⁸, about 24 times fewer. The price is that a token cannot directly see anything farther away than w. Information has to pass through many layers to get there, and it can be lost on the way.

## State space models

A state space model reads a sequence like a recurrent network: it keeps a state h and updates h_t = a × h_(t−1) + b × x_t at each step. The state has a fixed size, so the cost grows linearly with n, and the memory used during generation does not swell the way the KV cache does. Mamba, by Gu and Dao in 2023, lets a and b change with the input, so the model chooses for itself what to remember and what to forget. [Mamba paper](https://arxiv.org/abs/2312.00752)

Take a = 0.9, b = 1 and the input sequence 1, 0, 0, 2. The states are 1, 0.9, 0.81 and 0.81 × 0.9 + 2 = 2.729 in turn. The influence of the first input shrinks as 0.9ᵏ. After 50 steps only about 0.5% of it is left. With a = 0.99, about 60% is left after 50 steps. A fixed state cannot keep everything it has read word for word. So these models are usually worse than attention at copying an exact detail from far back. Many new models combine the two: most layers are state or window layers, with a few full attention layers mixed in.

![Three curves of aᵏ by number of steps k from 0 to 200, with a = 0.999, 0.99 and 0.9. The 0.9 curve is almost at 0 after 50 steps, and the 0.99 curve still has 60% at step 50.](hinh/t26-tri-nho-trang-thai.svg)

### Exercise T26-E1 · Window and depth

A model uses only sliding-window attention with w = 4,096, over 32 layers. At most how many tokens can information travel? Why is this figure optimistic?

<details>
<summary>Solution T26-E1</summary>

Each layer lets information travel at most w more tokens, so over 32 layers it is about 32 × 4,096 ≈ 131,000 tokens. The figure is optimistic, because at each hand-off the information is mixed with many other things and can be diluted. A model that can see far in theory does not necessarily make good use of distant information.

</details>

### Exercise T26-E2 · The state with a = 0.5

With a = 0.5, b = 1 and the inputs 4, 0, 0, 0, 1, calculate the state after each step. After how many steps is the influence of the 4 less than 1% of its starting value?

<details>
<summary>Solution T26-E2</summary>

States: 4, 2, 1, 0.5, 0.5 × 0.5 + 1 = 1.25. The influence of the 4 after k steps is 4 × 0.5ᵏ. We need 0.5ᵏ < 0.01, so k > log 0.01 / log 0.5 ≈ 6.6, which means after 7 steps. A state with a small a forgets very quickly. Mamba sets a close to 1 when it meets something worth remembering and small when it meets something that can be dropped.

</details>

### Exercise T26-E3 · A needle in a haystack

A test hides a sentence such as “the safe code is 4719” in the middle of a text of 100,000 tokens, then asks for the code at the end. Which has the advantage: a full attention model, a one-layer sliding-window model with w = 4,096, or a pure state model with a fixed a = 0.99? What does this test measure, and what does it not measure?

<details>
<summary>Solution T26-E3</summary>

Full attention can see the hidden sentence directly, so it has the biggest advantage. A one-layer window cannot see a sentence 50,000 tokens away. A state with a fixed a = 0.99 keeps about 0.99⁵⁰⁰⁰⁰ of it, almost 0. The test measures the ability to find one detail again. It does not measure the ability to combine many scattered details or to understand the whole text. A model that passes this test may still use long context poorly in real work.

</details>
