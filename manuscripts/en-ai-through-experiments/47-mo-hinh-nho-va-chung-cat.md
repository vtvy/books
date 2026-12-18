Stanford’s AI Index 2025 report notes that AI is getting cheaper very fast. The cost of running a system at the level of GPT-3.5 fell by more than 280 times between November 2022 and October 2024, mostly because small models keep getting better. This chapter works out that rate of decline by hand, then looks at knowledge distillation, a common way to teach a small model to imitate a large one. [AI Index 2025, Stanford HAI](https://hai.stanford.edu/ai-index/2025-ai-index-report)

## How much cheaper each year

From November 2022 to October 2024 is 23 months. A fall of 280 times in 23 months is the same as a fall of 280^(12/23) ≈ 19 times each year. A job that costs 20 dollars for a million tokens would then cost about 7 cents. According to the same report, hardware prices fall by about 30% each year and energy efficiency rises by about 40% each year. These two numbers are much smaller than 19 times, so most of the fall comes from models and software: smaller models that are still good, quantization in T25, speculative decoding and more efficient serving. The report also notes that the gap between open-weight and closed models on some benchmarks shrank from 8% to 1.7% in just one year.

## Knowledge distillation

In 2015, Hinton et al. proposed teaching a small model, called the student model, with the outputs of a large model, called the teacher model. Instead of learning only the correct label, the student model learns the teacher’s whole probability distribution. To make that distribution carry more information, the logits are divided by a temperature T > 1 before the softmax, as in T07. With logits 4, 2 and 1 for cat, tiger and car, at T = 1 the probabilities are 0.844, 0.114 and 0.042. At T = 4, they become 0.481, 0.292 and 0.227. The softer distribution shows something that the label “cat” does not say: this image looks more like a tiger than like a car. The authors call that information “dark knowledge”. [Distilling the Knowledge in a Neural Network paper](https://arxiv.org/abs/1503.02531)

![A bar chart for three classes, cat, tiger and car. At T = 1, cat 0.844, tiger 0.114, car 0.042. At T = 4, cat 0.481, tiger 0.292, car 0.227.](hinh/t47-chung-cat.svg)

Today, many small models are trained partly on the outputs of larger models, including the chains of thought of the reasoning models in T27. The limit is that the student model has a hard time going beyond the teacher on things the teacher does not know, and as T40 showed, learning too much from model outputs can lose the tail of the data.

### Exercise T47-E1 · The rate of price decline

Calculate the factor of decline each year if the cost falls by 280 times in 23 months. If the trend holds for 2 more years, how much will a job that now costs 1 dollar cost?

<details>
<summary>Solution T47-E1</summary>

280^(12/23) = e^(ln 280 × 12 / 23) ≈ e^(5.635 × 0.522) ≈ e^2.94 ≈ 19 times each year. Two years later: 1 / 19² ≈ 1 / 360, about 0.3 cents. This is an extrapolation. As in T35, an exponential trend can slow down at any time.

</details>

### Exercise T47-E2 · Temperature 2

Calculate the probabilities of cat, tiger and car with logits 4, 2 and 1 at temperature T = 2. Rank the three distributions at T = 1, 2 and 4 by how “soft” they are.

<details>
<summary>Solution T47-E2</summary>

Divide the logits by 2: 2, 1 and 0.5. e² ≈ 7.39, e¹ ≈ 2.72, e^0.5 ≈ 1.65, a total of 11.76. Probabilities: 0.629, 0.231 and 0.140. The largest probability falls as the temperature rises: 0.844 at T = 1, 0.629 at T = 2, 0.481 at T = 4. The higher the temperature, the softer the distribution, and the more clearly the minor classes show.

</details>

### Exercise T47-E3 · The student model’s loss

The student model currently gives cat, tiger and car the probabilities 0.6, 0.3 and 0.1. Calculate the cross-entropy with the hard label “cat”, and with the teacher’s soft distribution at T = 4. Why are the two numbers different?

<details>
<summary>Solution T47-E3</summary>

Hard label: −ln 0.6 ≈ 0.51. Soft distribution: −(0.481 × ln 0.6 + 0.292 × ln 0.3 + 0.227 × ln 0.1) ≈ 0.246 + 0.352 + 0.523 ≈ 1.12. With the hard label, the student model is graded only on the cat class. With the soft distribution, it is also graded down for giving car too little probability compared with the teacher. The soft loss carries extra information about how the classes relate to each other.

</details>
