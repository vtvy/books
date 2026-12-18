T19 measured hallucination and calibration. This chapter asks a harder question: can hallucination be removed completely? Two papers by Kalai et al. answer with statistics. First, a well-calibrated language model must make things up at a minimum rate for a certain kind of fact. Second, the grading methods common today reward guessing. [Calibrated Language Models Must Hallucinate paper](https://arxiv.org/abs/2311.14648)

## A statistical limit

Some facts are “arbitrary”: they cannot be derived from any rule, such as the birthday of an ordinary person. In 2023, Kalai and Vempala proved that for this kind of fact, a pretrained and calibrated model will hallucinate with a probability close to the Good-Turing estimate. That is the number of facts that appear exactly once in the data, divided by the total number of mentions of facts of that kind. This conclusion holds even when the training data contains no errors at all.

For example, the data has 10,000 mentions of birthdays, and 2,000 people are mentioned exactly once. The Good-Turing estimate is 2,000 / 10,000 = 20%. A well-calibrated model will make things up about 20% of the time when writing about birthdays of this kind. The intuitive reason: if many people appear only once, there must be many more people who have not appeared at all, and a calibrated model must set aside probability for them. On the other hand, there is no statistical reason that forces a model to make up facts that appear many times. To reduce hallucination on rare facts, more training is needed after pretraining, for example teaching the model to say “I don’t know”.

## Grading that rewards guessing

In 2025, Kalai, Nachum, Vempala and Zhang pointed out another cause. Most tests are graded right or wrong, and “I don’t know” scores 0 points. If the model guesses with probability p of being right, the expected score is p, which is always greater than 0. So the best strategy for the leaderboard is to always guess. The authors propose stating a threshold t clearly in the instructions: a right answer scores 1 point, a wrong answer loses t / (1 − t) points, and “I don’t know” scores 0 points. The expected score when answering is p − (1 − p) × t / (1 − t), which is greater than 0 if and only if p > t. [Why Language Models Hallucinate paper](https://arxiv.org/abs/2509.04664)

![Two lines of expected score against confidence p. With “right/wrong only” grading, the line rises from 0 to 1 and always stays above the “I don’t know” level of 0. With a penalty of 3 points, t = 0.75, the line rises from −3 to 1 and crosses the 0 level at p = 0.75.](hinh/t39-cham-diem.svg)

```mermaid
%% alt: Deciding to answer when there is a threshold t. The model gets a question and estimates the probability p that its answer is right. If p is above t, it answers. If not, it says I don’t know and gets 0 points instead of risking a loss of t over 1 minus t points.
flowchart TD
  Q[Question] --> P[Estimate p,<br>the chance of being right] --> D{p > t?}
  D -->|yes| A([Answer])
  D -.->|no| N([Say “I don’t know”, 0 points])
```

### Exercise T39-E1 · The Good-Turing estimate

The data has 50,000 mentions of birthdays, and 6,000 people are mentioned only once. Estimate the minimum hallucination rate. What if more data brings this to 100,000 mentions and the number of people mentioned only once falls to 4,000?

<details>
<summary>Solution T39-E1</summary>

6,000 / 50,000 = 12%. After adding data: 4,000 / 100,000 = 4%. More data lowers this limit when it turns rare facts into facts that are mentioned many times. But for truly rare facts, such as the birthday of someone few people know, the limit remains.

</details>

### Exercise T39-E2 · Answer or say “I don’t know”

The model believes its answer is right with probability 0.6. Calculate the expected score of answering under right-or-wrong grading, penalty grading with t = 0.5, and penalty grading with t = 0.75. In each case, should it answer or say “I don’t know”?

<details>
<summary>Solution T39-E2</summary>

Right or wrong: 0.6, so answer. t = 0.5, a penalty of 1 point: 0.6 − 0.4 = 0.2, so it should still answer. t = 0.75, a penalty of 3 points: 0.6 − 0.4 × 3 = −0.6, so say “I don’t know”. With a clearly stated threshold t, a well-calibrated model only needs to compare p with t.

</details>

### Exercise T39-E3 · Two models on a leaderboard

Model A answers every question, 70% right and 30% wrong. Model B answers 60% of the questions with 95% accuracy, that is 57% right and 3% wrong, and says “I don’t know” to the rest. Calculate the scores of the two models under right-or-wrong grading and under penalty grading with t = 0.75.

<details>
<summary>Solution T39-E3</summary>

Right or wrong: A scores 70% and B scores 57%, so A comes first. With a penalty of 3 points: A scores 0.70 − 0.30 × 3 = −0.20. B scores 0.57 − 0.03 × 3 = 0.48. B comes first. The grading method decides which model counts as better, and right-or-wrong grading pushes development teams towards models that guess.

</details>
