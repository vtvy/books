According to a review of AI research from October 2025 to October 2026, the number of arXiv papers on on-policy distillation rose by 1,284% over the year before, the fastest of all the topics it counted. In T47, a student model learns from a teacher model’s answers. In T51, the student writes its own answers and gets one score for the whole answer. On-policy distillation combines the two ideas: the student writes, and the teacher grades every token. This chapter works out by hand why the combination is both cheap and effective, and why people are still not sure what it learns from the teacher. [On-Policy Distillation article by Thinking Machines](https://thinkingmachines.ai/blog/on-policy-distillation/)

## The teacher grades every token the student writes

The distillation of T47 is off-policy: the student learns from sentences the teacher wrote, so when it writes on its own, it meets states it never saw in training, and errors pile up on errors. The reinforcement learning of T51 is on-policy, learning from the student’s own sentences, but the signal is sparse: one score for thousands of tokens. On-policy distillation lets the student write on its own, then has the teacher compute the probability of every token the student wrote. Each token is rewarded with the teacher’s log probability minus the student’s log probability. The average of the negative of this quantity is exactly the reverse KL, KL(student‖teacher), the same kind of divergence met in T73. According to the Qwen3 technical report, after an off-policy distillation stage that reaches 55.0% on AIME'24, adding reinforcement learning raises it to 67.6% with 17,920 GPU hours, while adding on-policy distillation raises it to 74.4% with only 1,800 GPU hours. Thinking Machines repeated this with Qwen3-32B as teacher and Qwen3-8B-Base as student. From 60% after off-policy distillation on 400 thousand prompts, on-policy distillation brought the student to 70%, and they estimate it is 9 to 30 times cheaper than reaching the same level with off-policy distillation alone.

![Bar chart of three ways to post-train Qwen3 8B. Off-policy: AIME'24 55.0%, GPQA-Diamond 55.6%. Adding RL: 67.6% and 61.3%, costing 17,920 GPU hours. Adding on-policy: 74.4% and 63.3%, costing 1,800 GPU hours.](hinh/t74-chung-cat-on-policy.svg)

## Does the teacher really teach?

Research in 2026 began asking where the gains come from. An April paper found that on-policy distillation succeeds only when student and teacher have compatible thinking patterns, and the teacher has new abilities the student did not see in training. When it succeeds, the student gradually matches the teacher on a small set of high-probability tokens that hold 97% to 99% of the probability mass. An August paper went further: the teacher’s signal is noisy, the noise grows with the teacher’s size, yet the student is barely affected. Learning concentrates on low-probability tokens, and replacing every teacher score with one fixed penalty gives about the same result. That is, much of the gain may come from the student suppressing its own tail tokens, which needs no teacher. On Qwen3-1.7B, their teacher-free method gains 35.41 points on AIME24. What on-policy distillation learns from the teacher, and whether it scales to very long tasks, are still open questions. [Does On-Policy Distillation Really Distill? paper](https://arxiv.org/abs/2608.31046)

```mermaid
%% alt: Three ways of post-training. Off-policy learns from the teacher's answers, so when writing on its own the student meets unfamiliar states. Reinforcement learning lets the student write on its own but gives only one score for the whole answer, a sparse signal. On-policy distillation lets the student write on its own and has the teacher grade every token, a dense signal exactly at the states the student actually visits.
flowchart TD
  P[A problem] --> O[Off-policy:<br>learn from the teacher's answers]
  P --> L[Reinforcement learning: the student writes,<br>one score for the whole answer]
  P --> D[On-policy: the student writes,<br>the teacher grades every token]
  O --> O2[Meets unfamiliar states when writing alone]
  L --> L2[Sparse signal, needs many attempts]
  D ==> D2[Dense signal,<br>exactly where the student actually goes]
```

### Exercise T74-E1 · The reward for each token

At one position, the student picks three tokens A, B, C with probabilities (0.5, 0.3, 0.2), while the teacher gives (0.7, 0.25, 0.05). Each token’s reward is ln(teacher) − ln(student). Compute the reward for each token and the reverse KL, Σ student × ln(student / teacher). Which token is pushed down hardest?

<details>
<summary>Solution T74-E1</summary>

A: ln(0.7/0.5) ≈ +0.336. B: ln(0.25/0.3) ≈ −0.182. C: ln(0.05/0.2) ≈ −1.386. Reverse KL = 0.5 × (−0.336) + 0.3 × 0.182 + 0.2 × 1.386 ≈ −0.168 + 0.055 + 0.277 ≈ 0.164. C is pushed down hardest, because the student gives it 4 times the teacher’s probability. A is pulled up. Every token the student writes gets its own signal, unlike the single score for the whole answer in T51.

</details>

### Exercise T74-E2 · How much cheaper

Reinforcement learning costs 17,920 GPU hours to reach 67.6% on AIME'24, and on-policy distillation costs 1,800 hours to reach 74.4%. By what factor do the costs differ? By how many points do the scores differ? If a GPU hour costs 2 dollars, what does each cost? Why is on-policy distillation so cheap?

<details>
<summary>Solution T74-E2</summary>

17,920 / 1,800 ≈ 10 times. The score is 74.4 − 67.6 = 6.8 points higher. Cost: 17,920 × 2 = 35,840 dollars against 1,800 × 2 = 3,600 dollars. The reason: every token gets its own signal, so far fewer attempts are needed than with one score for the whole answer. The teacher only needs one pass to compute probabilities on the student’s sentence, not to write sentences itself. This comparison comes from one report, with similar but not identical starting points.

</details>

### Exercise T74-E3 · No teacher needed

The teacher-free method gains 35.41 points on AIME24 for Qwen3-1.7B, a relative gain of 263%. Compute the score before and after. Why can suppressing low-probability tokens help so much? Relate this to T52 and T07.

<details>
<summary>Solution T74-E3</summary>

Score before ≈ 35.41 / 2.63 ≈ 13.5. Score after ≈ 13.5 + 35.41 ≈ 48.9. A solution thousands of tokens long goes wrong if just a few stray tail tokens slip in. Suppressing tail tokens makes the student’s distribution sharper, like lowering the temperature in T07, and like the way reinforcement learning sharpens what the model already knows in T52. If most of the gain comes from that, the teacher matters less than people thought, and controlled experiments are needed to find out what the student really learns that is new.

</details>
