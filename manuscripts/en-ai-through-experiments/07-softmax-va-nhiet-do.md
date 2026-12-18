Inside, a language model does not produce probabilities directly. It gives each token that could come next a raw score, called a logit. The softmax function turns those scores into probabilities that add up to 1. The temperature parameter decides whether the distribution is sharp or flat, that is, whether the model answers consistently or with variety. This chapter calculates softmax by hand at three temperatures. [Softmax function, English Wikipedia](https://en.wikipedia.org/wiki/Softmax_function)

## From scores to probabilities

After the phrase “For lunch I’ll have”, suppose the model gives three candidates these logits: “rice” 2.0, “fish” 1.0, “pho” 0.0. Softmax with temperature T is P(i) = e^(zᵢ / T) / Σ e^(zⱼ / T). With T = 1: e² ≈ 7.389, e¹ ≈ 2.718, e⁰ = 1. The sum is 11.107. The probabilities are 7.389 / 11.107 ≈ 0.665 for “rice”, 0.245 for “fish” and 0.090 for “pho”.

The exponential does two jobs. Every probability is positive, even for a candidate with a negative logit. And differences in logits become ratios of probabilities: one logit unit apart means e ≈ 2.72 times the probability at T = 1. Adding the same number to every logit does not change the result, because it cancels in the numerator and the denominator.

## Temperature

Divide the logits by T before taking the exponential. At T = 0.5, the logits become 4, 2, 0, and the probabilities are 0.867, 0.117, 0.016. The distribution is sharper and “rice” is almost always chosen. At T = 2, the logits become 1, 0.5, 0, and the probabilities are 0.506, 0.307, 0.186. The distribution is flatter and the answers more varied. As T approaches 0, the model always picks the candidate with the highest logit, which is called greedy decoding.

A high temperature does not make the model “creative” in the sense of understanding anything more. It only gives less likely candidates more chance of being drawn. For tasks that need one correct answer, such as quoting a figure, a low temperature is safer. For tasks that need many options, such as naming a product, a high temperature gives more choices for a person to review.

### Exercise T07-E1 · Drawing 100 times

At T = 1, if you draw at random 100 times, about how many times is each candidate chosen on average? And at T = 0.5?

<details>
<summary>Solution T07-E1</summary>

T = 1: about 66–67 times “rice”, 24–25 times “fish”, 9 times “pho”. T = 0.5: about 87 times “rice”, 12 times “fish”, 1–2 times “pho”. These are averages. Any particular run of 100 draws will vary around them.

</details>

### Exercise T07-E2 · Adding a constant

Add 10 to all three logits: 12, 11, 10. Recalculate the probabilities at T = 1.

<details>
<summary>Solution T07-E2</summary>

Each exponential gains a factor of e¹⁰, in both the numerator and the denominator, so the probabilities stay the same: 0.665, 0.245, 0.090. Only the differences between logits matter. When computing by machine, people subtract the largest logit before taking exponentials to avoid huge numbers, and the result does not change.

</details>

### Exercise T07-E3 · Two equal logits

If “rice” and “fish” both have logit 2.0 and “pho” has 0.0, what does the model choose at a very small T? At T = 1?

<details>
<summary>Solution T07-E3</summary>

At a very small T, “pho” is almost never chosen, and “rice” and “fish” are each chosen about half the time. Pure greedy decoding needs a tie-breaking rule. At T = 1: the sum is 7.389 + 7.389 + 1 = 15.778, so “rice” and “fish” each get about 0.468 and “pho” 0.063.

</details>
