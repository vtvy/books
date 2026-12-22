T50 jailbreaks language models with words. For models that look at images, it is even easier: a layer of noise so small the human eye cannot see it is enough to make the model answer wrongly with very high confidence. Szegedy et al. discovered this in 2013; Goodfellow et al. explained it in 2014 with a surprisingly simple argument. This chapter works through that argument by hand, then looks at why, more than ten years later, the problem is still unsolved. [Explaining and Harnessing Adversarial Examples paper](https://arxiv.org/abs/1412.6572)

## Why small noise is enough

Take a linear model with score w · x. Add to the input a noise η whose components are each at most ε, and the score changes by w · η. Choose η = ε × sign(w), so every dimension pushes exactly in the direction that raises the score, and the score changes by ε × ‖w‖₁, about ε × m × n if the weights have average magnitude m and the input has n dimensions. Each dimension changes only a little, but n dimensions add up to a lot. Goodfellow et al. argued that neural networks fail because they are too linear, not because they are too nonlinear. From this comes the fast gradient sign method, FGSM: x + ε × sign(∇ₓJ), where J is the loss. With ε = 0.007, a panda image that GoogLeNet classifies correctly with 57.7% confidence is classified as a gibbon with 99.3% confidence. On MNIST with ε = 0.25, a shallow softmax classifier is wrong 99.9% of the time with an average confidence of 79.3%, and a maxout network is wrong 89.4% of the time with an average confidence of 97.6%.

![Illustration: for a linear model, noise ε = 0.007 changes the score by about 0.55 for a 784-dimensional MNIST image, but by about 105 for a 150,528-dimensional image, far past the margin of 5 needed to flip the class.](hinh/t83-vi-du-doi-khang.svg)

## Adversarial training and its limits

The main defence is adversarial training: at each step, create adversarial examples for the current samples and train on them. The standard test is CIFAR-10 with noise of at most 8/255 per pixel, measured with the AutoAttack suite. In 2024, Bartoldson et al. derived the first scaling laws for adversarial training and set a record of 73.71% accuracy under attack, against 93.68% accuracy on clean images. But their scaling laws predict that robustness grows slowly and then plateaus around 90%, so scaling up does not lead to perfect robustness. They had people classify the very images that fooled the model, and estimated that human accuracy also plateaus near 90%: some ℓ∞-bounded adversarial images no longer carry their original label. Why deep learning models are so easy to attack, and how to measure robustness properly, remain open questions. [Adversarial Robustness Limits paper](https://arxiv.org/abs/2404.09349)

```mermaid
%% alt: Adversarial examples. For a nearly linear model, small noise in each dimension adds up to a large change in the score, so the fast gradient sign method makes the model wrong with high confidence. Adversarial training improves robustness, but on CIFAR-10 robustness is predicted to plateau around 90%, and people plateau near there too because some attack images have changed their true label.
flowchart TD
  X[Correct image] --> F[Add ε × sign of the gradient]
  F ==> W[Score changes by ε × ‖w‖₁:<br>wrong with high confidence]
  W --> A[Adversarial training]
  A --> R[CIFAR-10: 73.71% under attack,<br>93.68% on clean images]
  R ==> P[Predicted plateau around 90%,<br>people also near 90%]
```

### Exercise T83-E1 · Adding up over dimensions

A linear model has weights of average magnitude 0.1. The margin between the two classes is 5 score units. With FGSM noise, the score changes by about ε × 0.1 × n. Compute the change for an MNIST image, n = 784, with ε = 0.25, and for a 224 × 224 × 3 image with ε = 0.007. Which case flips the class?

<details>
<summary>Solution T83-E1</summary>

MNIST: 0.25 × 0.1 × 784 = 19.6, nearly four times the margin of 5, so the class flips. A 224 × 224 × 3 image has n = 150,528 dimensions: 0.007 × 0.1 × 150,528 ≈ 105, about 21 times the margin. The noise ε = 0.007 is less than twice the smallest step of an 8-bit image, 1/255 ≈ 0.0039, so the human eye cannot see it, but with over 150 thousand dimensions the score changes enormously. That is why larger images are easier to attack.

</details>

### Exercise T83-E2 · FGSM by hand

A logistic model has w = (3, −2), b = 0, and input x = (0.5, 0.4). Compute z = w · x and the probability σ(z). The attacker wants to lower z, so uses η = −ε × sign(w). With ε = 0.2, compute the new z and the new σ. What is the smallest ε that flips the class, that is, brings z below 0?

<details>
<summary>Solution T83-E2</summary>

z = 3 × 0.5 − 2 × 0.4 = 0.7, σ(0.7) ≈ 0.668: class 1. η = −0.2 × (1, −1) = (−0.2, 0.2), so the new x = (0.3, 0.6) and the new z = 0.9 − 1.2 = −0.3, σ(−0.3) ≈ 0.426: class 0. Each unit of ε lowers z by ‖w‖₁ = 3 + 2 = 5, so the smallest ε is 0.7 / 5 = 0.14. With only 2 dimensions a fairly large ε is needed; with hundreds of thousands of dimensions, the ε needed shrinks accordingly.

</details>

### Exercise T83-E3 · The remaining gap

On CIFAR-10, the record accuracy under attack is 73.71% against 93.68% on clean images. How many points is the gap? The scaling laws predict robustness plateaus around 90%. What percentage of the brightness scale is the noise 8/255? Why do people also reach only about 90% on the images that fooled the model?

<details>
<summary>Solution T83-E3</summary>

93.68 − 73.71 = 19.97, about 20 points. 8/255 ≈ 0.031, that is about 3.1% of the brightness scale, or ±8 levels out of the 256 levels of an 8-bit image. On CIFAR-10 images of only 32 × 32 pixels, noise of that size is sometimes enough to make an image really look like another class, so people get it wrong too. So the 90% limit lies partly in the measurement itself: the ℓ∞ test at 8/255 sometimes asks the model to keep a label the image no longer carries.

</details>
