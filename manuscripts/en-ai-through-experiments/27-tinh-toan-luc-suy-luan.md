Since 2024, “reasoning models” such as OpenAI's o1 series, DeepSeek-R1 or Claude in extended thinking mode write out a long chain of reasoning before they answer. The common idea is to use more computation at answer time, not only at training time. This chapter works out two ways of using more computation: taking many samples and voting, and taking many samples and checking them with an automatic checker. Then it looks at how reinforcement learning teaches a model to reason. [Chain-of-thought paper](https://arxiv.org/abs/2201.11903)

## Step-by-step reasoning and voting

Wei et al. showed in 2022 that just giving a few examples with step-by-step solutions makes large enough models much better at math word problems. In the same year, Wang et al. proposed self-consistency: take many different chains of reasoning for the same question, then pick the answer that appears most often. [Self-consistency paper](https://arxiv.org/abs/2203.11171)

Suppose each sample is right with probability p, independently of the others, and there is only one competing wrong answer. With 5 samples, the majority is right when at least 3 samples are right. With p = 0.6, this probability is C(5,3) × 0.6³ × 0.4² + C(5,4) × 0.6⁴ × 0.4 + 0.6⁵ ≈ 0.683. With 15 samples, it rises to about 0.787. But if p = 0.4, voting makes the result worse: 5 samples give only 0.317. Voting amplifies the existing tendency. Right becomes more right, and wrong becomes more wrong.

![Three curves of the accuracy of majority voting by number of samples from 1 to 31. With p = 0.6, the curve rises from 60% to 68% at 5 samples and 79% at 15 samples. With p = 0.5, the curve stays flat at 50%. With p = 0.4, the curve falls to 32% and then 21%.](hinh/t27-bo-phieu.svg)

## Checkers and reinforcement learning

For problems that can be checked automatically, such as code with a test suite or math with a final answer, we do not need voting. One sample that passes the checker is enough. If each sample is right with probability p, the probability that at least one of k samples is right is 1 − (1 − p)ᵏ. Chen et al. called this measure pass@k in 2021 when evaluating models that write code. With p = 0.2 and k = 10, pass@10 ≈ 0.89. [Codex paper](https://arxiv.org/abs/2107.03374)

The checker can also be used for training. The model tries to solve many problems and is rewarded when its answer passes the checker, and reinforcement learning pushes the model towards chains of reasoning that lead to correct answers. The DeepSeek team reported in 2025 that with this kind of reinforcement learning alone, without people writing example reasoning, the model developed behaviors on its own such as checking its work again and changing direction when stuck. [DeepSeek-R1 paper](https://arxiv.org/abs/2501.12948) This approach is strongest in math and programming, where right and wrong can be checked. For tasks with no clear checker, such as writing or giving advice, it is harder to apply. Long chains of reasoning also cost tokens: 8,000 tokens of thinking at an assumed price of $15 per million output tokens is $0.12 for one question.

```mermaid
%% alt: The reinforcement learning loop with a checker. For each problem, the model writes several solutions. The checker grades each one: right gets reward 1, wrong gets 0. The rewards update the weights, and the updated model tries problems in the next round.
flowchart TD
  A[Problem] --> B[Model writes<br>8 solutions] --> C{Passes the checker?}
  C -->|right| D([Reward 1])
  C -.->|wrong| E([Reward 0])
  D ==> F[Update the weights]
  E --> F
  F -->|next round| B
```

### Exercise T27-E1 · Voting with three samples

With p = 0.7 and 3 samples, calculate the probability that the majority is right. Compare it with one sample.

<details>
<summary>Solution T27-E1</summary>

The majority is right when at least 2 samples are right: 3 × 0.7² × 0.3 + 0.7³ = 0.441 + 0.343 = 0.784. One sample is right with probability 0.70, and three samples with voting are right with probability 0.784. In return, you pay for three times as many tokens.

</details>

### Exercise T27-E2 · Estimating pass@k from data

Chen et al. estimate pass@k from n samples, of which c are right, as 1 − C(n − c, k) / C(n, k). With n = 20 and c = 3, calculate pass@5. Compare it with the formula 1 − (1 − p)⁵ when p = 3/20.

<details>
<summary>Solution T27-E2</summary>

C(17, 5) = 6,188 and C(20, 5) = 15,504, so pass@5 ≈ 1 − 0.399 = 0.601. The independence formula gives 1 − 0.85⁵ ≈ 0.556. Chen's estimate computes the probability that, when 5 of the 20 samples already drawn are chosen, at least one of them is right. It is an unbiased estimate. Plugging an estimated p into 1 − (1 − p)ᵏ is biased low, and here it also gives the lower figure.

</details>

### Exercise T27-E3 · When to pay extra for thinking

A question answered directly costs 500 output tokens and is right 60% of the time. Turning on thinking mode costs 8,000 more tokens and is right 85% of the time. The assumed price is $15 per million output tokens. Each wrong answer causes $2 of damage. Should thinking mode be turned on?

<details>
<summary>Solution T27-E3</summary>

Answering directly: the token cost is $0.0075, the expected damage is 0.40 × 2 = $0.80, and the total is about $0.81. With thinking: the token cost is 8,500 × 15 / 10⁶ ≈ $0.128, the expected damage is 0.15 × 2 = $0.30, and the total is about $0.43. It should be turned on. If a wrong answer causes only $0.20 of damage, the result reverses: 0.0875 against 0.158, and answering directly is cheaper.

</details>
