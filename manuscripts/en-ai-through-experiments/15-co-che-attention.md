The bigram model in T06 looks at only one word before. To understand who “it” refers to in a long sentence, a model has to look back over the whole passage and know where to pay attention. The attention mechanism does that, and it is the heart of the transformer architecture used by GPT, Claude and most large language models. This chapter works out one attention layer by hand for three tokens. [Attention Is All You Need, Vaswani et al., 2017](https://arxiv.org/abs/1706.03762)

## Query, key and value

Each token is turned into three vectors. The query q says what the token is looking for. The key k says what the token has to be found by. The value v is the content the token gives if it receives attention. The formula is Attention(Q, K, V) = softmax(QKᵀ / √d) V, where d is the number of dimensions of the key. For one token, take the dot product of its query with each key, divide by √d, pass the result through softmax as in T07 to get weights that add up to 1, then add up the values using those weights.

Take the three tokens “the”, “cat”, “sleeps” with d = 2. The keys are (1, 0), (0, 2) and (1, 1). The values are (1, 0), (0, 1) and (1, 1). The token “sleeps” has the query (0, 2). Its dot products with the three keys are 0, 4 and 2. Dividing by √2 gives 0, 2.83 and 1.41. Softmax gives the weights 0.045, 0.768 and 0.187. So “sleeps” pays attention mostly to “cat”, just as we would hope when asking “who sleeps?”. The output is 0.045 × (1, 0) + 0.768 × (0, 1) + 0.187 × (1, 1) ≈ (0.232, 0.955).

![Three-by-three heat map of attention weights. The “the” row looks only at itself, with weight 1. The “cat” row splits 0.330 to “the” and 0.670 to “cat”. The “sleeps” row splits 0.045, 0.768 and 0.187. The cells above the diagonal are masked.](hinh/t15-attention.svg)

## The causal mask and multiple heads

When generating text, the model does not yet know the later tokens. So each token may look only at itself and the tokens before it. This is called the causal mask. In the figure, the cells above the diagonal are masked. The numbers in Q, K and V are not set by a person as they are here. They are computed by multiplying the token's embedding vector by three weight matrices learned through backpropagation as in T13.

A real layer runs many attention “heads” in parallel. Each head has its own matrices, so it can learn its own kind of relation: one head tracks the subject, another tracks an open bracket. The results of the heads are joined together. The model stacks dozens of such layers. Interpreting what each head is doing is a field of research of its own, and the answer is usually not as neat as the “who sleeps” example. [Attention, English Wikipedia](https://en.wikipedia.org/wiki/Attention_(machine_learning))

### Exercise T15-E1 · The “cat” row

The token “cat” has the query (1, 1) and may look only at “the” and itself. Calculate the attention weights and the output.

<details>
<summary>Solution T15-E1</summary>

The dot product with the key of “the” is 1, and with the key of “cat” it is 2. Dividing by √2 gives 0.707 and 1.414. e^0.707 ≈ 2.03 and e^1.414 ≈ 4.11, so the weights are 2.03 / 6.14 ≈ 0.330 and 0.670. The output is 0.330 × (1, 0) + 0.670 × (0, 1) = (0.330, 0.670).

</details>

### Exercise T15-E2 · Why divide by √d

With d = 64, suppose a token has three raw scores 0, 16 and 8. Calculate softmax without dividing and after dividing by √64 = 8. How does the division help?

<details>
<summary>Solution T15-E2</summary>

Without dividing: softmax(0, 16, 8) ≈ (0.0000, 0.9997, 0.0003). Almost all the weight goes to one token. Then the gradient through softmax is close to 0 and the model learns very slowly. Dividing by 8 gives (0, 2, 1), and softmax ≈ (0.090, 0.665, 0.245). The weights still favor the second token but are still shared. Dot products of many-dimensional vectors tend to grow with d, and the division keeps them at a moderate size. This is also the “temperature” idea from T07.

</details>

### Exercise T15-E3 · Counting the scores

A passage has 1,000 tokens. How many query–key products must one attention head compute without a mask? With the causal mask?

<details>
<summary>Solution T15-E3</summary>

Without a mask: 1,000 × 1,000 = 1,000,000 products. With the mask, token number i looks at i tokens, so the total is 1 + 2 + … + 1,000 = 1,000 × 1,001 / 2 = 500,500, about half. Both grow with the square of the length. T16 looks at what this means when the context reaches hundreds of thousands of tokens.

</details>
