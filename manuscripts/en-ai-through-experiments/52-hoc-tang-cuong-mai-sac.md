Reinforcement learning (RL) with a checker, as in T27 and T51, makes reasoning models clearly better. But does it teach the model new ways of reasoning, or does it only make the model pick, more often, the right ways it already knew? Yue et al. in 2025 answered this question with pass@k at very large k. This chapter reads their results and works out by hand why the curves cross. [Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? paper](https://arxiv.org/abs/2504.13837)

## Two curves that cross

pass@1 measures the probability of being right on the first try. pass@k with a large k measures something else: which problems the model can solve if it is allowed many tries. The authors compared the base model Qwen2.5-7B with itself after RL with GRPO. On MATH500, pass@1 rose from 34.5% to 74.4%, but pass@256 hardly changed: 96.2% against 97.2%. On the Omni-MATH test set, pass@1 rose from 10.2% to 25.1%, while pass@256 fell slightly, from 69.1% to 68.3%. The results were similar for five other RL algorithms.

The authors’ explanation: RL makes the model focus on right solutions it could already generate, so it is right on the first try more often. But it does not widen the set of problems the model can solve. It can even narrow that set, because the model tries rare approaches less often. By contrast, the authors found that distillation from a stronger teacher model, as in T47, can bring in new ways of reasoning.

![Two pass@k curves against the number of tries k from 1 to 256 on a log scale, for four assumed problems. The model after RL starts higher, at about 45%, but stops at 50%. The base model starts at about 32% and rises to nearly 98%. The two curves cross near k = 4.](hinh/t52-mai-sac.svg)

## Why this is an open question

This result holds for the training methods and scales the authors tried. They concluded that current methods do not yet use the full potential of RL, and suggested directions such as training for longer or interacting with an environment over many turns. Whether RL creates new abilities is still being debated. The practical lesson: when you read a result, ask whether it measures pass@1 or pass@k at a large k, because the two numbers answer two different questions.

### Exercise T52-E1 · Working out the crossing by hand

A base model solves four problems with per-try success probabilities 0.9, 0.3, 0.05 and 0.01. After RL, the probabilities are 0.99, 0.8, 0 and 0. Calculate the average pass@1 and pass@256 of each model using 1 − (1 − p)ᵏ.

<details>
<summary>Solution T52-E1</summary>

pass@1 is the average of the p values: base (0.9 + 0.3 + 0.05 + 0.01) / 4 = 0.315; after RL (0.99 + 0.8) / 4 ≈ 0.448. pass@256: for the base model, the first three problems are almost certainly solved, and the last one with 1 − 0.99²⁵⁶ ≈ 0.924, so the average ≈ (1 + 1 + 1 + 0.924) / 4 ≈ 0.981. The model after RL surely solves the first two problems and never solves the last two, so its average is 0.5. The model that wins at k = 1 loses at k = 256.

</details>

### Exercise T52-E2 · Reading the Omni-MATH figures

From the Omni-MATH figures above, calculate the change in pass@1 and pass@256 after RL. If a product gives the user only one answer, which number matters more? What if there is an automatic checker and 256 tries are allowed?

<details>
<summary>Solution T52-E2</summary>

pass@1 rose by 25.1 − 10.2 = 14.9 points. pass@256 fell by 69.1 − 68.3 = 0.8 points. With only one answer, pass@1 matters more, and RL helps a great deal. With a checker and many tries allowed, as in T27 and T46, the base model solves as many problems or slightly more, because it is more diverse.

</details>

### Exercise T52-E3 · What you never see, you cannot learn

GRPO in T51 can only learn from a question when the group has at least one right answer. With G = 64, calculate the probability that the group has at least one right answer when the per-try probability of being right is 0.01 and 0.001. How does this help explain the result in this chapter?

<details>
<summary>Solution T52-E3</summary>

With p = 0.01: 1 − 0.99⁶⁴ ≈ 0.47. With p = 0.001: 1 − 0.999⁶⁴ ≈ 0.062. When the model almost never finds a solution on its own, the group is nearly all wrong answers, the advantage is 0, and there is no signal to learn from. So RL mostly amplifies what the base model could already do, and rarely creates solutions it has never generated.

</details>
