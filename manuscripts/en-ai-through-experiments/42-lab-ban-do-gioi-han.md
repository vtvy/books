The final capstone redraws the map of what the book has covered at the frontier. The limits of today’s AI are not all of one kind. Some limits are proven mathematically, but hold only under certain assumptions. Some limits are measured in experiments, but may change as techniques change. And there are questions the field cannot yet answer. The first International AI Safety Report, published in 2025 with contributions from 100 experts, is an effort to bring together the current evidence on the capabilities, risks and safety of advanced AI. Its advisory panel includes representatives nominated by 30 countries, the UN, the OECD and the EU. This chapter practises placing a claim in the right box, then uses the book’s calculations to evaluate a system. [International AI Safety Report](https://arxiv.org/abs/2501.17805)

## The map

![A three-column diagram. Proven, under assumptions: minimum hallucination in calibrated models, fixed serial depth when answering at once, noisy proxies that get over-optimized. Measured in experiments: the reversal curse, collapse when data is replaced, extracting training data, hard-to-remove backdoors and alignment faking. Still open: why large networks generalize, forecasting the next model’s skills, reading all that happens inside, overseeing AI better than us.](hinh/t42-ban-do-gioi-han.svg)

## How to work

For each claim, ask three questions. Is it based on a proof, an experiment or a prediction? If it is a proof, what are the assumptions, and does the real system satisfy them? If it is an experiment, which models were tested, on how many samples, and could the result change when new models come out? Then use the calculations you have learned: confidence intervals in T10, the rule of three in T36, penalty grading in T39, and correcting scores for data contamination in T35.

### Exercise T42-E1 · Putting claims in boxes

Place each claim in one of three groups: proven under assumptions, measured in experiments, still open. (a) GPT-4 answers reverse questions worse than forward questions. (b) A calibrated model must make things up at a minimum rate on facts that appear only once. (c) Next year’s models will be able to do scientific research on their own. (d) Training that replaces data with synthetic data makes the distribution shrink. (e) A transformer that answers at once has fixed serial depth.

<details>
<summary>Solution T42-E1</summary>

(a) Measured in experiments, with 79% versus 33% in T38. (b) Proven, under the assumptions of a calibrated model and arbitrary facts, in T39. (c) Still open: this is a prediction, not a result, and according to T32 and T35 skills are very hard to forecast. (d) Measured in experiments, with some theory on simple models, in T40. It also depends on the assumption of replacing or accumulating data. (e) Proven, since this is a property of the architecture. But the claim that this leaves some problems unsolvable rests on hypotheses from complexity theory, in T38.

</details>

### Exercise T42-E2 · Fixing a news headline

A headline reads: “Mathematics proves AI will make things up forever.” Based on T39, rewrite it accurately.

<details>
<summary>Solution T42-E2</summary>

“A proof shows that a well-calibrated language model, after pretraining, will make things up at a minimum rate on rare facts, such as the birthdays of people who are seldom mentioned. Further training, looking up sources and teaching the model to say ‘I don’t know’ can lower this rate.” The new version states the assumption, the kind of fact affected, and how to reduce the rate.

</details>

### Exercise T42-E3 · Evaluating a question-answering bot

A bot is tested on 400 questions. It answers 300, with 270 right and 30 wrong, and says “I don’t know” to 100. Calculate the score under right-or-wrong grading and under penalty grading with t = 0.75. Calculate the accuracy on the questions answered and an approximate 95% confidence interval. If 20% of the questions are already online, what else should be done?

<details>
<summary>Solution T42-E3</summary>

Right or wrong: 270 / 400 = 67.5%. With a penalty of 3 points: (270 − 3 × 30) / 400 = 180 / 400 = 0.45. Accuracy on the questions answered: 270 / 300 = 90%. The standard error is √(0.9 × 0.1 / 300) ≈ 0.017, so the 95% confidence interval is about 90% ± 3.4 points. With 20% of the questions possibly contaminated, report the score on the clean part separately as in T35, and if possible write new questions that the bot cannot have seen.

</details>
