A flexible enough model can pass exactly through every training point. That sounds perfect, but it is often a sign that the model has memorised the noise as well. This is called overfitting. This chapter compares a straight line with a cubic polynomial on four points, uses a difference table to evaluate the polynomial by hand, then tries both on a new point. [Overfitting, English Wikipedia](https://en.wikipedia.org/wiki/Overfitting)

## Two models on four points

Four training points: (1, 2), (2, 4), (3, 5), (4, 8). The least-squares line, found as in T01, is y = 1.9 x. It predicts 1.9, 3.8, 5.7, 7.6, with residuals 0.1, 0.2, −0.7, 0.4. The mean squared error on the training set is (0.01 + 0.04 + 0.49 + 0.16) / 4 = 0.175.

Exactly one cubic polynomial passes through all four points, so its training error is 0. You do not need to solve a system of equations to use it. With equally spaced x, build a difference table: the values 2, 4, 5, 8. First differences 2, 1, 3. Second differences −1, 2. Third difference 3. A cubic has a constant third difference, so to find the next value you only need to add back up from the bottom.

## Trying a new point

A new point not used in training: x = 5, y = 9.8. The line predicts 1.9 × 5 = 9.5, off by 0.3. The cubic: the third difference stays 3, so the next second difference is 2 + 3 = 5, the next first difference is 3 + 5 = 8, and the value at x = 5 is 8 + 8 = 16. The cubic is off by 6.2.

The model with zero training error predicts worst. The cubic spent all its flexibility passing through the random bump at the point (3, 5). That is why data is always split: a training set to fit, and a test set held back to measure. The metrics you report must come from the test set.

### Exercise T04-E1 · Further out

Use the difference table to find the cubic’s value at x = 6. Compare it with the line.

<details>
<summary>Solution T04-E1</summary>

From x = 5, the next second difference is 5 + 3 = 8, the first difference is 8 + 8 = 16, and the value is 16 + 16 = 32. The line gives 1.9 × 6 = 11.4. The further from the data, the faster the cubic shoots away, because the x³ term dominates.

</details>

### Exercise T04-E2 · Memorising the exam

A student memorises the solutions to 20 past papers and scores 100% when retaking those papers. Relate this to overfitting. How should you measure whether the student is really good?

<details>
<summary>Solution T04-E2</summary>

Scoring full marks on memorised papers is like zero training error: it only shows the student remembers what they have seen. Give a new paper they have not seen, a test set. If the score on the new paper is much lower, the student has “overfitted” to the old papers.

</details>

### Exercise T04-E3 · A leaking test set

A team tries 50 different models, looks at each one’s score on the test set, and reports the model with the highest score. Why might the reported score be too optimistic?

<details>
<summary>Solution T04-E3</summary>

When you choose a model by its test-set score, the test set becomes part of the selection. Among 50 tries, some model scores high partly through luck with that particular set. The correct approach is a three-way split: a training set, a validation set for choosing the model, and a test set opened only once at the end.

</details>
