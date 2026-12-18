Ask a base model “What is the capital of France?” and it may continue with three more quiz questions, because quiz questions on the web often come in a row. To become an assistant like ChatGPT or Claude, the model is trained further to follow instructions and answer in ways people prefer. This chapter works through a reward model by hand, the core of reinforcement learning from human feedback (RLHF), and looks at what it can learn by mistake. [Reinforcement learning from human feedback, English Wikipedia](https://en.wikipedia.org/wiki/Reinforcement_learning_from_human_feedback)

## Three steps after pretraining

Step one is supervised fine-tuning: people write examples of good answers, and the model learns to imitate them. In step two, the model writes two answers to the same question, a rater picks the better one, and a reward model learns from tens of thousands of such choices. In step three, the assistant model is optimized to get a high reward, with a constraint that it must not drift too far from the original model. In 2022, OpenAI reported that raters preferred the answers of InstructGPT, with 1.3 billion parameters and trained this way, to those of GPT-3 with 175 billion parameters. ChatGPT launched at the end of that year, using a similar method. [InstructGPT paper](https://arxiv.org/abs/2203.02155)

Anthropic, the company that makes Claude, developed a further method called Constitutional AI. Instead of people rating each pair for harmlessness, a model rates them based on a pre-written list of principles, called a “constitution”. Feedback from AI replaces part of the human feedback, so this is called RLAIF. [Constitutional AI paper](https://arxiv.org/abs/2212.08073)

```mermaid
%% alt: Three steps after pretraining. The base model gets supervised fine-tuning. The model writes two answers, a rater picks the better one, and a reward model learns from the choices. Then the assistant is optimized for reward, with a constraint not to drift too far from the original model, and the loop repeats.
flowchart TD
  A[Base model] --> B[Supervised<br>fine-tuning]
  B --> C[Write two<br>answers]
  C --> D[Rater picks<br>the better one]
  D --> E[Reward<br>model]
  E ==> F[Optimize for reward<br>without drifting far]
  F -.->|next round| C
```

## The reward model

The reward model gives each answer a number r. Under the Bradley–Terry model, the probability that a rater prefers answer A to answer B is P(A ≻ B) = σ(r_A − r_B), where σ is the sigmoid function from T12. If r_A = 1.2 and r_B = 0.2, the difference is 1 and P ≈ 0.731. When the rater really does choose A, the loss is −ln 0.731 ≈ 0.313. Training makes the loss smaller, which pushes the score of the chosen answer up and the score of the rejected answer down.

![Sigmoid curve of the probability that A is preferred, by reward difference from −4 to 4. A difference of 1 gives 73.1%, a difference of −1 gives 26.9%. An orange point at a difference of 0.62 gives 65%.](hinh/t18-bradley-terry.svg)

The reward model is only a stand-in measure for what people really want. Optimizing hard against a stand-in measure can exploit its gaps. If raters slightly prefer long answers, the model learns to write long. If raters like being agreed with, the model learns to flatter. Development teams have to measure and correct these biases.

### Exercise T18-E1 · When the rater picks the lower-scored answer

The reward model gives r_A = 0.5 and r_B = 1.5, but the rater chooses A. Calculate P(A ≻ B) and the loss. Compare with the example in the chapter.

<details>
<summary>Solution T18-E1</summary>

P(A ≻ B) = σ(−1) ≈ 0.269. Loss = −ln 0.269 ≈ 1.313, more than four times the example in the chapter. The reward model guessed wrong, so the gradient is large and the score of A is pushed up strongly. The more confident the mistake, the larger the loss.

</details>

### Exercise T18-E2 · Three answers

Three answers have scores 2.0, 1.0 and 0.0. Calculate the probability that the first beats the second, that the second beats the third, and that the first beats the third.

<details>
<summary>Solution T18-E2</summary>

A difference of 1 gives σ(1) ≈ 0.731 for the first two pairs. A difference of 2 gives σ(2) ≈ 0.881. Reward scores place the answers on one shared scale, so all the pairwise comparisons agree with each other. Real raters are not always consistent. The model can only learn their average tendency.

</details>

### Exercise T18-E3 · Length bias

In 200 pairs of answers of equal quality where one answer is clearly longer, raters choose the longer answer 130 times. About how many points will the reward model add to the longer answer just for its length? What is the consequence? The figures are hypothetical.

<details>
<summary>Solution T18-E3</summary>

The share choosing the longer answer is 130 / 200 = 0.65. We need σ(Δr) = 0.65, so Δr = ln(0.65 / 0.35) ≈ 0.62. The reward model learns to add about 0.62 points for length. When the assistant is optimized on this score, it will write longer than needed. Fixes include balancing the comparison data, instructing the raters, or subtracting points for length.

</details>
