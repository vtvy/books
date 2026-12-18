The scaling laws in T17 are about computation at training time. Since 2024, a new question has been: if more computation is used at answer time, can it replace part of the work of making the model bigger? Snell et al. measured this on math problems in 2024, and concluded that the answer depends on the difficulty of each question. This chapter works out by hand why. [Snell et al.’s paper](https://arxiv.org/abs/2408.03314)

## A small model that thinks long, or a large model that thinks once

Running a model with N parameters costs about 2N FLOP per token. A 500-token answer from a 98-billion-parameter model costs 2 × 9.8 × 10¹⁰ × 500 ≈ 9.8 × 10¹³ FLOP. A 7-billion-parameter model, 14 times smaller, can write 14 answers with the same amount of computation. If there is a good checker and each answer from the small model is right with probability 0.15, the probability that at least one answer is right is 1 − 0.85¹⁴ ≈ 0.90. If the large model is right only 50% of the time in one go, the small model wins. But on very hard problems, where the small model is right only 1% of the time, 14 tries give only about 13%, and the large model may win.

![Three lines of the chance that at least one sample is right against the number of samples k, from 1 to 32. A dashed line at k = 14 marks “same FLOPs as a 14× larger model”. There, the “within reach, p = 0.15” problem reaches 90%, the “hard, p = 0.05” problem about 51%, and the “very hard, p = 0.01” problem only 13%.](hinh/t46-tinh-toan-suy-luan.svg)

Snell et al. found exactly this pattern. When they allocated test-time compute according to the difficulty of each question, they were more than 4 times as efficient as taking N samples and picking the best one. In a comparison at the same number of FLOP, on problems where the small model has a meaningful success rate, test-time compute helped it beat a model 14 times larger. On problems that are too hard, increasing the model size is still more effective.

## Train once, answer many times

Test-time compute is paid for every time someone asks a question. A 7-billion-parameter model trained on 2 trillion tokens costs about 6 × 7 × 10⁹ × 2 × 10¹² = 8.4 × 10²² FLOP to train. If it answers 1 billion questions, with 14 samples of 500 tokens for each, the test-time compute is 10⁹ × 14 × 500 × 2 × 7 × 10⁹ ≈ 9.8 × 10²² FLOP, about the same as training. So developers have to balance three things: model size, the amount of training data, and the amount of computation spent on each answer. This is a very new area of research, and scaling laws for all three at once have not yet been firmly established.

### Exercise T46-E1 · The same FLOP

A large model is 8 times bigger than a small model. With the same amount of computation, how many samples can the small model take? If each sample is right with probability 0.2 and the checker is perfect, what is the probability that at least one sample is right?

<details>
<summary>Solution T46-E1</summary>

8 samples, because each token of the large model costs 8 times as much. 1 − 0.8⁸ ≈ 1 − 0.168 = 0.832. If the large model is right less than 83% of the time with one answer, the small model with a checker is the better choice.

</details>

### Exercise T46-E2 · No checker

Without a checker, the small model has to use a majority vote, as in T27. With 15 samples, each right with probability 0.6, the vote is right about 0.787 of the time. With p = 0.4, it is about 0.213. Compare this with the case of a perfect checker and the same 15 samples.

<details>
<summary>Solution T46-E2</summary>

With a checker: p = 0.6 gives 1 − 0.4¹⁵ ≈ 1.000, and p = 0.4 gives 1 − 0.6¹⁵ ≈ 0.9995. Without a checker: 0.787 and 0.213. The checker makes a very large difference. That is why test-time compute works best in math and programming, where answers can be checked.

</details>

### Exercise T46-E3 · When inference costs more than training

For the model in this chapter, each question uses 14 samples of 500 tokens. How many questions must be answered for the total test-time compute to be twice the training compute? What if only 1 sample is used for each question?

<details>
<summary>Solution T46-E3</summary>

Each question costs 14 × 500 × 2 × 7 × 10⁹ = 9.8 × 10¹³ FLOP. Twice the training compute is 1.68 × 10²³ FLOP, which is about 1.7 billion questions. With 1 sample, each question costs 7 × 10¹² FLOP, so about 24 billion questions are needed. For a widely used model, the cost of answering can exceed the cost of training, as in the electricity chapter in T34.

</details>
