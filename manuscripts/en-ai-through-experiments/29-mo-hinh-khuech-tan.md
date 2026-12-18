Text-to-image tools and many video generation tools are based on diffusion models. The idea sounds backwards: teach a model to remove noise, then start from pure noise and remove it bit by bit until an image appears. This chapter works out by hand the noising process of DDPM, how the model recovers the image when it guesses the noise correctly, and how text steers the image. [DDPM paper](https://arxiv.org/abs/2006.11239)

## Adding noise on a schedule

Each pixel is scaled to the range −1 to 1. The forward process adds a little Gaussian noise at each step, with a variance β_t that rises linearly from 0.0001 to 0.02 over T = 1,000 steps, as in the DDPM paper by Ho et al. in 2020. Let ᾱ_t be the product of the (1 − β_s) from step 1 to step t. We can jump straight to step t: x_t = √ᾱ_t × x₀ + √(1 − ᾱ_t) × ε, where ε is standard normal noise.

Following this schedule, ᾱ ≈ 0.897 at step 100, about 0.5 at step 259, about 0.079 at step 500, and only 0.00004 at step 1,000. At the last step, the image is almost pure noise. At step 259, the signal part and the noise part are equal, each multiplied by √0.5 ≈ 0.707.

![Two curves by step t from 0 to 1,000. The signal √ᾱ falls from 1 to near 0. The noise √(1 − ᾱ) rises from 0 to near 1. The two curves cross at t ≈ 259.](hinh/t29-khuech-tan.svg)

## Removing noise and steering with text

The model is trained to look at x_t and the step t, then guess the noise ε that was added. The loss is the squared difference between the true noise and the guessed noise. If the noise is guessed correctly, the original image can be worked out backwards: x₀ = (x_t − √(1 − ᾱ_t) × ε) / √ᾱ_t. To make an image, the model goes backwards from pure noise and removes part of the noise at each step. The original DDPM needs 1,000 steps, so it is slow. Later methods cut this to a few dozen steps or fewer.

For text to steer the image, the model also receives the vector of the description, usually from a text encoder like CLIP in T28. The classifier-free guidance technique runs the model twice, once with the description and once without, then pushes the result away from the version without the description: ε̂ = ε_without + w × (ε_with − ε_without), with w > 1. A larger w makes the image follow the description more closely, but makes it less varied and possibly less natural. [Classifier-free guidance paper](https://arxiv.org/abs/2207.12598)

```mermaid
%% alt: Making an image with a diffusion model. The prompt goes through a text encoder to become a vector. Starting from pure noise at step 1,000, the model predicts the noise twice, with and without the prompt, combines them with guidance weight w, removes part of the noise, and repeats until step 0 gives the image.
flowchart TD
  P[Prompt] --> E[Text encoder]
  N([Pure noise, step 1,000]) --> G[Predict noise with<br>and without the prompt]
  E --> G
  G --> W[Combine with weight w]
  W ==> R[Remove part of the noise]
  R -->|not yet at step 0| G
  R --> I([Image, step 0])
```

### Exercise T29-E1 · One pixel at step 259

A pixel has x₀ = 0.8. At the step where ᾱ = 0.5, the noise drawn is ε = −1.2. Calculate x_t. If the model guesses ε correctly, recover x₀.

<details>
<summary>Solution T29-E1</summary>

x_t = 0.707 × 0.8 + 0.707 × (−1.2) ≈ 0.566 − 0.849 = −0.283. Recovering: (−0.283 − 0.707 × (−1.2)) / 0.707 = (−0.283 + 0.849) / 0.707 ≈ 0.8. Working backwards is exact when the noise is guessed correctly. The hard part is guessing the noise when you see only x_t.

</details>

### Exercise T29-E2 · Guessing the noise wrong

At the same step, the model guesses ε̂ = −1.0 instead of −1.2. What is the recovered x₀? At step 900, with ᾱ ≈ 0.0003, what does a noise error like this lead to?

<details>
<summary>Solution T29-E2</summary>

x₀ ≈ (−0.283 + 0.707) / 0.707 ≈ 0.6, off by 0.2. The error in x₀ equals the noise error multiplied by √(1 − ᾱ) / √ᾱ. At ᾱ = 0.5 this factor is 1. At ᾱ = 0.0003 this factor is about 58, so an error of 0.2 in the noise becomes an error of about 11.5 in x₀. That is why, at very noisy steps, the model does not guess the original image right away, but removes only a little noise at each step.

</details>

### Exercise T29-E3 · Strong guidance

For one pixel, ε_without = 0.2 and ε_with = 0.5. Calculate ε̂ with w = 1, 3 and 7. Explain why too large a w is harmful.

<details>
<summary>Solution T29-E3</summary>

w = 1: 0.2 + 0.3 = 0.5, exactly the version with the description. w = 3: 0.2 + 0.9 = 1.1. w = 7: 0.2 + 2.1 = 2.3. Guidance magnifies the difference that the description makes. A moderate w makes the image follow the description more closely. Too large a w pushes the values outside the range the model saw during training, so the image gets harsh colors, loses detail, or repeats one pattern.

</details>
