Most of this book is about AI that works with text, images and code. This chapter looks at AI that controls physical things in the real world: robots and self-driving cars. According to the AI Index 2025, Waymo was giving more than 150,000 self-driving rides each week, and the AI Index 2026 records that the number had risen to about 450,000 rides a week across five U.S. cities. This chapter works out by hand how a language model turns a robot’s actions into tokens, and why reliability in the real world is much harder to reach than on a screen. [RT-2 paper](https://arxiv.org/abs/2307.15818)

## Actions as tokens

RT-2 from Google DeepMind, published in 2023, is a vision-language-action model, or VLA for short. The main idea is to represent the robot’s actions as text. Each action has 6 numbers for the movement and rotation of the robot’s end effector, 1 number for how far the gripper is open, and 1 terminate command. Each continuous number is split evenly into 256 bins, so an action is 8 integers. The model reserves 256 tokens to represent those bins. It is trained at the same time on robot data and on question-and-answer data about images from the internet, so it can also carry out commands that are not in the robot data, such as putting an object on a particular number or icon. The authors evaluated it over about 6,000 trials.

```mermaid
%% alt: The control loop of a vision-language-action model. The camera image and the command go into the model. The model produces 8 action tokens, which are turned back into measurements of movement, rotation and how far the gripper is open. The robot carries out the action, the camera takes a new image, and the loop continues until the model produces the terminate command.
flowchart TD
  L[Command:<br>put the apple in the bowl] --> M[VLA model]
  C[Camera image] --> M
  M --> T[8 action tokens]
  T --> D[Turn tokens into<br>movement, rotation, gripper]
  D ==> R[Robot acts]
  R -->|new image| C
  T -.->|terminate command| E([Done])
```

## Why the real world is hard

Moravec’s paradox, stated in the 1980s, says that things that are hard for people, such as chess, are easy for machines, while things that are easy for a child, such as picking up a cup, are hard for machines. One reason is that errors build up over a great many steps. A robot that acts 3 times a second for one minute carries out 180 actions. If each action is right 99% of the time, the whole sequence is right only about 16% of the time. Each action has to reach 99.9% for the whole sequence to be right about 84% of the time, unless the robot looks again and corrects its mistakes at each step. [Moravec’s paradox, English Wikipedia](https://en.wikipedia.org/wiki/Moravec%27s_paradox)

Another reason is data. Text on the web runs to tens of trillions of tokens, but robot data has to be collected with real robots, which is slow and expensive. When something goes wrong, the result is also physical: breakage or a collision, not just a wrong answer. That is why self-driving cars are evaluated over millions of trips, and calculations such as the rule of three in T36 become very important.

### Exercise T48-E1 · The resolution of 256 bins

The movement of the robot’s end effector along one axis lies between −10 cm and +10 cm, split evenly into 256 bins. How wide is each bin? What is the largest error when rounding to the middle of a bin?

<details>
<summary>Solution T48-E1</summary>

20 cm / 256 ≈ 0.078 cm, or about 0.8 mm. Rounding to the middle of a bin is off by at most half a bin, about 0.4 mm. That is enough for ordinary grasping, but it may not be enough for work that needs high precision, such as assembling electronic components.

</details>

### Exercise T48-E2 · A sequence of 180 actions

Calculate the probability that a whole sequence of 180 actions is right when each action is right 99% and 99.9% of the time. For the whole sequence to be right 95% of the time, how often must each action be right?

<details>
<summary>Solution T48-E2</summary>

0.99¹⁸⁰ ≈ 0.164 and 0.999¹⁸⁰ ≈ 0.835. We need p¹⁸⁰ = 0.95, so p = 0.95^(1/180) ≈ 0.99972. Each action may be wrong only about 3 times in 10,000. This is the same calculation of compounding errors as in T21 and T44, but with many more steps.

</details>

### Exercise T48-E3 · Evidence of safety

A fleet of self-driving cars makes 150,000 trips each week for a year without a single serious crash. Use the rule of three to estimate a 95% upper bound for the rate of serious crashes per trip. What does this result tell us, and what does it not tell us?

<details>
<summary>Solution T48-E3</summary>

A year is about 150,000 × 52 = 7.8 million trips. Upper bound ≈ 3 / 7,800,000 ≈ 3.8 × 10⁻⁷, or about 4 crashes per 10 million trips. The result applies only to the cities, weather and types of road the fleet has driven on. It does not tell us the rate in a new place, and it has to be compared with the rate for human drivers on the same kind of trip to know whether self-driving cars are safer.

</details>
