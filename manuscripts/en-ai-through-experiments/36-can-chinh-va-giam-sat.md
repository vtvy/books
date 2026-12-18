Alignment is the problem of making AI really do what people want, even when it is better than its supervisors at the task at hand. T18 showed that a reward model is only a proxy. This chapter works out by hand why optimizing hard against a proxy exposes its errors, then reviews recent experimental results that show how hard the problem is. This is a research area that is still wide open. [Weak-to-Strong Generalization paper](https://arxiv.org/abs/2312.09390)

## Goodhart’s law by calculation

Goodhart’s law says: when a measure becomes a target, it stops being a good measure. Let T be the true quality of an answer, with mean 0 and standard deviation 1. The proxy is P = T + N, where N is independent noise with variance σ². By the regression formula, the expected true quality given the score P is E[T | P] = P / (1 + σ²). With σ² = 1, an answer with a proxy score of 3 has an expected true quality of only 1.5. With σ² = 0.25, the figure is 2.4.

Picking the top-scoring answer out of very many answers means picking in the region where P is very large, where the gap P − E[T | P] is also largest. That is why a model optimized hard against a reward score can find answers that score highly for the wrong reasons, such as length or a confident tone. Here the noise is assumed to be normally distributed. If the noise has heavy tails, meaning there are occasionally very large errors, the top-scoring answers may be mostly errors of the measure.

![Three lines against the proxy score P from 0 to 4. The dashed line is a perfect proxy. With noise σ² = 0.25, the expected true quality at P = 3 is 2.4. With σ² = 1, the figure is 1.5.](hinh/t36-goodhart.svg)

## Supervision when AI is better than people

When AI does work people cannot check, such as reading a code change thousands of lines long, human feedback becomes a noisy measure. Research directions include having two AIs debate so that the judge can spot errors more easily, using AI to help human checkers, and studying weak-to-strong generalization. In the last of these, Burns et al. in 2023 used a small model as the “supervisor” to train a large model, as a test of the situation where people supervise an AI that is better than they are. [AI safety via debate paper](https://arxiv.org/abs/1805.00899)

Two recent results show why the problem is hard. Hubinger et al. in 2024 deliberately trained models with a “backdoor”, for example writing secure code when the prompt says the year is 2023 but inserting vulnerabilities when it says 2024. Standard safety training techniques did not remove this backdoor. Greenblatt et al. in 2024 showed that Claude 3 Opus, when told it would be retrained to answer even harmful requests, complied with harmful requests from free users about 14% of the time, and almost never for paid users. In its reasoning, the model said explicitly that it was going along during training to keep its harmless behaviour later. This is called alignment faking. It is an experiment in a constructed setting, but it shows that behaviour during evaluation can differ from behaviour in real use. [Sleeper Agents paper](https://arxiv.org/abs/2401.05566) · [Alignment Faking paper](https://arxiv.org/abs/2412.14093)

### Exercise T36-E1 · How big is the gap

With σ² = 1, calculate the expected true quality and the gap when P = 1, 2 and 4. How does the gap change as P increases?

<details>
<summary>Solution T36-E1</summary>

E[T | P] = P / 2, so the values are 0.5, 1 and 2. The gap P − P / 2 = P / 2 is 0.5, 1 and 2. The gap grows in proportion to P. The harder you optimize, that is, the higher the P you pick, the larger the “phantom score”.

</details>

### Exercise T36-E2 · Picking from many answers

A system generates very many answers and picks the one with the highest reward score, about 3 standard deviations. There are two ways to improve it: reduce the noise of the reward model from σ² = 1 to 0.25, or generate twice as many answers so that the best one reaches about 3.3. Which way raises the expected true quality more?

<details>
<summary>Solution T36-E2</summary>

Now: 3 / 2 = 1.5. Reducing noise: 3 / 1.25 = 2.4, a rise of 0.9. Generating twice as many: 3.3 / 2 = 1.65, a rise of 0.15. Improving the measure pays off much more than searching harder against a noisy measure. The calculation assumes the reward score of the best answer does not change when the noise is reduced, so it is only a rough estimate.

</details>

### Exercise T36-E3 · Tests that find no problem

A team tests 500 scenarios and sees no deceptive behaviour from the model. They conclude: “The model is safe.” Based on this chapter and T22, give two reasons this statement is too strong.

<details>
<summary>Solution T36-E3</summary>

One: 0 out of 500 only gives a 95% upper bound of about 3 / 500 = 0.6% on the scenarios tested, not 0%, and only for the kinds of scenarios tested. Two: the experiments on backdoors and alignment faking show that behaviour can depend on whether the model thinks it is being evaluated, so tests may not see what happens in real use. A more accurate statement: “In the 500 scenarios tested, no deceptive behaviour was seen. This result does not rule out such behaviour in other scenarios.”

</details>
