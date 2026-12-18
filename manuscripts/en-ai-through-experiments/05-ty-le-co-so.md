A diagnostic model catches 99% of sick people and wrongly flags only 5% of healthy people. If it says you are positive, how likely are you to have the disease? Many people guess close to 99%. The right answer can be under 2%, because the disease is rare. Forgetting the base rate is one of the most common mistakes in reading the output of a classifier. [Base rate fallacy, English Wikipedia](https://en.wikipedia.org/wiki/Base_rate_fallacy)

## Counting 100,000 people

The safest method is to turn percentages into numbers of people. Suppose 1 in 1,000 people has the disease. In 100,000 people there are 100 sick and 99,900 healthy. The model catches 99% of the sick, or 99 true positives. It wrongly flags 5% of the healthy, or 99,900 × 0.05 = 4,995 false positives.

Altogether 99 + 4,995 = 5,094 people are flagged positive, and only 99 of them are really sick. The chance of having the disease after a positive result is 99 / 5,094 ≈ 1.9%. The 99% figure is the probability of a positive result given that you are sick. The 1.9% figure is the probability of being sick given a positive result. They answer different questions, and the base rate sits between them.

## The accuracy paradox

A “model” that says everyone is healthy is right for 99,900 out of 100,000 people, an accuracy of 99.9%, higher than the real model. But it detects no one. For a rare class, accuracy is almost meaningless. You need recall, precision and the positive predictive value, the share of flagged people who are really sick, as just calculated.

When an article says “AI detects disease with 95% accuracy”, ask three questions. How common is the disease in the group tested? What are the recall and the false alarm rate? Which people was the model tested on, and are they like the people who will use it?

### Exercise T05-E1 · A high-risk group

The same model is used at a clinic where 1 in 10 patients has the disease. Calculate the chance of having the disease after a positive result.

<details>
<summary>Solution T05-E1</summary>

In 1,000 patients: 100 sick, 900 healthy. True positives 99, false positives 900 × 0.05 = 45. The chance is 99 / 144 ≈ 68.8%. The same model, but where the disease is more common, a positive result is worth much more.

</details>

### Exercise T05-E2 · A second test

Back to the 100,000 people. Everyone who tests positive the first time is tested again with a test that has the same 99% recall and 5% false alarm rate, assumed independent of the first. Among people positive both times, what percentage are really sick?

<details>
<summary>Solution T05-E2</summary>

Of the 99 sick people, the second test flags 99 × 0.99 ≈ 98.0. Of the 4,995 healthy people, it wrongly flags 4,995 × 0.05 ≈ 249.8. The chance is 98.0 / (98.0 + 249.8) ≈ 28%. A second test helps a lot, but only if the two tests fail independently. If the same cause makes both tests give a false alarm, the real figure is lower.

</details>

### Exercise T05-E3 · Reading a claim

“The card fraud model is right on 99.8% of transactions.” You know that 2 in 1,000 transactions are fraudulent. Why does this claim say nothing yet?

<details>
<summary>Solution T05-E3</summary>

A model that marks every transaction as legitimate is already right on 998 / 1,000 = 99.8%. The claim does not say how many fraudulent transactions the model catches, or how many legitimate ones it blocks by mistake. Ask for recall and precision.

</details>
