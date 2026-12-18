Chatbots sometimes answer fluently but wrongly, and may even invent sources that do not exist. This is often called hallucination. You cannot know how often a chatbot is wrong by trying a few questions and forming an impression. This chapter measures the error rate with a sample of questions whose answers can be checked, calculates a confidence interval and works out the sample size needed. [Hallucination (artificial intelligence), English Wikipedia](https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence))

## Building a test set of questions

A team needs to know how well a chatbot answers questions about the company’s leave policy. The team writes 50 questions whose answers are in the policy document, records the answers first, then asks the chatbot each question. One person checks every answer against the document and marks it “right” or “wrong”, not by how well it is written. The result is 7 wrong out of 50, an error rate of 14%.

The questions must resemble the ones real users will ask. If the team picks only easy questions, the measured error rate will be lower than in practice. The questions must not be changed after seeing the chatbot’s answers, because that is like looking at the test set in T04.

## Confidence interval and sample size

14% is only an estimate from 50 questions. The 95% confidence interval from the normal approximation is p ± 1.96 × √(p(1 − p) / n). With p = 0.14 and n = 50, the standard error is √(0.14 × 0.86 / 50) ≈ 0.049, so the interval is 14% ± 9.6%, from about 4.4% to 23.6%. For small samples, the Wilson interval is more reliable and gives 7.0% to 26.2%. [Binomial proportion confidence interval, English Wikipedia](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)

To know the error rate to within about ±5%, you need n ≈ 1.96² × p(1 − p) / 0.05². With p ≈ 0.14, n ≈ 185 questions. If p is not known yet, use p = 0.5 as the worst case and get n ≈ 385. Sample size grows with the square: to halve the margin of error, you need four times as many questions.

### Exercise T10-E1 · A larger sample

The team asks more questions to reach 200 in total, with 28 wrong. Calculate the error rate and the 95% confidence interval from the normal approximation.

<details>
<summary>Solution T10-E1</summary>

p = 28 / 200 = 14%. Standard error √(0.14 × 0.86 / 200) ≈ 0.0245. The interval is 14% ± 4.8%, from about 9.2% to 18.8%. The same error rate, but four times as many questions halves the width of the interval.

</details>

### Exercise T10-E2 · Two versions

A new version gets 5 of 50 questions wrong and the old version 7 of 50. Can you conclude the new version is better?

<details>
<summary>Solution T10-E2</summary>

Not yet. 10% and 14% each sit well inside the other’s wide confidence interval, and they differ by only 2 questions. You need a larger set of questions, run both versions on the same questions, then count the questions that one version gets right and the other gets wrong.

</details>

### Exercise T10-E3 · Which errors are worse?

Of the 7 wrong answers, 2 cite a clause that is not in the policy. Why should this kind of error be counted separately?

<details>
<summary>Solution T10-E3</summary>

A wrong figure may still be caught when the user checks the document. Citing a clause that does not exist makes the answer look well founded, so users are more likely to believe it and less likely to notice. The report should separate the rate of invented sources from the overall error rate and set its own acceptance threshold for it.

</details>
