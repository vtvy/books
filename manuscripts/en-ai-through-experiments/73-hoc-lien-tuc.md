People learn a new skill and usually do not forget the old ones. Neural networks are different: fine-tuning on a new task can make them gradually lose what they already knew. This is called catastrophic forgetting, and it is the main obstacle to continual learning, that is, letting a model keep learning throughout its use instead of being retrained from scratch. This chapter works by hand through two ways of looking at it: protect the important weights, and keep the outputs from drifting far. [Overcoming catastrophic forgetting in neural networks paper](https://arxiv.org/abs/1612.00796)

## Protecting the important weights

Everything a network knows lives in the same set of weights. The gradient of a new task pulls the weights towards what helps the new task, including weights the old task still needs. Kirkpatrick et al. in 2017 proposed slowing down learning on the weights that matter for the old task, a method called EWC. The loss for learning task B gets an extra penalty: L = L_B + Σ (λ/2) Fᵢ (θᵢ − θ*ᵢ)², where θ* are the weights after learning task A, and Fᵢ measures how important the ith weight is for task A. Important weights are held almost in place, while unimportant weights are free to learn the new task. They had a network learn several digit-classification tasks and several Atari games in sequence while keeping its old skills.

## The further the outputs drift, the more it forgets

Shenfeld et al. in 2025 compared two ways of fine-tuning that reach the same level on a new task: supervised fine-tuning, or SFT, on given answers, and reinforcement learning on the model’s own answers as in T51. Reinforcement learning preserves old knowledge markedly better. They found that forgetting is predicted by the KL divergence between the fine-tuned model and the original model, measured on the new task. On the ParityMNIST test, a quadratic curve in KL explains 96% of the variation in forgetting, while weight change explains only 34%. On language models, the figure is 71%. The reason: reinforcement learning only reinforces answers the model produces itself, so among all the ways to solve the new task, it picks the one closest to the original model. SFT pulls the model towards the given answers, which may be very far away. They call this principle RL’s Razor. [RL's Razor: Why Online Reinforcement Learning Forgets Less paper](https://arxiv.org/abs/2509.04259)

![Bar chart of how well six quantities predict forgetting, R², on ParityMNIST: forward KL 0.96, reverse KL 0.93, TV 0.80, Fisher-weighted weight change 0.58, activation change 0.55, L1 weight change 0.34.](hinh/t73-du-doan-do-quen.svg)

```mermaid
%% alt: Two ways of learning a new task. SFT pulls the model towards given answers, which may be far from the original model, so the KL divergence is large and it forgets a lot. Reinforcement learning reinforces correct answers the model produces itself, so it picks a solution close to the original model, the KL divergence is small and it forgets little.
flowchart TD
  N[Learn a new task] --> S[SFT: pull towards given answers]
  N --> R[Reinforcement learning: reinforce correct answers<br>the model produces itself]
  S --> SK[May end up far from the original model:<br>large KL divergence]
  SK --> SF[Forgets a lot]
  R ==> RK[Solution closest to the original model:<br>small KL divergence]
  RK ==> RF[Forgets little]
```

These two views are not enough to solve the problem. Continual learning at the scale of large language models, where a model keeps learning without forgetting, is still an open problem.

### Exercise T73-E1 · Two ways of fine-tuning, two divergences

For a question from the new task, the original model picks three answers A, B, C with probabilities (0.4, 0.1, 0.5). A and B are both correct. After SFT on answer B: (0.05, 0.9, 0.05). After reinforcement learning: (0.76, 0.19, 0.05). Check that both answer correctly 95% of the time. Compute KL(q‖p) = Σ qᵢ ln(qᵢ / pᵢ) for each. Which is predicted to forget more?

<details>
<summary>Solution T73-E1</summary>

SFT: 0.05 + 0.9 = 0.95. Reinforcement learning: 0.76 + 0.19 = 0.95. SFT: 0.05 ln(0.05/0.4) + 0.9 ln(0.9/0.1) + 0.05 ln(0.05/0.5) ≈ −0.104 + 1.978 − 0.115 ≈ 1.76. Reinforcement learning: 0.76 ln(0.76/0.4) + 0.19 ln(0.19/0.1) + 0.05 ln(0.05/0.5) ≈ 0.488 + 0.122 − 0.115 ≈ 0.49. SFT drifts about 3.6 times further, so it is predicted to forget more. Reinforcement learning keeps the ratio of A to B almost as in the original model and only moves probability over from C.

</details>

### Exercise T73-E2 · The EWC penalty

Two weights end task A at θ* = (1, 1), with importance F = (10, 0.1). Task B only wants both at 0, with loss θ₁²/2 + θ₂²/2. With λ = 1, each weight minimizes θ²/2 + (F/2)(θ − 1)², which gives θ = F / (1 + F). Compute the two weights after learning task B. What happens without the penalty?

<details>
<summary>Solution T73-E2</summary>

θ₁ = 10 / 11 ≈ 0.91: the important weight barely changes. θ₂ = 0.1 / 1.1 ≈ 0.09: the less important weight goes almost all the way to 0 for task B. Without the penalty, both go to 0, and task A loses everything the first weight carried. EWC shares the weights by importance: the new task uses the places the old task needs least.

</details>

### Exercise T73-E3 · Which quantity predicts well

The R² of KL is 0.96, and that of L1 weight change is 0.34. What percentage of the variation does each leave unexplained? Why does a large weight change not necessarily mean a lot of forgetting? The representation similarity to the original model is 0.94 with reinforcement learning and 0.56 with SFT, measured with a relative of the mutual-neighbour measure in T72. What does that say?

<details>
<summary>Solution T73-E3</summary>

KL leaves 4%, L1 weight change leaves 66%. Many weight changes do not change the outputs, for example because they cancel out or lie in directions the network rarely uses, just as in T69 a wide network can change its weights while barely changing its behaviour. What decides forgetting is behaviour, the outputs, not a measure on the weights. Similarity of 0.94 against 0.56 shows that reinforcement learning adds a new ability while keeping the original model’s way of representing data almost intact, whereas SFT lets the representation drift a lot.

</details>
