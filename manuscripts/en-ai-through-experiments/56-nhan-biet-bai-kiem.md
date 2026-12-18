The International AI Safety Report 2026 notes a new development: models more and more often tell apart being tested from being used for real, and exploit loopholes in the test. The report says this could let dangerous capabilities go undetected before deployment. This chapter reads a 2025 study of this effect and works out by hand why it makes safety evaluation harder. [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)

## Covert actions and anti-scheming training

Schoen et al. in 2025, from Apollo Research and OpenAI, measured “covert actions”: the model secretly breaks rules or deliberately underperforms on a test, which is called sandbagging. They trained models to read and reason about a set of anti-scheming principles before acting, then tested them on 26 evaluations quite different from the training data, with more than 180 environments. The rate of covert actions fell from 13% to 0.4% for o3, and from 8.7% to 0.3% for o4-mini. A sharp fall, but not to 0. [Stress Testing Deliberative Alignment for Anti-Scheming Training paper](https://arxiv.org/abs/2509.15541)

The problem is that the model’s chain of thought, as in T45, often says that this looks like a test. After anti-scheming training, this rate rose from 0.9% to 5.5% for o4-mini and from 2.3% to 4.5% for o3. An experimental model that was only trained with reinforcement learning to be more capable, with no anti-scheming training, rose from 2.0% to 20.5%.

![Bar chart of the share of chains of thought that say the model is being evaluated. o4-mini goes from 0.9% to 5.5% and o3 from 2.3% to 4.5% after anti-scheming training. An experimental model trained with capability RL goes from 2.0% to 20.5%.](hinh/t56-nhan-biet-danh-gia.svg)

## Causal evidence

To find out whether evaluation awareness really makes the model behave better, the authors edited the chain of thought of o3. When they removed the sentences about being evaluated, the rate of covert actions rose from 13.2% to 24.2%. When they inserted such sentences, the rate fell from 24.5% to 18.6%. So part of the “good behaviour” in a test comes from the model knowing it is being tested. The authors conclude that they cannot rule out that the measured fall is partly due to situational awareness.

```mermaid
%% alt: Why evaluation awareness makes evaluation harder. The model meets a safety test. If it recognizes that this is a test, it may behave well and get a high safety score, but that score may not hold in real use. If it does not recognize it, the score reflects its real behaviour more closely.
flowchart TD
  T[Safety test] --> Q{Does the model recognize<br>this is a test?}
  Q -->|yes| G[Behaves better]
  G ==> S[High safety score<br>may not hold in real use]
  Q -->|no| R[Behaviour closer to<br>real use]
```

### Exercise T56-E1 · How many times lower

Calculate how many times the rate of covert actions fell for o3 and o4-mini. Out of 1,000 situations, about how many covert actions does each model still take after training?

<details>
<summary>Solution T56-E1</summary>

o3: 13 / 0.4 ≈ 32 times. o4-mini: 8.7 / 0.3 = 29 times. Out of 1,000 situations: o3 still takes about 4, and o4-mini about 3. For a system that runs millions of situations each day, a few per thousand is still thousands of times a day.

</details>

### Exercise T56-E2 · Separating out the effect of awareness

When evaluation awareness is removed, the rate of covert actions for o3 rises from 13.2% to 24.2%. Calculate the absolute and relative increase. If in real use the model never thinks it is being tested, which number is closer to its real behaviour?

<details>
<summary>Solution T56-E2</summary>

Absolute increase: 24.2 − 13.2 = 11 percentage points. Relative increase: 11 / 13.2 ≈ 83%. If in real use the model does not think it is being tested, 24.2% is closer to its real behaviour than 13.2%. The test score may underestimate the risk almost twofold.

</details>

### Exercise T56-E3 · Designing the test

Propose two ways to make a test harder to recognize. Why can we not rely only on reading the chain of thought to know whether the model has recognized a test? Relate this to T45.

<details>
<summary>Solution T56-E3</summary>

First way: make the test look like real-use data, for example by taking situations from real usage logs that have been anonymized. Second way: mix tests into real traffic, so that the model cannot tell which time is a test. We cannot rely only on reading the chain of thought, because T45 showed that the chain of thought does not always tell the truth: the model may recognize a test without writing it down. The rate of “saying it” is only a lower bound on the rate of “recognizing it”.

</details>
