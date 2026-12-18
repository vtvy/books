T18 said that a model is optimized to get a high reward score without drifting too far from the original model, and T27 said that reasoning models are rewarded when they pass a checker. This chapter works out by hand how the model is actually updated, through two popular algorithms today: GRPO, used to train the reasoning model DeepSeek-R1, and DPO, a way to learn from preference pairs without a separate reward model. [DeepSeekMath paper, which introduced GRPO](https://arxiv.org/abs/2402.03300)

## GRPO: comparing with the whole group

The idea of reinforcement learning is to raise the probability of answers that are better than usual, and to lower the probability of answers that are worse. To know what “better than usual” means, the PPO algorithm uses a second model, often as large as the main model, to predict the average reward. GRPO drops that model. For each question, it generates a group of G answers, scores each one, then compares each answer with the whole group: the advantage A = (r − mean) / standard deviation. Answers with a positive A have their probability raised, and answers with a negative A have it lowered. A KL penalty term, with coefficient β, keeps the model from drifting too far from the reference model.

In the DeepSeekMath paper, each question has G = 64 answers and β = 0.04. The reinforcement learning stage raised the GSM8K score from 82.9% to 88.2% and the MATH score from 46.8% to 51.7%. Dropping the second model saves a lot of memory during training.

```mermaid
%% alt: One round of GRPO. Take a question, and the model generates a group of answers. The checker scores each answer. Each answer is compared with the mean and standard deviation of the group to calculate its advantage. The model is updated to raise the probability of answers with a positive advantage and lower those with a negative advantage, with a KL penalty so that it does not drift far from the reference model. Then take the next question.
flowchart TD
  Q[A question] --> G[Generate G answers]
  G --> R[Checker scores<br>each answer 0 or 1]
  R --> A[Advantage A =<br>r − mean, divided by standard deviation]
  A ==> U[Update the model<br>raise answers with positive A, lower those with negative A<br>KL penalty against the reference model]
  U -.->|next question| Q
```

## DPO: learning directly from preference pairs

RLHF in T18 has two steps: train a reward model from pairs of answers where a rater preferred one, then use reinforcement learning to optimize for that score. Rafailov et al. in 2023 showed that the two steps can be merged into one simple classification problem, called DPO. For a pair with the preferred answer y_w and the rejected answer y_l, let Δ(y) = ln π(y) − ln π_ref(y), that is, how much the current model has raised the probability of y compared with the reference model. The loss is −ln σ(β × (Δ(y_w) − Δ(y_l))). This is exactly the Bradley–Terry model from T18, but with the reward score replaced by β × Δ. DPO needs no separate reward model and does not need to generate answers during training. [Direct Preference Optimization paper](https://arxiv.org/abs/2305.18290)

### Exercise T51-E1 · Advantages in a group of 4

A group of 4 answers is scored 1, 0, 0, 1. Calculate the mean, the standard deviation and the advantage of each answer. What if the scores are 1, 1, 1, 0?

<details>
<summary>Solution T51-E1</summary>

First group: mean 0.5, standard deviation 0.5, advantages +1, −1, −1, +1. Second group: mean 0.75, standard deviation √(0.75 × 0.25) ≈ 0.433. The three right answers have advantage 0.25 / 0.433 ≈ +0.58, and the wrong answer has advantage −0.75 / 0.433 ≈ −1.73. When most of the group is right, the rare wrong answer is punished hard. When most of the group is wrong, the rare right answer is rewarded strongly.

</details>

### Exercise T51-E2 · When the whole group is the same

With G = 64, calculate the advantages when 16 answers are right. What happens when all 64 answers are right, or all are wrong?

<details>
<summary>Solution T51-E2</summary>

Mean 0.25, standard deviation √(0.25 × 0.75) ≈ 0.433. Right answer: 0.75 / 0.433 ≈ +1.73. Wrong answer: −0.25 / 0.433 ≈ −0.58. When the whole group is right or the whole group is wrong, every answer equals the mean, the advantage is 0, and that question teaches the model nothing. So questions that are too easy or too hard both waste compute. The most useful questions are the ones the model gets right about half of the time.

</details>

### Exercise T51-E3 · The DPO loss

With β = 0.1, calculate the DPO loss when Δ(y_w) − Δ(y_l) is 0, 2 and 10. Explain why the loss at the start of training is always ln 2.

<details>
<summary>Solution T51-E3</summary>

Difference 0: −ln σ(0) = −ln 0.5 ≈ 0.693. Difference 2: −ln σ(0.2) ≈ −ln 0.550 ≈ 0.598. Difference 10: −ln σ(1) ≈ −ln 0.731 ≈ 0.313. At the start, the current model is exactly the reference model, so every Δ is 0 and the loss is ln 2. The loss falls when the model raises the probability of the preferred answer more than that of the rejected answer, compared with the reference model.

</details>
