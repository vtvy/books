The agents in T21 call a few simple tools. At today’s frontier, agents are measured on real work: fixing bugs in a large codebase, or using a computer the way a person does, through the screen, mouse and keyboard. This chapter looks at two such benchmarks, SWE-bench and OSWorld, how they grade by running the result, and why the early scores were very low. [SWE-bench paper](https://arxiv.org/abs/2310.06770)

## Grading by running

SWE-bench has 2,294 issues taken from GitHub, from 12 popular Python projects. Each task gives the agent a codebase and a description of a bug. The agent must change the code, and then the test suite that the developers wrote for the real fix is run to grade it. There is no human grader’s opinion: the code passes the tests or it does not. When the benchmark was published in 2023, the best model, Claude 2, solved only 1.96% of the tasks.

OSWorld, published in 2024, has 369 tasks on real computers running Ubuntu, Windows or macOS, such as editing a spreadsheet or moving data between two applications. Each task has a check script that checks the final state of the machine. People completed more than 72.36% of the tasks. The best model at the time reached only 12.24%, mainly because it was hard for it to find the right button to click on the screen. [OSWorld paper](https://arxiv.org/abs/2404.07972)

```mermaid
%% alt: The loop of grading by running. The benchmark sets up the starting state and gives the task description to the agent. The agent observes, acts, then observes again until it is done. Then the check script runs on the final state and gives a result of pass or fail.
flowchart TD
  S[Set up starting state] --> T[Task description]
  T --> O[Agent observes<br>screen or code]
  O --> A[Agent acts:<br>click, type, edit files]
  A -->|not done| O
  A ==>|done| C{Check script<br>on final state}
  C -->|right| P([Pass])
  C -.->|wrong| F([Fail])
```

## Why scores are low, and why they rise fast

A task on a computer often needs dozens of steps, and as T21 showed, the probability of success falls exponentially with the number of steps. If each step is right 95% of the time, 20 steps in a row are all right only about 36% of the time. Raise each step to 99%, and 20 steps are right about 82% of the time. A small improvement at each step, such as reading the screen more accurately, makes the score for the whole task rise sharply. Later models raised their scores on both benchmarks very quickly, but the exact numbers change from month to month. So when you read a number, check the date it was measured and the version of the benchmark, as in T35.

### Exercise T44-E1 · Turning rates into task counts

Calculate how many tasks Claude 2 solved on SWE-bench when the benchmark was published. Calculate how many tasks people and the best model completed on OSWorld.

<details>
<summary>Solution T44-E1</summary>

SWE-bench: 0.0196 × 2,294 ≈ 45 tasks. OSWorld: people 0.7236 × 369 ≈ 267 tasks, the model 0.1224 × 369 ≈ 45 tasks. A small percentage still stands for a few dozen tasks, which is enough to calculate a confidence interval in the next exercise.

</details>

### Exercise T44-E2 · Confidence intervals

Calculate an approximate 95% confidence interval for the model’s 12.24% and for the human 72.36% on 369 tasks. Is the gap between the two certain?

<details>
<summary>Solution T44-E2</summary>

Model: 1.96 × √(0.1224 × 0.8776 / 369) ≈ 3.3 points, so about 9% to 16%. People: 1.96 × √(0.7236 × 0.2764 / 369) ≈ 4.6 points, so about 68% to 77%. The two intervals are more than 50 points apart, so the gap is certain. This is unlike the 1.5-point difference in T37.

</details>

### Exercise T44-E3 · Ten steps or twenty steps

An agent gets each step right with probability 0.9. Calculate the probability of completing a 10-step task and a 20-step task. If a self-check step is added at the end that detects and fixes half of the errors, what is the probability that the 10-step task succeeds?

<details>
<summary>Solution T44-E3</summary>

10 steps: 0.9¹⁰ ≈ 0.349. 20 steps: 0.9²⁰ ≈ 0.122. With the self-check step, under the simple assumption that it rescues half of the failures: 0.349 + 0.5 × 0.651 ≈ 0.674. Checking and fixing is how real agents become more reliable, but it costs extra tokens and time.

</details>
