T31 shows that neural networks with more parameters than data still generalize well, even though they can memorize random labels. When countless sets of weights fit the training data perfectly, the training algorithm itself decides which one we get. That tendency, written into no loss function by anyone, is called implicit bias. This chapter works it out by hand in two cases that have been proved, then looks at why for deep networks it remains an open question. [The Implicit Bias of Gradient Descent on Separable Data paper](https://arxiv.org/abs/1710.10345)

## The minimum-norm solution

Take linear regression with more unknowns than equations, for example the single equation x₁ + 2x₂ = 4. Every point on that line fits the data with zero error. Gradient descent on the loss ½(x₁ + 2x₂ − 4)² has gradient (x₁ + 2x₂ − 4) × (1, 2), always parallel to (1, 2). Starting from the origin, every step moves in that direction, so the end point has the form c × (1, 2), and from c + 4c = 4 we get c = 0.8, the point (0.8, 1.6). This is exactly the point on the line closest to the origin, the minimum-norm solution. Nobody added any regularization; gradient descent chose it on its own. But the choice depends on the starting point: starting from (3, 0), it stops at (3.2, 0.4). That is one reason small initialization, as in T69, matters so much.

![Gradient descent on the equation x₁ + 2x₂ = 4: starting from the origin, it reaches (0.8, 1.6), the minimum-norm solution with norm about 1.79; starting from (3, 0), it reaches (3.2, 0.4), with norm about 3.22.](hinh/t89-thien-lech-ngam.svg)

## The maximum margin, and the limits of norms

For classification, Soudry et al. proved in 2017: unregularized logistic regression on data separable by a straight line, trained with gradient descent, has the direction of its weights converge to the maximum-margin solution, exactly the hard-margin support vector machine. That convergence is very slow, only logarithmic in the number of steps. This helps explain why continuing to train after the training error reaches 0 still helps, even when the validation loss rises. For deeper networks, the story is harder. In 2017, Gunasekar et al. conjectured that for matrix factorization, gradient descent finds the solution with the smallest nuclear norm. In 2020, Razin and Cohen proved that there are natural problems where the implicit bias drives every norm to infinity, so it cannot be explained by norms, and suggested understanding it as a tendency towards low rank. A full description of the implicit bias of deep networks, and how far it explains the generalization in T31, remain open questions. [Razin and Cohen’s paper](https://arxiv.org/abs/2005.06398)

```mermaid
%% alt: The implicit bias of gradient descent. When countless solutions fit the data, the algorithm picks one on its own. For linear regression started from the origin, it picks the minimum-norm solution. For logistic classification on separable data, the weight direction slowly approaches the maximum-margin solution. For matrix factorization, no norm explains it, and a tendency towards low rank is one way to understand it; for deep networks, the question remains open.
flowchart TD
  M[Countless solutions fit the data] --> L[Linear regression from the origin:<br>minimum norm]
  M --> C[Logistic, separable data:<br>maximum margin, logarithmic convergence]
  M --> F[Matrix factorization:<br>no norm explains it]
  F ==> R[Understood as a tendency towards low rank]
  R ==> O[Deep networks: implicit bias is still an open question]
```

### Exercise T89-E1 · The minimum norm

For the equation x₁ + 2x₂ = 4, show that gradient descent started from (0, 0) only moves in the direction (1, 2), then find where it stops. Compute its norm and compare it with the norm of another solution, (4, 0).

<details>
<summary>Solution T89-E1</summary>

The gradient is (x₁ + 2x₂ − 4) × (1, 2). From (0, 0), each step adds a multiple of (1, 2), so the point always has the form c × (1, 2). Fitting the equation: c + 2 × 2c = 5c = 4, c = 0.8, the point (0.8, 1.6). Norm: √(0.64 + 2.56) = √3.2 ≈ 1.79. The solution (4, 0) has norm 4, larger. Every other point on the line is further from the origin than (0.8, 1.6).

</details>

### Exercise T89-E2 · Dependence on the starting point

Starting from (3, 0), gradient descent still only adds multiples of (1, 2). Find where it stops and its norm. From this, why might initializing weights small help a model generalize better?

<details>
<summary>Solution T89-E2</summary>

The point has the form (3, 0) + c × (1, 2) = (3 + c, 2c). Fitting: 3 + c + 4c = 4, c = 0.2, the point (3.2, 0.4). Norm √(10.24 + 0.16) = √10.4 ≈ 3.22. Gradient descent reaches the point on the line of solutions closest to the starting point, not the point closest to the origin. Initializing near 0 gives a solution with a small norm too, close to the simplest solution; a large initialization carries along random components unrelated to the data.

</details>

### Exercise T89-E3 · Logarithmic convergence

On separable data, the gap between the weight direction and the maximum-margin direction shrinks roughly like 1/ln t after t steps. Compute 1/ln t for t = 10³, 10⁶ and 10¹². To halve the gap, how must the number of steps grow?

<details>
<summary>Solution T89-E3</summary>

ln 10³ ≈ 6.91, so 1/ln t ≈ 0.145. ln 10⁶ ≈ 13.8, so ≈ 0.072. ln 10¹² ≈ 27.6, so ≈ 0.036. To halve the gap, ln t must double, that is, t must be squared: from a thousand to a million steps, from a million to a trillion steps. So in practice a model never quite reaches the maximum margin, only moves gradually towards it, and where to stop is also a choice.

</details>
