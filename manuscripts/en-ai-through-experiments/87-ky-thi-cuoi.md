T35 and T58 show that benchmarks saturate very quickly: leading models now score over 90% on MMLU, so that benchmark can no longer tell them apart. To keep measuring, research groups build exams so hard that experts themselves need hours. This chapter looks at two such exams, Humanity's Last Exam and FrontierMath, and works out by hand why their scores must be read with care. [Humanity's Last Exam paper](https://arxiv.org/abs/2501.14249)

## Humanity's Last Exam

Humanity's Last Exam, released in January 2025, has 2,500 questions across dozens of subjects, including mathematics, the humanities and the natural sciences, written by experts around the world. About 14% of questions require reading an image too, 24% are multiple-choice, and the rest need an exact answer. Each question has one clear answer that can be graded automatically but cannot be looked up quickly online. Questions were filtered using the models themselves: the authors logged over 70,000 attempts, and only about 13,000 questions that stumped the models went on to expert review. Besides the score, they also made models state a confidence from 0% to 100% to measure calibration as in T19; at launch, every model’s calibration error was above 70%, meaning models answered wrongly yet with great confidence. On the authors’ leaderboard, GPT-4o scores 2.7%, o1 8.0%, GPT-5 25.3% and Gemini 3 Pro 38.3%. But the exam itself has errors: rechecking estimated the rate at which experts disagree with the answer at 15.4% on the public set, and about 18% in the biology, chemistry and health part.

![Accuracy and calibration error on Humanity's Last Exam: GPT-4o 2.7% and 89%, o1 8.0% and 83%, Gemini 2.5 Pro 21.6% and 72%, GPT-5 25.3% and 50%, Gemini 3 Pro 38.3% and 57.2%.](hinh/t87-ky-thi-cuoi.svg)

## FrontierMath

FrontierMath, released by Epoch AI in November 2024, consists of hundreds of new, never-published problems spanning the branches of modern mathematics. A typical problem takes a researcher in the field several hours, some take days. Answers are checked automatically, and because the problems are unpublished they are hard to leak into training data as in T35. At launch, the best model solved under 2%. Tiers 1 to 3 range from undergraduate problems to exploratory problems suited to a graduate student, while Tier 4 is research-level mathematics. As models improved, Epoch added a set of real open problems whose solutions can be checked by computer, and a set of Erdős problems still open as of August 2026, connecting to T62. When closed exams with known answers saturate too, how to measure ability reliably at the edge of knowledge remains an open question. [Epoch AI FrontierMath page](https://epoch.ai/frontiermath)

```mermaid
%% alt: The hardest exams. Older benchmarks such as MMLU saturate above 90%. Humanity's Last Exam has 2,500 questions filtered using the models themselves; scores rise from 2.7% to 38.3% but models stay overconfident, and about 15% of answers are disputed by experts. FrontierMath consists of new problems that take experts hours; at launch AI solved under 2%, and it has since expanded to real open problems.
flowchart TD
  M[MMLU saturated above 90%] --> H[Humanity's Last Exam:<br>2,500 questions filtered with models]
  M --> F[FrontierMath:<br>new problems, hours for an expert]
  H --> C[Scores 2.7% to 38.3%,<br>still overconfident]
  H ==> E[About 15% of answers disputed]
  F --> L[At launch AI solved under 2%]
  F ==> O[Adds real open problems and Erdős problems]
```

### Exercise T87-E1 · Calibration error

A model answers 100 questions, stating 80% confidence on each, but gets only 10 right. The calibration error for this group is the difference between average confidence and accuracy. Compute it. What if the model stated 10% confidence on every question? Does its score change?

<details>
<summary>Solution T87-E1</summary>

Average confidence 0.8, accuracy 0.1, error |0.8 − 0.1| = 0.7, that is 70%, just the level the authors saw at launch. Stating 10%: error |0.1 − 0.1| = 0, perfect calibration. The score does not change; it is still 10%. Calibration and accuracy are different things: a model that knows it does not know is more useful than one that is wrong and confident, as T19 and T39 showed.

</details>

### Exercise T87-E2 · The exam’s ceiling

On the public set of 2,500 questions, experts disagree with about 15.4% of the answers. How many questions is that? If those questions cannot be graded reliably, what is roughly the highest reliable score? What percentage of that ceiling is Gemini 3 Pro’s 38.3%?

<details>
<summary>Solution T87-E2</summary>

2,500 × 0.154 = 385 questions. The reliable ceiling is about 100% − 15.4% = 84.6%. 38.3 / 84.6 ≈ 45%. As scores approach 85%, the remaining gap may be only the exam’s errors, not the model’s. As T58 warned, reading any benchmark score always means asking where the benchmark itself is wrong.

</details>

### Exercise T87-E3 · Scoring below chance

24% of the questions are multiple-choice with at least five options. A model that guesses randomly on the multiple-choice part and gets every exact-answer question wrong scores about how much? GPT-4o scored only 2.7%. Why can a model score below chance?

<details>
<summary>Solution T87-E3</summary>

Random guessing with five options is right 20% of the time, so the score is about 0.24 × 20% = 4.8%. GPT-4o scored 2.7%, lower. The reason is that the questions were filtered using those very models: a multiple-choice question was kept only if it fooled nearly every model used for filtering, so the exam was chosen exactly where they tend to fail. So the launch scores are low partly because of how questions were chosen, and the authors also note that small changes near 0 say little about progress.

</details>
