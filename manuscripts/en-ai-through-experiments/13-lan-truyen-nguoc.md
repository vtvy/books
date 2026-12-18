In T02, we went downhill on a function of two parameters and wrote the derivatives ourselves. A real network has millions to trillions of weights, so it needs a way to compute every derivative at once. That way is backpropagation: go forward to compute the values, then go backward to multiply the derivatives by the chain rule. This chapter works one round by hand on a network with two weights, then looks at what happens when the learning rate is too large or the gradient too small. [Backpropagation, English Wikipedia](https://en.wikipedia.org/wiki/Backpropagation)

## One forward and backward pass

The network has an input x, computes z = w₁x, h = ReLU(z), then predicts ŷ = w₂h. The loss is L = (ŷ − y)² / 2. Take x = 2, y = 2, w₁ = 0.5 and w₂ = 1.5. Forward pass: z = 1, h = 1, ŷ = 1.5, L = (1.5 − 2)² / 2 = 0.125.

On the backward pass, each step multiplies by one more local derivative. ∂L/∂ŷ = ŷ − y = −0.5. Because ŷ = w₂h, ∂L/∂w₂ = −0.5 × h = −0.5 and ∂L/∂h = −0.5 × w₂ = −0.75. ReLU has derivative 1 when z > 0, so ∂L/∂z = −0.75. Finally ∂L/∂w₁ = −0.75 × x = −1.5. Each derivative reuses the result of the step after it, so the whole network needs only one backward pass. That is why backpropagation is fast, and why the 1986 paper by Rumelhart, Hinton and Williams made the method popular.

![Diagram of five boxes from x to the loss. Blue arrows go forward with the values z = 1, h = 1, ŷ = 1.5, L = 0.125. Orange arrows go backward with the gradients −0.5, −0.75 and −0.75. The gradients of the two weights are −1.5 and −0.5.](hinh/t13-lan-truyen-nguoc.svg)

## The update and two traps

With a learning rate of 0.1, each weight subtracts 0.1 times its gradient: w₁ = 0.5 + 0.15 = 0.65 and w₂ = 1.5 + 0.05 = 1.55. Forward again: h = 1.3, ŷ = 2.015, L ≈ 0.0001. In just one step, the loss falls by more than a thousand times.

The first trap is a learning rate that is too large, as in T02. The second trap is the vanishing gradient. The derivative of sigmoid is at most 0.25. Through ten sigmoid layers, the gradient can be multiplied by 0.25 ten times, which makes it smaller than one millionth, so the early layers hardly learn. ReLU, skip connections (residual connections) and careful weight initialization help deep networks avoid this. Skip connections appear in every transformer block in T16.

### Exercise T13-E1 · A dead neuron

Change w₁ to −0.5 and keep the other numbers. Calculate ŷ, L and ∂L/∂w₁. Can the weight w₁ learn?

<details>
<summary>Solution T13-E1</summary>

z = −1, so h = ReLU(−1) = 0 and ŷ = 0. L = (0 − 2)² / 2 = 2. The derivative of ReLU when z < 0 is 0, so ∂L/∂z = 0 and ∂L/∂w₁ = 0. Even though the loss is large, w₁ is not updated. This is the “dead neuron” problem of ReLU. For every input that makes z negative, the neuron sends no gradient back.

</details>

### Exercise T13-E2 · A learning rate of 0.5

Redo the update step from w₁ = 0.5 and w₂ = 1.5 with a learning rate of 0.5. What is the new loss?

<details>
<summary>Solution T13-E2</summary>

w₁ = 0.5 + 0.5 × 1.5 = 1.25 and w₂ = 1.5 + 0.5 × 0.5 = 1.75. Forward pass: h = 2.5, ŷ = 4.375, L = (2.375)² / 2 ≈ 2.82. The loss rises from 0.125 to 2.82, because the step is so long that it overshoots the bottom. The gradient only gives the direction. The step length has to be chosen separately.

</details>

### Exercise T13-E3 · The vanishing gradient

The largest derivative of sigmoid is 0.25. Through 10 sigmoid layers, at most what factor is the gradient multiplied by? What about 20 layers?

<details>
<summary>Solution T13-E3</summary>

0.25¹⁰ ≈ 9.5 × 10⁻⁷, less than one millionth. 0.25²⁰ ≈ 9.1 × 10⁻¹³. This is an upper bound, because the weights also multiply in, but it shows why a deep network with sigmoid in every layer is very hard to train.

</details>
