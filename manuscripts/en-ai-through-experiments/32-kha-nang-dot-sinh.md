When GPT-3 came out in 2020, people saw that it could do new tasks from just a few examples in the prompt, with no extra training. After that, many reports described “emergent” abilities: a skill that is close to 0 in small models and then switches on in large models. If that is true, it is hard to predict what the next model will be able to do. This chapter works out by hand why some of those jumps may come from the way answers are scored. [GPT-3 paper](https://arxiv.org/abs/2005.14165)

## In-context learning

The GPT-3 paper is titled “Language Models are Few-Shot Learners”, meaning language models can learn from a few examples. In the prompt, you write a few pairs such as “cat → chat, dog → chien”, then “house →”, and the model fills in “maison”. No weight changes. The model uses attention from T15 to spot the pattern in the context and continue it. This is called in-context learning, and it gets clearly stronger with model size. The mechanism inside is still being studied.

## Emergence or a mirage of the metric

Schaeffer et al. in 2023 offered another explanation for the jumps. Many tests use exact match scoring: an answer scores only if it is completely right. Suppose an answer is 10 tokens long and the model gets each token right with probability p, independently. The probability of getting the whole answer right is p¹⁰. As p rises steadily from 0.5 to 0.99 with model size, p¹⁰ goes from 0.001 to 0.904. On a chart, p¹⁰ stays near 0 for a long time and then shoots up, while p rises smoothly. [Schaeffer et al.’s paper](https://arxiv.org/abs/2304.15004)

![Two curves against illustrative model size, from 10⁸ to 10¹³ parameters. Per-token accuracy rises steadily: 50%, 70%, 80%, 90%, 95%, 99%. Accuracy on all 10 tokens stays near 0, then rises to 34.9% and 90%.](hinh/t32-dot-sinh.svg)

The authors showed that when you switch to a continuous metric, such as per-token score or log probability, many jumps turn into smooth curves. This does not mean every ability is predictable. End users often care exactly about the complete answer. Some jumps are still debated. The practical lesson: when you read that “the model can suddenly do X”, ask which metric X was scored with.

### Exercise T32-E1 · Longer answers

With p = 0.9, calculate the probability of a completely right answer for answers 1, 10 and 30 tokens long. To be right 50% of the time on a 30-token answer, what does p need to be?

<details>
<summary>Solution T32-E1</summary>

0.9, 0.9¹⁰ ≈ 0.349, 0.9³⁰ ≈ 0.042. You need p³⁰ = 0.5, so p = 0.5^(1/30) ≈ 0.977. The longer the answer, the steeper and later the jump in the exact match metric.

</details>

### Exercise T32-E2 · Two metrics

Two models answer 4 questions, each answer 10 tokens long. The small model gets 6, 7, 8 and 9 tokens right. The large model gets 9, 9, 10 and 10 tokens right. For each model, calculate the exact match rate and the average share of tokens right.

<details>
<summary>Solution T32-E2</summary>

Small model: exact match 0 / 4 = 0%, tokens right (6 + 7 + 8 + 9) / 40 = 75%. Large model: exact match 2 / 4 = 50%, tokens right 38 / 40 = 95%. By exact match, the ability “switches on” from 0 to 50%. By tokens, it rises from 75% to 95%. Both are true, but they tell two different stories.

</details>

### Exercise T32-E3 · Forecasting a skill

A team wants to know whether the next model, 10 times larger, will be able to solve a multi-step problem. The current exact match rate is 2%. What extra measure should they track to forecast better?

<details>
<summary>Solution T32-E3</summary>

Track a continuous metric alongside it: the probability the model gives to the right answer, the share of correct steps in the solution, or partial credit. If these metrics rise steadily across many sizes, you can extrapolate and then convert back to an exact match rate. For example, if the problem needs 10 steps and each step is right with probability 0.68, then 0.68¹⁰ ≈ 0.02. If each step rises to 0.85, the exact match rate will be about 0.85¹⁰ ≈ 0.20. The forecast can still be wrong if the trend breaks.

</details>
