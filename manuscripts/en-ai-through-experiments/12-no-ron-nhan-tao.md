This part goes from the small models of the earlier chapters to how ChatGPT, Claude and agents are built. The first building block is an artificial neuron: multiply each input by a weight, add them up, add a bias, then pass the result through an activation function. This chapter works out a few neurons by hand, shows that one neuron cannot solve the XOR problem, and joins two layers to solve it. [Perceptron, English Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

## Weighted sum and activation function

A neuron with two inputs computes z = w₁x₁ + w₂x₂ + b, then returns f(z). With the step function, f(z) = 1 if z ≥ 0, and 0 otherwise. Set w₁ = w₂ = 1 and b = −1.5, and you get an AND gate. For (0, 0), z = −1.5, so the output is 0. For (0, 1) or (1, 0), z = −0.5, so the output is 0. Only (1, 1) gives z = 0.5 and an output of 1.

The step function jumps suddenly, so you cannot take its derivative to learn by gradient descent as in T02. Modern networks use smoother functions. The sigmoid function σ(z) = 1 / (1 + e^(−z)) gives values from 0 to 1, with σ(0) = 0.5 and σ(2) ≈ 0.881. The function ReLU(z) = max(0, z) keeps positive numbers as they are and turns negative numbers into 0. ReLU is very cheap to compute and is a popular choice in deep networks. [Activation function, English Wikipedia](https://en.wikipedia.org/wiki/Activation_function)

![Graph of three activation functions for z from −3 to 3. The step function jumps from 0 to 1 at z = 0. Sigmoid rises smoothly through 0.5 at z = 0. ReLU is 0 when z is negative, then rises in a straight line.](hinh/t12-ham-kich-hoat.svg)

## The XOR problem and a two-layer network

XOR gives 1 when exactly one of the two inputs is 1: (0, 1) and (1, 0) give 1, while (0, 0) and (1, 1) give 0. A step neuron divides the plane with a straight line w₁x₁ + w₂x₂ + b = 0. No straight line can separate the two points (0, 1), (1, 0) from the two points (0, 0), (1, 1), because the segments joining each pair cross at the very center of the square. In 1969, Minsky and Papert used this limit to show a weakness of the single-layer perceptron.

Adding a hidden layer solves it. Neuron h₁ is an OR gate, with weights 1, 1 and bias −0.5. Neuron h₂ is the AND gate above. The output neuron computes h₁ − h₂ − 0.5, then passes it through the step function. For (0, 0): h₁ = 0, h₂ = 0, z = −0.5, output 0. For (0, 1): h₁ = 1, h₂ = 0, z = 0.5, output 1. For (1, 1): h₁ = 1, h₂ = 1, z = −0.5, output 0. The hidden layer moves the problem into a new coordinate system (h₁, h₂), where one straight line is enough to separate the points. Deep networks repeat this idea over many layers.

### Exercise T12-E1 · The OR gate

Check the truth table of neuron h₁, with weights 1, 1 and bias −0.5, for all four inputs.

<details>
<summary>Solution T12-E1</summary>

(0, 0): z = −0.5, output 0. (0, 1) and (1, 0): z = 0.5, output 1. (1, 1): z = 1.5, output 1. It is indeed an OR gate: the output is 1 when at least one input is 1.

</details>

### Exercise T12-E2 · Sigmoid and ReLU neurons

A neuron has x = (2, 1), w = (0.5, −1) and b = 0.5. Calculate z, then the output if it uses sigmoid and if it uses ReLU.

<details>
<summary>Solution T12-E2</summary>

z = 0.5 × 2 + (−1) × 1 + 0.5 = 0.5. Sigmoid gives σ(0.5) = 1 / (1 + e^(−0.5)) ≈ 1 / 1.607 ≈ 0.622. ReLU gives max(0, 0.5) = 0.5. If b is changed to −1, then z = −1, sigmoid gives about 0.269 and ReLU gives 0.

</details>

### Exercise T12-E3 · Checking the XOR network

Calculate the output of the two-layer network above for the input (1, 0). Why can we not just use one neuron with the sigmoid function instead of the step function?

<details>
<summary>Solution T12-E3</summary>

h₁ = OR(1, 0) = 1, h₂ = AND(1, 0) = 0, z = 1 − 0 − 0.5 = 0.5, output 1. This is correct for XOR. Sigmoid only softens the jump, and the boundary σ(z) = 0.5 is still the straight line z = 0. So one sigmoid neuron still cannot separate XOR. You need a hidden layer, that is, one more change of coordinates.

</details>
