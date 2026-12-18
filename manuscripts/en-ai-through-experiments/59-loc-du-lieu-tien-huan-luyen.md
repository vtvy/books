T54 showed that unlearning often only suppresses knowledge. With open-weight models, the problem is even harder: anyone who downloads the model can fine-tune it to strip away the safety layer. The International AI Safety Report 2026 judges that filtering training data is an effective measure against some unwanted capabilities. This chapter reads a 2025 experiment and works out by hand why not letting the model learn something in the first place is more robust than making the model forget it later. [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)

## What is never learned need not be forgotten

O’Brien et al. in 2025 filtered text on dual-use topics related to biothreats out of the pretraining data, then trained 6.9-billion-parameter models from scratch. Their strong filter removed 8.42% of the pretraining documents, and all the filtering cost less than 1% of the training compute. Earlier post-training measures withstood only a few dozen steps of adversarial fine-tuning. The models trained on filtered data withstood up to 10,000 steps and 300 million tokens of biothreat-related text, an order of magnitude better than the older methods, with no drop seen in unrelated capabilities. [Deep Ignorance paper](https://arxiv.org/abs/2508.06601)

## Defence in depth

Data filtering is not enough on its own. The authors found that a filtered model can still use hazardous information if that information is put into its context, such as through the search tools in T20. So several layers are needed, each blocking one kind of risk: data filtering so that the model does not know by itself, safety training so that the model refuses, the classifiers in T50 to block inputs and outputs, and monitoring in real use.

```mermaid
%% alt: The layers of defence for a model. Pretraining data filtering means the model does not know hazardous knowledge by itself, and is robust to adversarial fine-tuning. Safety training teaches the model to refuse. Classifiers block inputs and outputs. Monitoring in real use detects misuse. Information put in through the context gets past the data filtering layer, so the later layers are needed.
flowchart TD
  D[Pretraining data filtering:<br>model does not know by itself] --> S[Safety training:<br>model refuses]
  S --> C[Classifiers:<br>block inputs and outputs]
  C --> M[Monitoring in real use]
  X[Information put into context] -.->|gets past filtering| S
```

### Exercise T59-E1 · How much data is filtered

A pretraining dataset has 500 billion tokens. Assuming documents are all the same length, about how many tokens does removing 8.42% of the documents remove? To still train on the full 550 billion tokens as the original model did, how many times must the remaining data be passed through?

<details>
<summary>Solution T59-E1</summary>

0.0842 × 500 ≈ 42 billion tokens removed, leaving about 458 billion tokens. To train on the full 550 billion tokens: 550 / 458 ≈ 1.2 times, that is a little more than one pass. The paper also says that the filtered models were trained for a little more than one pass to match the number of tokens of the original model. Repeating the same data is one of the directions T34 mentioned for when data runs short.

</details>

### Exercise T59-E2 · The attacker’s cost

Suppose an old measure is stripped away after 50 fine-tuning steps, while the filtered model withstands 10,000 steps. By how many times does the cost of the attack rise? Why is “withstands 10,000 steps” still not absolute safety?

<details>
<summary>Solution T59-E2</summary>

10,000 / 50 = 200 times. But safety is not absolute for three reasons: the attacker can use more steps or better data; the knowledge can be put in through the context; and the filter may miss some documents. As in T50, the practical goal is to make attacks much more expensive, not to make them impossible.

</details>

### Exercise T59-E3 · Layers added together

Three independent layers of defence each block 90% of attempts. What is the probability that one attempt gets past all three layers? If two layers are not independent, for example both fooled by the same way of phrasing, how does the result change?

<details>
<summary>Solution T59-E3</summary>

0.1 × 0.1 × 0.1 = 0.001, that is 1 in 1,000. If two layers are fooled by the same way of phrasing, when one layer lets an attempt through, the other does too. Those two layers are almost only one, and the probability of getting through is close to 0.1 × 0.1 = 0.01, 10 times higher. So the best layers are layers that work in different ways, such as data filtering and classifiers.

</details>
