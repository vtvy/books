According to T38, the serial depth of a transformer is its number of layers plus the number of tokens it writes for itself, so a chain of thought helps the model solve problems that need many steps. According to T45, the chain of thought is also a window through which a monitor can read what the model is thinking. But there are two other ways to gain depth without writing words: let the model think in hidden states, or let one block of layers run over and over. This chapter reads the numbers for both, and why they raise new questions for monitoring. [Training Large Language Models to Reason in a Continuous Latent Space paper](https://arxiv.org/abs/2412.06769)

## Continuous thoughts

Hao et al. in 2024 proposed Coconut. Instead of turning the last hidden state into a token and feeding that token into the next step, Coconut feeds the hidden state itself straight in as the input to the next step. Each such state is called a continuous thought. The model is taught gradually: stage by stage, one reasoning step in words is replaced by c continuous thoughts, with c = 2 on the GSM8k maths set. On GPT-2, Coconut reaches 34.1% on GSM8k, lower than a chain of thought in words, 42.9%, but far above no thinking, 16.5%. On ProsQA, a reasoning set that requires searching through many possibilities, Coconut reaches 97.0%, well above the chain of thought in words, 77.5%, while generating only about 14.2 tokens instead of 49.4. Without the gradual teaching, Coconut drops to 14.4% on GSM8k.

![Bar chart of accuracy for three methods. GSM8k: chain of thought 42.9%, Coconut 34.1%, no thinking 16.5%. ProntoQA: 98.8%, 99.8% and 93.8%. ProsQA: 77.5%, 97.0% and 76.7%. Under each group is the average number of tokens generated.](hinh/t71-suy-luan-an.svg)

## Running the same block of layers again

Saunshi et al. in 2025 made a stronger claim: many reasoning problems need great depth but not necessarily many parameters. On synthetic tasks such as addition, multi-hop reasoning and maths problems, a k-layer transformer looped L times nearly matches a kL-layer transformer without looping, and is clearly better than a k-layer transformer. Their theory explains that many such problems can be solved by iterative algorithms, so a looped model has nearly the depth it needs. [Reasoning with Latent Thoughts: On the Power of Looped Transformers paper](https://arxiv.org/abs/2502.17416)

```mermaid
%% alt: Three ways for a model to get extra thinking steps. A chain of thought in words turns the hidden state into a token and feeds it into the next step, which people can read. A continuous thought feeds the hidden state straight into the next step, which people cannot read. A looped model runs the same block of layers several times, also leaving nothing to read.
flowchart TD
  H[Hidden state after the layers] --> T[Chain of thought: write it as a token]
  H --> C[Continuous thought:<br>feed the hidden state straight into the next step]
  H --> L[Looped model:<br>run the same block of layers once more]
  T ==> R[A monitor can read it]
  C --> N[No words to read]
  L --> N
```

Both methods close the window of T45: if a model thinks in hidden states, there are no words left for a monitor to read. How powerful latent-reasoning models can become, and how to monitor them, are still open questions.

### Exercise T71-E1 · Trading accuracy for tokens

Compare Coconut with a chain of thought in words on GSM8k and ProsQA. By what percentage does each cut the number of tokens, and by how many percentage points does accuracy rise or fall?

<details>
<summary>Solution T71-E1</summary>

GSM8k: tokens fall from 25.0 to 8.2, about 67% fewer. Accuracy falls from 42.9% to 34.1%, a loss of 8.8 points. ProsQA: from 49.4 to 14.2 tokens, about 71% fewer. Accuracy rises from 77.5% to 97.0%, a gain of 19.5 points. The authors argue that a continuous thought can hold several possible next steps at once, so it suits search problems like ProsQA better than step-by-step calculation like GSM8k.

</details>

### Exercise T71-E2 · Depth without parameters

A 2-layer block looped 6 times is compared with a 12-layer model without looping. What is the serial depth of each? What fraction of the 12-layer model’s parameters does the looped model have? What about compute per token? Relate this to T38.

<details>
<summary>Solution T71-E2</summary>

Both have a depth of 2 × 6 = 12 layers. The looped model has only 2/12 = 1/6 of the layer parameters, because the same block is reused. Compute per token is about the same, since 12 layer passes still have to run. According to T38, what limits multi-step reasoning is serial depth, and a looped model gets that depth without extra parameters.

</details>

### Exercise T71-E3 · How much gradual teaching matters

On GSM8k, Coconut with gradual teaching reaches 34.1%, without it 14.4%, and no thinking 16.5%. How many points does the gradual teaching contribute? Why is the version without it worse even than no thinking? Why does latent reasoning make the monitoring of T45 harder?

<details>
<summary>Solution T71-E3</summary>

34.1 − 14.4 = 19.7 points. Without gradual teaching, the model has to learn how to use hidden states with no chain of words as an example, and it does even worse than answering directly. Gradual teaching shows the model each step in words before replacing them with continuous thoughts. On monitoring: in T45, people read the chain of thought to spot bad intentions. When the thinking lives in hidden states, the only option left is to look inside the model as in T33, which is much harder.

</details>
