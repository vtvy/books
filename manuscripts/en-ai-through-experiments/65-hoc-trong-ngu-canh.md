In T32, GPT-3 learned from a few examples placed in the prompt without changing a single weight. That is in-context learning. How can a network whose weights are fixed “learn”? Researchers have found two explanations that can be checked by hand: a pair of attention heads that copy repeated patterns, and an attention layer that performs exactly one step of gradient descent. Which mechanism large models actually use, or how they mix them, is still an open question. [Transformers learn in-context by gradient descent paper](https://arxiv.org/abs/2212.07677)

## Induction heads

Olsson et al. in 2022 described induction heads: attention heads that complete the pattern [A][B] … [A] → [B]. It takes two heads working together. A previous-token head, in an early layer, writes into each position which token came just before it. The induction head, in a later layer, looks for positions whose previous token matches the current token, then copies the token at that position. Seeing “Harry” for the second time, it finds the first one and predicts “Potter”. The authors measure in-context learning by how much lower the loss is at the 500th token than at the 50th. During training, this does not rise gradually but jumps within a narrow window, from about 2.5 to 5 billion tokens: below 0.15 nats before, about 0.4 nats after, and the same across many model sizes. Induction heads appear at exactly that moment. For small attention-only models, the evidence is causal. For large models with MLP layers, the evidence is so far only correlational. [In-context Learning and Induction Heads paper](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)

```mermaid
%% alt: How an induction head predicts the next token. The text has Harry Potter, then Harry again. The previous-token head records that Potter follows Harry. The induction head finds the earlier Harry and copies the token after it. Result: it predicts Potter.
flowchart TD
  T[Text: Harry Potter went to school.<br>The next day Harry ...] --> P[Previous-token head:<br>at Potter, record that the previous token is Harry]
  P --> I[Induction head at the last Harry:<br>find the position whose previous token is Harry]
  I ==> C[Copy the token at that position]
  C ==> O[Prediction: Potter]
```

## One attention layer, one gradient descent step

Garg et al. in 2022 trained transformers from scratch on prompts made of pairs (x, y) from a random linear function. The model learned a new function from the examples in the prompt alone, almost as well as least squares. [What Can Transformers Learn In-Context? paper](https://arxiv.org/abs/2208.01066) Von Oswald et al. explain why. Take linear regression y ≈ w x as in T01, with N examples and loss L(w) = (1/2N) Σ (w xᵢ − yᵢ)². Starting from w = 0, one gradient descent step as in T02 gives w₁ = (η/N) Σ yᵢ xᵢ. The prediction for a new input x_q is ŷ = (η/N) Σ yᵢ (xᵢ x_q). Read this formula again using T15: the query is x_q, the keys are xᵢ, the values are yᵢ, and the attention score is xᵢ x_q, with no softmax. So one linear attention layer can perform exactly one gradient descent step, and several layers perform several steps. When attention-only transformers are trained on regression, the weights they find match this construction. The model is running a learning algorithm inside its own forward pass.

![Line of the prediction at x = 4 by number of attention layers, from 0 to 8 layers: 3.73 after one layer, 5.72 after two, 6.79 after three, approaching the correct answer 8.](hinh/t65-hoc-trong-ngu-canh.svg)

Both explanations are rigorously shown on small models and simple tasks. Real language models use softmax, have MLP layers and process language rather than regression. Current theory cannot yet say which mechanism they use for each kind of task, much like the limits of interpretation in T33.

### Exercise T65-E1 · Two calculations, one result

Three examples in the prompt: (1, 2), (2, 4), (3, 6). Learning rate η = 0.1, starting from w = 0. Compute w₁ after one gradient descent step and the prediction at x_q = 4. Then compute it again the attention way: the score xᵢ x_q for each example, the weighted sum of the values, times η/N.

<details>
<summary>Solution T65-E1</summary>

Σ yᵢ xᵢ = 2 + 8 + 18 = 28. w₁ = 0.1 × 28 / 3 ≈ 0.933. Prediction 0.933 × 4 ≈ 3.73. The attention way: the scores are 1 × 4 = 4, 2 × 4 = 8, 3 × 4 = 12. The weighted sum is 2 × 4 + 4 × 8 + 6 × 12 = 112. Times 0.1 / 3 gives ≈ 3.73. Both ways give the same number, because they are the same calculation written in two forms.

</details>

### Exercise T65-E2 · More layers, more steps

The second layer takes the next step: w₂ = w₁ + (η/N) Σ (yᵢ − w₁ xᵢ) xᵢ. Compute w₂ and the prediction at x = 4. Given w_t = 2 × (1 − 0.533^t), how many layers are needed at least for the prediction to be within 1% of the answer 8? What if η = 3/14?

<details>
<summary>Solution T65-E2</summary>

Σ xᵢ² = 14, so w₂ = 0.933 + (0.1 / 3) × (28 − 14 × 0.933) ≈ 0.933 + 0.498 = 1.431. Prediction ≈ 5.72. We need 0.533^t < 0.01, so t > ln 0.01 / ln 0.533 ≈ 4.61 / 0.629 ≈ 7.3, hence 8 layers: the prediction is ≈ 7.95, off by about 0.65%. With η = 3/14: w₁ = (3/14) × 28 / 3 = 2, exact after a single step. Von Oswald et al. found that transformers learn to adjust the step like this, so they do better than plain gradient descent.

</details>

### Exercise T65-E3 · Reading nats

Loss is measured in nats, that is, natural logarithms. A gap of 0.4 nats means the probability the model gives the correct token at position 500 is about e^0.4 times larger than at position 50. Compute e^0.4 and e^0.15. Why is causal evidence on small models not enough to conclude anything about large models?

<details>
<summary>Solution T65-E3</summary>

e^0.4 ≈ 1.49 and e^0.15 ≈ 1.16. After the jump, the model predicts tokens late in a passage about 1.49 times better than early ones, compared with 1.16 times before, as a geometric mean. In small models, switching off the induction heads sharply reduces in-context learning, which is causal evidence. In large models, the authors have so far only seen the two appear at the same time. As in T09, appearing together does not prove that one causes the other.

</details>
