T27 and T46 showed that a checker makes reasoning models much stronger. In mathematics, the strongest checker is a formal proof: a proof written in a language such as Lean, which a program checks step by step with certainty. In 2024, two systems from Google DeepMind, AlphaProof and AlphaGeometry 2, reached silver-medal level at the International Mathematical Olympiad (IMO). This chapter works through that result by hand, and why a formal checker matters. [Google DeepMind’s post on AlphaProof and AlphaGeometry 2](https://deepmind.google/discover/blog/ai-achieves-silver-medal-standard-solving-international-mathematical-olympiad-problems/)

## The result at IMO 2024

People first translated the problems into Lean by hand. AlphaProof solved two algebra problems and one number theory problem, including the hardest problem of the contest, which only five contestants solved. AlphaGeometry 2 solved the geometry problem in 19 seconds after receiving its formalized version. In total it solved four of the six problems, each with full marks, for 28 out of 42 points. The gold-medal threshold that year was 29 points, and 58 of the 609 contestants reached it. Contestants sit the exam in two sessions of 4.5 hours each. The system solved one problem in a few minutes, but took up to three days for others.

AlphaProof learned by proving or disproving millions of statements by itself over several weeks before the contest. Each proof confirmed by Lean was then used to train the model further. This is the RL loop with a checker from T27, but here the checker never accepts a wrong proof.

```mermaid
%% alt: The learning loop of AlphaProof. A problem written in words is translated into a Lean statement. The model proposes proof steps. The Lean checker checks each step. If the proof is complete and right, it is used to retrain the model. If it is wrong, the model looks for another approach.
flowchart TD
  P[Problem in words] --> F[Translate into a Lean statement]
  F --> M[Model proposes<br>proof steps]
  M --> L{Lean checker}
  L ==>|fully right| T[Retrain the model]
  L -.->|wrong| M
  T --> N([Next problem])
```

## A certain checker and the remaining gap

A proof written in words can have small errors that a grader misses, like the hallucinations in T19 and T39. A Lean proof is either right or rejected. This is what the planning tasks in T49 lacked: the language model proposes, and a program checks with certainty. The remaining gap moves to the translation step. If the Lean statement is a wrong translation of the problem, the proof is fully right but proves something else. At IMO 2024, this translation step was still done by people.

### Exercise T53-E1 · Reading the scores

Each IMO problem is worth at most 7 points. Why do 28 points mean four problems were fully solved? What percentage of contestants won a gold medal in 2024? How many points was the system short of gold?

<details>
<summary>Solution T53-E1</summary>

4 × 7 = 28, and the post says each solved problem received full marks, while the other two received 0 points. Gold-medal rate: 58 / 609 ≈ 9.5%. The system was 29 − 28 = 1 point short. Even so, it did not work under the same conditions as the contestants; see the next exercise.

</details>

### Exercise T53-E2 · A fair comparison

Contestants have 2 × 4.5 hours for all six problems. The system took up to three days for some problems, and people translated the problems into Lean first. How many times the exam time is three days? Give two reasons why the comparison with contestants is not fully fair.

<details>
<summary>Solution T53-E2</summary>

Three days is 72 hours, or 72 / 9 = 8 times the whole exam time. Two reasons: the system was given far more time, and it did not have to read the problems in words, because people had already formalized them. As in T35 and T37, read the evaluation conditions carefully before comparing with people.

</details>

### Exercise T53-E3 · Why a formal checker is needed

A proof written in words has 50 steps, each right with probability 99%, independently. Calculate the probability that the whole proof is right. With the Lean checker, what is the probability of accepting a wrong proof? Where does the remaining risk lie?

<details>
<summary>Solution T53-E3</summary>

0.99⁵⁰ ≈ 0.605, so about 40% of long proofs have at least one wrong step. With Lean, a proof with a wrong step is rejected, so the probability of accepting a wrong proof is in effect 0, unless the checker itself has a bug. The remaining risk is that the Lean statement does not match the problem. That is why translating a problem into a formal language is a hard problem in its own right.

</details>
