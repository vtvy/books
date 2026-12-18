T53 stopped at IMO 2024, when the system needed people to translate the problems into Lean and took up to three days for one problem. A year later, the result changed clearly. At IMO 2025, an advanced version of Gemini Deep Think reached gold-medal standard while working entirely in natural language, within the exam time. This chapter compares the two years and works out by hand the new question that arises: who grades proofs written in words. [Google DeepMind’s post on Gemini Deep Think at IMO 2025](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)

## From Lean to natural language

In 2025, the model read the official problems directly, wrote its proofs in words, and finished within the 4.5-hour limit of each exam session. It fully solved 5 of the 6 problems, scoring 35 out of 42 points. Its work was officially graded by the IMO coordinators. About 8% of contestants win a gold medal each year. Compared with 2024: there is no longer a step of translating into Lean, the time went from several days to a few hours, and the score went from 28 to 35. The AI Index 2026 records two things side by side: AI won an IMO gold medal, but still cannot reliably read the time on a clock. [AI Index 2026, Stanford HAI](https://hai.stanford.edu/ai-index/2026-ai-index-report)

## Who grades the proofs

Dropping Lean means dropping the certain checker in T53. Proofs in words must be graded by people, and good graders are few. Luong et al. in 2025 built IMO-Bench to measure and grade automatically: IMO-AnswerBench has 400 problems with short answers, IMO-ProofBench grades proofs against detailed guidelines, and IMO-GradingBench has 1,000 human gradings. The model scored 80.0% on AnswerBench and 65.7% on the advanced part of ProofBench, 42.4 points more than the best non-Gemini model on this part. According to the AI Index 2026, the autograder’s scores matched the experts’ scores with a Pearson correlation of 0.96 on the basic part and 0.93 on the advanced part. The authors still advise human checking when the result matters. [Towards Robust Mathematical Reasoning paper](https://arxiv.org/abs/2511.01846)

```mermaid
%% alt: Two ways to check a proof. The formal path: translate the problem into Lean, the model writes a Lean proof, and the Lean checker gives a certain result. The natural language path: the model reads the problem directly, writes a proof in words, an autograder gives a score close to the experts’, and a person checks again when the result matters.
flowchart TD
  P[Official problem] --> F[Translate into Lean]
  F --> L[Lean proof]
  L ==> K[Lean checker:<br>correct or rejected]
  P --> N[Proof in words]
  N --> A[Autograder:<br>correlation 0.93 to 0.96 with experts]
  A -.->|result matters| H[Person checks again]
```

### Exercise T57-E1 · Two years, two numbers

Calculate the share of points in 2024 and in 2025. Each problem is worth at most 7 points: how many problems did the system fully solve each year? If in 2024 it took up to 72 hours for one problem, how many times shorter is the 4.5-hour limit of 2025?

<details>
<summary>Solution T57-E1</summary>

2024: 28 / 42 ≈ 66.7%, that is 4 problems fully solved. 2025: 35 / 42 ≈ 83.3%, that is 5 problems fully solved. 72 / 4.5 = 16 times. In 2025 the system also read the problems itself, so the comparison with contestants is much fairer than the one discussed in T53-E2.

</details>

### Exercise T57-E2 · What a correlation of 0.96 means

The square of the correlation coefficient tells how much of the variation in the experts’ scores is explained by the autograder. Calculate it for r = 0.96 and r = 0.93. Does a high correlation guarantee that the grader is right on each problem?

<details>
<summary>Solution T57-E2</summary>

0.96² ≈ 0.92 and 0.93² ≈ 0.86. The grader explains about 92% and 86% of the variation in the experts’ scores. A high correlation only says that the two sets of scores move together overall. It does not guarantee that each proof is graded correctly: a grader can be right on average and still grade some proofs wrongly, especially proofs with subtle errors. That is why people still check again when the result matters.

</details>

### Exercise T57-E3 · Slipping through at scale

A model writes 1,000 proofs, of which 30% contain errors. The autograder wrongly accepts 2% of the proofs with errors. How many wrong proofs are accepted? How does this compare with the Lean checker?

<details>
<summary>Solution T57-E3</summary>

Proofs with errors: 0.3 × 1,000 = 300. Wrongly accepted: 0.02 × 300 = 6. With the Lean checker, this number is 0, as long as the Lean statement is translated correctly. This is the trade-off between the two paths: natural language is fast and needs no translation, but the checker is not certain. If accepted proofs are used for further training, as in T53, those 6 wrong proofs may teach the model subtle errors.

</details>
