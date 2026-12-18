The straight line in T01 has a formula that gives the answer directly. A large model with millions of parameters has no such formula. The machine finds its parameters by trying a value, measuring the error, then nudging the parameter in the direction that lowers the error. This is called gradient descent, walking downhill. This chapter takes the steps by hand with a single parameter, then shows how a step that is too long ruins the process. [Gradient descent, English Wikipedia](https://en.wikipedia.org/wiki/Gradient_descent)

## The loss function and its slope

Three data points (1, 2), (2, 4.1), (3, 5.9) lie close to a line y = w x through the origin. We need to choose w. The loss function is the mean squared error: L(w) = [(w − 2)² + (2w − 4.1)² + (3w − 5.9)²] / 3. At w = 0, L = (4 + 16.81 + 34.81) / 3 ≈ 18.54.

The slope of L with respect to w is L′(w) = (2/3) × [1(w − 2) + 2(2w − 4.1) + 3(3w − 5.9)] = (2/3)(14w − 27.9). A negative slope means that increasing w lowers L. At each step, update w new = w − η × L′(w), where η is the learning rate. The lowest point is where the slope is 0, at w* = 27.9 / 14 ≈ 1.993.

## Step by step

Start at w = 0 and choose η = 0.1. The slope at 0 is (2/3)(−27.9) = −18.6, so the new w = 0 + 0.1 × 18.6 = 1.86. At 1.86 the slope is (2/3)(26.04 − 27.9) = −1.24, so the new w = 1.86 + 0.124 = 1.984. The third step gives 1.9923 and the fourth 1.9928. At each step, the distance to w* shrinks to about 1/15 of what it was. The loss falls from 18.54 to about 0.006 as w approaches w*.

A learning rate that is too large makes each step overshoot the bottom. For this function, the distance to the bottom is multiplied by (1 − η × 28/3) at each step. That factor has magnitude less than 1 when η < 6/28 ≈ 0.214. Above that threshold, w swings further and further away. Real models have many parameters, but the same effect is why people who train them must choose and monitor the learning rate.

### Exercise T02-E1 · The first step

Start at w = 3 with η = 0.1. Calculate the slope and w after one step.

<details>
<summary>Solution T02-E1</summary>

L′(3) = (2/3)(42 − 27.9) = (2/3)(14.1) = 9.4. The slope is positive, so w must decrease: w new = 3 − 0.1 × 9.4 = 2.06. Each step goes against the slope, so whichever side of the bottom you start from, w moves towards 1.993.

</details>

### Exercise T02-E2 · A step too long

Start at w = 0 with η = 0.25. Calculate the first two steps. What happens?

<details>
<summary>Solution T02-E2</summary>

Step 1: w = 0 + 0.25 × 18.6 = 4.65. The slope at 4.65 is (2/3)(65.1 − 27.9) = 24.8, so step 2: w = 4.65 − 0.25 × 24.8 = −1.55. The distance to the bottom goes from 1.99 to 2.66 and then 3.54, changing sign at every step. With η = 0.25 the factor is 1 − 0.25 × 28/3 ≈ −1.33, with magnitude greater than 1, so w diverges.

</details>

### Exercise T02-E3 · When to stop

The trainer stops when the loss on the training data stops falling. Give one reason this is not enough to say the model is good.

<details>
<summary>Solution T02-E3</summary>

A low loss on the training data only shows that the model fits the data it has seen. The model may fit the noise too and predict poorly on new data. You need to measure on a separate test set, as in chapter T04.

</details>
