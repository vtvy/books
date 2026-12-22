T35 and T58 ask what a benchmark measures when the model may have seen the questions. ARC-AGI takes a different path: each task is a new rule, learned from a few examples, needing only the basic knowledge a small child has. Chollet introduced this benchmark in 2019 to measure fluid intelligence, the ability to adapt to something never seen before. It is one of the hardest benchmarks for AI today, and this chapter works out by hand how it is scored. [ARC Prize 2025 technical report](https://arxiv.org/abs/2601.10904)

## ARC-AGI-2: learning a rule from a few examples

Each task gives a few pairs of input and output grids, up to 30 × 30 cells with 10 colours, and the solver must find the transformation rule and apply it to a new grid. Each task is unique, so it cannot be memorized. ARC-AGI-2, released in 2025, keeps that format but is harder: every task was solved by at least two ordinary people who are not experts, 66% of all attempts at individual test pairs were correct, and each task took 2.7 minutes on average. The ARC Prize 2025 competition had 1,455 teams with 15,154 entries; the top score was 24% on the private set, at a cost of $0.20 per task. The defining theme of the year was the refinement loop: let the system try, get feedback, then fix, repeated many times for each task. One such loop took Gemini 3 Pro from 31% at $0.81 per task to 54% at $31 per task. The report judges that the accuracy gap is now mainly a matter of engineering, while the efficiency gap still needs new scientific ideas. [ARC-AGI-2 paper](https://arxiv.org/abs/2505.11831)

![Accuracy on ARC-AGI-2 against cost per task: the top Kaggle entry 24% at $0.20, Gemini 3 Pro 31% at $0.81, with a refinement loop 54% at $31; human testers succeeded on 66% of attempts.](hinh/t85-arc-agi.svg)

## ARC-AGI-3: games nobody explains

ARC-AGI-3, released in March 2026, moves to interactive turn-based games: there are no instructions, so the player must explore, guess the goal, build a model of how the environment works, then plan. People solved 100% of the environments, while the leading AI systems at the time scored below 1%. The score counts not just whether a level is cleared but how efficiently: for each level, divide the human’s number of actions by the AI’s, then square it, to penalize wasteful solutions heavily. The authors also found polarized results: in one environment, Opus 4.6 scored 0% playing on its own but 97.1% with a handwritten harness made for it, while in another environment it stayed at 0% even with the harness. During 2026, some groups reported systems that build programmatic world models themselves and reach the maximum score on the 25 public games, but the private set is harder and deliberately different from the public set. A system that adapts to the new as efficiently as people, without anyone writing a special harness, remains an open question. [ARC-AGI-3 paper](https://arxiv.org/abs/2603.24621)

```mermaid
%% alt: The ARC-AGI benchmark series. ARC-AGI-1 and 2 give a few pairs of grids to find a rule; in 2025, the top competition score was 24%, and refinement loops raise scores but also costs. ARC-AGI-3 in 2026 is interactive games without instructions, scored on action efficiency relative to people, squared; people solve them all, AI started below 1%.
flowchart TD
  A[ARC-AGI-1 and 2:<br>find a rule from a few grid pairs] --> P[ARC Prize 2025: top 24%,<br>$0.20 per task]
  P --> R[Refinement loop: 31% to 54%,<br>about 38 times the cost]
  A ==> T[ARC-AGI-3: games without instructions]
  T --> S[Scored on efficiency relative to people, squared]
  S ==> O[People 100%, AI initially below 1%:<br>efficient adaptation is still open]
```

### Exercise T85-E1 · Scoring by efficiency

On one ARC-AGI-3 level, a person needs 10 actions. Compute the level’s score, equal to (human actions / AI actions) squared, if the AI needs 10, 20 and 100 actions. With linear scoring, without squaring, what would an AI needing 20 actions get?

<details>
<summary>Solution T85-E1</summary>

10 actions: (10/10)² = 1, that is 100%. 20 actions: (10/20)² = 0.25, that is 25%. 100 actions: (10/100)² = 0.01, that is 1%. With linear scoring, 20 actions would get 10/20 = 50%. Squaring makes the score fall quickly when the AI is wasteful: twice the human’s actions leaves only a quarter of the score. The benchmark wants to measure not only whether a task is solved but whether it is solved as efficiently as a person.

</details>

### Exercise T85-E2 · The cost of a refinement loop

Gemini 3 Pro reaches 31% at $0.81 per task; with a refinement loop, 54% at $31 per task. By what factor does the cost grow, and by how much does the score rise? For 120 tasks, what is the total cost of each approach, and how much does each extra correct task cost?

<details>
<summary>Solution T85-E2</summary>

31 / 0.81 ≈ 38 times, and the score rises by 54 − 31 = 23 points. For 120 tasks: 120 × 0.81 ≈ $97 against 120 × 31 = $3,720. Correct tasks: 120 × 0.31 ≈ 37 against 120 × 0.54 ≈ 65, about 27.6 more. Each extra correct task costs about (3,720 − 97) / 27.6 ≈ $131. As in T46: thinking longer works, but each extra point gets more expensive.

</details>

### Exercise T85-E3 · The length of thought

On the same ARC-AGI-1 task, Gemini 3 Pro used 96 reasoning tokens, while Gemini 3 Deep Think used 138,000 tokens. What is the ratio? A person solves an ARC-AGI-2 task in 2.7 minutes on average. Why does the report say the efficiency gap is the hard part?

<details>
<summary>Solution T85-E3</summary>

138,000 / 96 ≈ 1,438 times. The deep-thinking mode uses far more tokens even when the task does not need them. A person solves a new task in a few minutes, with very little trial and error. Machines can catch up on accuracy by trying more and spending more money, which is engineering. But learning a new rule from a few examples with as little effort as a person is something nobody yet knows how to do, so it needs new ideas.

</details>
