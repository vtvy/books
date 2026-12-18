A transformer stacks many identical blocks. Each block has an attention layer as in T15 and a two-layer neural network as in T12, along with skip connections. This chapter counts the parameters of a model the size of the small GPT-2, then works out the cost as the context window grows. This is why a very long conversation makes a chatbot slower and more expensive. [Transformer, English Wikipedia](https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture))

## Counting parameters

Let d be the number of dimensions of the hidden vector. The attention layer has four d × d matrices for the query, key, value and output, that is, 4d² parameters. The two-layer network after it usually expands to 4d dimensions and then shrinks back to d, that is, 2 × d × 4d = 8d² parameters. Each block has about 12d² parameters, not counting small terms such as biases.

A model has d = 768, 12 blocks, a vocabulary of 50,257 tokens and a context of 1,024 tokens. The blocks have 12 × 12 × 768² ≈ 84.9 million parameters. The token embedding table has 50,257 × 768 ≈ 38.6 million. The position embedding table has 1,024 × 768 ≈ 0.8 million. The total is about 124 million parameters. This is exactly the configuration and the figure usually given for the small version of GPT-2, released in 2019. Today's large language models have from billions to hundreds of billions of parameters, following the same formula. [GPT-2, English Wikipedia](https://en.wikipedia.org/wiki/GPT-2)

## What a long context costs

The context window is the maximum number of tokens the model can see at once, including the system prompt, the conversation history, pasted documents and the answer being written. Outside the window, the model sees nothing. Each attention layer compares every pair of tokens, so the number of comparisons grows with the square of the length n. A context twice as long makes the attention part cost four times as much.

When generating each token, the model stores the keys and values of the earlier tokens so it does not have to compute them again. This is called the KV cache. This memory grows linearly with n: 2 × number of layers × d × n numbers. For the model above, with n = 1,024 and 2 bytes per number, the KV cache needs 2 × 12 × 768 × 1,024 × 2 ≈ 37.7 MB for one conversation. Larger models and longer contexts multiply this figure many times over. That is why providers charge by the token and set limits on context length.

![Chart of two lines on a log scale. As the context grows from 1k to 32k tokens, the number of attention scores grows 1,024 times while the KV cache memory grows 32 times.](hinh/t16-chi-phi-ngu-canh.svg)

### Exercise T16-E1 · A wider model

A model has d = 1,024, 24 blocks and the same vocabulary of 50,257 tokens. Estimate the number of parameters in the blocks and in the token embedding table.

<details>
<summary>Solution T16-E1</summary>

The blocks: 12 × 24 × 1,024² ≈ 302 million. The token embedding table: 50,257 × 1,024 ≈ 51.5 million. The total is about 350 million, not counting the position table. This figure is close to the medium version of GPT-2, usually given as 355 million parameters. Making d 1.33 times larger and doubling the number of blocks makes the blocks about 1.33² × 2 ≈ 3.6 times larger.

</details>

### Exercise T16-E2 · From 4k to 32k

A model's context is extended from 4,096 to 32,768 tokens. By how many times do the attention part and the KV cache grow for a request that uses the whole window?

<details>
<summary>Solution T16-E2</summary>

The length grows 8 times. The attention part grows 8² = 64 times. The KV cache grows 8 times. The other parts of the model, such as the two-layer network, grow linearly, also 8 times. So with a very long context, attention takes most of the cost, and many techniques have been proposed to reduce it.

</details>

### Exercise T16-E3 · “It remembers the whole conversation”

Someone says: “The chatbot remembers everything I have ever told it.” How true is this?

<details>
<summary>Solution T16-E3</summary>

In a conversation, the model only “remembers” what is still inside the context window. When the limit is exceeded, the old part has to be cut or summarized. The model itself does not learn anything new from the conversation, because its weights do not change during use. Some products add a memory feature, but that is software that stores notes and inserts them back into the context. A more accurate sentence: “The chatbot can see what is still in the context, plus whatever the product stores and inserts.”

</details>
