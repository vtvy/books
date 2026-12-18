The final capstone reads the launch announcement of a frontier model, the way a journalist, an engineer or a policymaker needs to read it. The announcement below is simulated, but every line resembles what companies usually publish. The answers must reuse MoE from T24, quantization from T25, context from T16 and T26, the scaling laws from T17, evaluation from T10 and T35, and alignment from T36. For each claim, ask: what does this figure measure, on which set, and what is missing? [Model Cards for Model Reporting paper](https://arxiv.org/abs/1810.03993)

## The announcement

“Model X is a mixture of experts model with 1.2 trillion parameters, of which 60 billion parameters are active for each token. The model was trained on 30 trillion tokens and has a context window of 200,000 tokens. Model X scores 92% on reasoning test Y, 1.5 points higher than the previous best model. Test Y has 600 questions. Internal analysis shows that 15% of the questions in Y appeared online before the data collection date. The model completes 50% of software tasks that take 2 hours. In 500 safety test scenarios, no deceptive behaviour was recorded. Model X reasons like an expert.”

## How to work

Calculate the training compute from the active parameters. Calculate the memory needed to run the model. Correct the test score for data contamination and consider whether the 1.5-point difference is meaningful. Put the 2-hour figure next to the trend in T35. Restate the safety claim using the rule of three. Finally, point out which sentence in the announcement cannot be checked against any figures.

### Exercise T37-E1 · Compute and memory

Using C ≈ 6ND with N as the number of active parameters, calculate the training compute. If the weights are stored at 8 bits, how much memory is needed, and how many 80 GB accelerators at minimum just to hold the weights?

<details>
<summary>Solution T37-E1</summary>

C ≈ 6 × 6 × 10¹⁰ × 3 × 10¹³ ≈ 1.1 × 10²⁵ FLOP. At 8 bits, each parameter takes 1 byte, so 1.2 trillion parameters need about 1.2 TB. Dividing by 80 GB gives 15 accelerators, not counting the KV cache for a 200,000-token context. The computation per token is like that of a 60-billion-parameter model, but the memory is like that of a 1.2-trillion-parameter model. See T24 and T25 again.

</details>

### Exercise T37-E2 · The 92% score

Correct the 92% score on the assumption that the model gets all of the contaminated part right. Calculate the standard error of the score on 600 questions. Is the 1.5-point difference from the previous model convincing?

<details>
<summary>Solution T37-E2</summary>

Clean part: (0.92 − 0.15) / 0.85 ≈ 0.906. Standard error: √(0.92 × 0.08 / 600) ≈ 0.011, or about 1.1 points. The difference between two independent models has a standard error of about √2 × 1.1 ≈ 1.6 points, larger than 1.5. This difference is not statistically significant, especially since the contaminated part may push up the scores of the two models by different amounts. See T10 and T35 again.

</details>

### Exercise T37-E3 · The last two sentences

Rewrite the safety sentence accurately. What is wrong with the sentence “Model X reasons like an expert”? Suggest a version that can be checked.

<details>
<summary>Solution T37-E3</summary>

Safety: “No deceptive behaviour was recorded in the 500 scenarios tested. With 95% confidence, the rate on these kinds of scenarios is below about 0.6%. The result does not apply to scenarios that were not tested.” The sentence “reasons like an expert” does not say an expert in which field, measured how, or compared with whom, so it cannot be checked. A version that can be checked: “On question set Z, 300 questions written by experts in field W, the model gets 71% right, while experts taking the same questions get 65% right on average.” This sentence names the question set, the comparison group and the figures, so readers can check for themselves.

</details>
