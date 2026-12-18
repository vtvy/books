Chatbots sometimes invent a quotation, a figure or a paper that does not exist, in the same confident tone they use when they are right. This is called hallucination. A good model is not one that is never wrong, but one that knows when it might be wrong. This chapter measures the calibration of a model on a simulated dataset, and works out when it should answer “I’m not sure”. [Hallucination (artificial intelligence), English Wikipedia](https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence))

## Calibration and ECE

A model is well calibrated if, among the answers it gives with 80% confidence, about 80% are right. To check this, group the answers by confidence level and compare the real accuracy with the confidence. Guo et al. showed in 2017 that many modern neural networks are overconfident, and used the expected calibration error, ECE, to measure it. ECE is the weighted average of the gap |accuracy − confidence| across the groups. [Guo et al.’s paper](https://arxiv.org/abs/1706.04599)

The simulated set has 200 questions in four groups. The 55% confidence group has 40 questions, 22 right, or 55%. The 70% group has 50 questions, 30 right, or 60%. The 85% group has 60 questions, 42 right, or 70%. The 95% group has 50 questions, 38 right, or 76%. ECE = (40 × 0 + 50 × 0.10 + 60 × 0.15 + 50 × 0.19) / 200 = 23.5 / 200 ≈ 0.12. The model is overconfident, and the more confident it is, the larger the gap.

![Reliability diagram. The dashed line is perfect calibration. The model’s four points at 55%, 60%, 70% and 76% all lie below that line, with the gap growing.](hinh/t19-bieu-do-tin-cay.svg)

## When to decline to answer

If the model answers only when it is at least 80% confident and says “not sure” to the rest, it answers 110 questions and gets 80 right, or 72.7%. If it answers everything, it gets 132 of 200 right, or 66%. Declining lowers coverage to 55%, but raises the accuracy of the answers it does give.

The scoring rule decides whether a model learns to guess or to admit uncertainty. If a test gives 1 point for a right answer and 0 points for a wrong answer or for “I don’t know”, guessing always pays, even with only a 30% chance of being right. If a wrong answer loses 1 point, guessing with probability p of being right has an expected score of p − (1 − p) = 2p − 1. This is positive only when p > 0.5. To make a model invent less, stop rewarding blind guessing, both in training and in evaluation.

### Exercise T19-E1 · The gap in each group

Calculate the gap between confidence and accuracy in each group. Which group contributes most to the ECE?

<details>
<summary>Solution T19-E1</summary>

The gaps are 0, 0.10, 0.15 and 0.19. The weighted contributions are 0, 5, 9 and 9.5 out of 200. The 95% group contributes most, even though the 85% group has more questions. This is the most dangerous group: users trust the most confident answers most, yet nearly a quarter of them are wrong.

</details>

### Exercise T19-E2 · Lowering the threshold

If the model answers when it is at least 70% confident, what are the coverage and the accuracy? Compare with the 80% threshold.

<details>
<summary>Solution T19-E2</summary>

The 70%, 85% and 95% groups have 160 questions, with 30 + 42 + 38 = 110 right. Coverage is 80%, accuracy 110 / 160 ≈ 68.8%. The 80% threshold gives 55% coverage and 72.7% accuracy. A lower threshold answers more but gets more wrong. Choose the threshold by the cost of a wrong answer compared with an unanswered question.

</details>

### Exercise T19-E3 · Checking a citation

A chatbot answers a medical question and cites “a 2019 study in a major journal”, with the authors’ names. Give three steps to check before using this information.

<details>
<summary>Solution T19-E3</summary>

One: search for the paper by title and year in an academic search engine or on the journal’s website, and see whether it exists. Two: if it does, read the abstract to see whether it says what the chatbot says, including the sample size and the population studied. Three: for a medical question, compare with guidance from a health authority or ask a health professional. A confident tone is not evidence. A system with retrieval, as in T20, helps reduce invention, but you still have to open the source and check.

</details>
