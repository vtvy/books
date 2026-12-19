In T02, a learning rate that is too large makes gradient descent overshoot the bottom and drift further away. Classical optimization theory rests on exactly that threshold. But in 2021, Cohen et al. showed that real neural networks are trained right at the threshold, even slightly beyond it, and the loss still falls. They called this region the edge of stability. This chapter works out the classical threshold by hand and reads why the phenomenon is still an open question. [Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability paper](https://arxiv.org/abs/2103.00065)

## The classical 2/a threshold

Take a quadratic with curvature a. Each gradient descent step multiplies the distance to the bottom by 1 − η a. If |1 − η a| < 1, the distance shrinks. If a > 2/η, the factor is less than −1, so the distance flips sign and grows with every step. The function in T02 has a = 28/3, so the threshold is η < 2/a = 6/28 ≈ 0.214, matching that chapter. For a function of many variables, the curvature along each direction is an eigenvalue of the Hessian matrix, and the largest eigenvalue is called the sharpness. Cohen et al. illustrate this with a function whose two eigenvalues are 20 and 1: with η = 0.09, gradient descent converges along both directions. With η = 0.11, it converges along the direction with eigenvalue 1 but diverges along the direction with eigenvalue 20.

![Three lines of the size of the error on a log scale over 20 steps, with curvature 20. Learning rate 0.09 multiplies the error by −0.8 each step, so it shrinks. Learning rate 0.1 multiplies it by −1, so it stays the same. Learning rate 0.11 multiplies it by −1.2, so it shoots up.](hinh/t67-ria-on-dinh.svg)

## Real training runs right at the edge

Cohen et al. ran full-batch gradient descent, using all the data at every step, on many network architectures. They saw two things. First, the sharpness rises during training. For VGG on CIFAR-10 run with very small steps, the sharpness rose from 6.3 to 2,227.6. Second, with a fixed learning rate η, the sharpness rises to 2/η and then hovers right at or slightly above that value. In this region, the loss goes up and down in the short term but still falls in the long term. By classical theory, going beyond the 2/η threshold should mean divergence. The authors write plainly that they do not know why the sharpness rises, and ask why gradient descent does not diverge at the edge of stability.

```mermaid
%% alt: What happens at the edge of stability. The sharpness rises during training until it reaches 2/η. There the model oscillates along the sharpest direction and the loss goes up and down. The sharpness hovers around 2/η, while the loss still falls in the long term. Why it does not diverge is still an open question.
flowchart TD
  A[Sharpness rises during training] --> B{Sharpness reaches 2/η?}
  B -->|not yet| A
  B ==>|yes| C[Oscillation along the sharpest direction:<br>loss goes up and down in the short term]
  C --> D[Sharpness hovers around 2/η]
  D ==> E[Loss still falls in the long term]
  E -.-> F[Why no divergence?<br>Classical theory cannot yet explain it]
```

### Exercise T67-E1 · The factor per step

With curvature a = 20, compute the factor 1 − η a when η = 0.09 and η = 0.11. After 10 steps, by what is the distance to the bottom multiplied? What is the learning-rate threshold?

<details>
<summary>Solution T67-E1</summary>

η = 0.09: 1 − 1.8 = −0.8, so after 10 steps it is multiplied by 0.8^10 ≈ 0.107, about a tenth. η = 0.11: 1 − 2.2 = −1.2, so after 10 steps it is multiplied by 1.2^10 ≈ 6.19, more than six times further from the bottom. The threshold is 2/20 = 0.1. The minus sign means each step jumps to the other side of the bottom, as in T02.

</details>

### Exercise T67-E2 · Past the threshold and still learning

With η = 0.01, what is the sharpness threshold? Suppose the sharpness is 210, slightly above it. Under the quadratic model, by what is the error along the sharpest direction multiplied after 50 steps? Why does real training still not break?

<details>
<summary>Solution T67-E2</summary>

2 / 0.01 = 200. The factor is 1 − 0.01 × 210 = −1.1, and after 50 steps 1.1^50 ≈ 117 times. The quadratic model predicts divergence, but experiments show the loss still falls in the long term. The quadratic model treats the curvature as fixed, whereas in a real network the curvature changes as the weights move. It is exactly this part, which the quadratic model ignores, that has to explain why training does not break, and the theory for it is still incomplete.

</details>

### Exercise T67-E3 · The learning rate picks the solution

VGG on CIFAR-10 has a sharpness that rises from 6.3 to 2,227.6. Compute the largest stable learning rate at the start and at the end. By what factor does the sharpness grow? If training uses a fixed η, where is the sharpness of the solution found capped? Relate this to T31.

<details>
<summary>Solution T67-E3</summary>

Start: 2 / 6.3 ≈ 0.317. End: 2 / 2,227.6 ≈ 0.0009. The sharpness grows about 354 times. With a fixed η, the sharpness hovers around 2/η, so the solution found is not much sharper than 2/η: a larger learning rate leads to a flatter solution. As in T31, there are a great many solutions that fit the data, and the way of training decides which one the model lands in. Whether flatter solutions generalize better is still an open question; the authors raise it themselves.

</details>
