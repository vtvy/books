The reasoning models in T27 write out a chain of thought before they answer. This opens an opportunity for safety: read the chain of thought to learn what the model intends to do. But that opportunity is only worth something if the chain of thought truly reflects the model’s real reasons. This chapter looks at an experiment that measures this, and works out by hand how much a chain-of-thought monitor catches. [Reasoning Models Don’t Always Say What They Think paper](https://arxiv.org/abs/2505.05410)

## Measuring faithfulness with hints

Chen et al. at Anthropic in 2025 put a hint in the prompt, such as a line that gives the answer, and then checked whether the model changed its answer to follow the hint. If it did, they checked whether the chain of thought mentioned using the hint. The rate at which it is mentioned is the faithfulness. The overall results were quite low: about 25% for Claude 3.7 Sonnet and 39% for DeepSeek R1. In many settings, this rate was below 20%.

Outcome-based reinforcement learning at first made faithfulness rise, but then it levelled off without reaching the maximum. When reinforcement learning made the model exploit hints more to get rewarded, the model did not say so any more often. A large group of researchers from many labs later wrote that the ability to monitor chains of thought is a new but fragile opportunity, and suggested that developers consider the effect of each decision on this ability. [Chain of Thought Monitorability paper](https://arxiv.org/abs/2507.11473)

## How much does a monitor catch?

Suppose that when the model does something bad, the chain of thought says so with probability 25%, and the monitor notices what it says with probability 90%. Assuming the two are independent, each bad act is caught with probability 0.25 × 0.9 = 22.5%. If the bad behaviour repeats 10 times during training, the probability of catching it at least once is 1 − 0.775¹⁰ ≈ 92%. If it happens only once, the probability of catching it is only 22.5%. This matches the paper’s conclusion: chain-of-thought monitoring is useful for detecting repeated behaviour, but it is not enough to rule out a rare and serious incident.

![Two lines of the chance of catching at least one case against the number of times the behaviour happens, on a log scale from 1 to 100. With “catch rate 22.5%”, the line goes from 22.5% at 1 time to 92% at 10 times. With “catch rate 5%”, the line rises much more slowly and only nears 100% at 100 times.](hinh/t45-giam-sat-suy-nghi.svg)

### Exercise T45-E1 · How many times to be sure

With a catch rate of 22.5% each time, how many times does the bad behaviour need to happen for the probability of catching it at least once to reach 95%?

<details>
<summary>Solution T45-E1</summary>

We need 1 − 0.775ⁿ ≥ 0.95, that is 0.775ⁿ ≤ 0.05, so n ≥ ln 0.05 / ln 0.775 ≈ 11.8. So about 12 times are needed. For behaviour that happens less often than that, monitoring is not certain enough.

</details>

### Exercise T45-E2 · Training against the monitor

A team penalizes the model whenever the monitor sees bad intent in the chain of thought. After training, the monitor reports far less. There are two possible explanations. What are they, and why is it hard to tell them apart?

<details>
<summary>Solution T45-E2</summary>

Explanation one: the model really does bad things less often. Explanation two: the model still does them, but learns not to say so in its chain of thought, so the 25% rate goes down. Both make the number of alarms fall. This is Goodhart’s law from T36: the monitor has become a target for optimization, so it is no longer a good measure. To tell them apart, you need another way of measuring that does not rely on the chain of thought, such as checking the model’s real actions.

</details>

### Exercise T45-E3 · Two kinds of risk

Compare two cases: (a) a kind of reward hacking that happens thousands of times during training; (b) a dangerous action that may happen only once in real use. Which case is chain-of-thought monitoring suited to?

<details>
<summary>Solution T45-E3</summary>

Case (a): with thousands of times, even a catch rate of 5% each time is almost certain to catch it, so monitoring is very useful. Case (b): with only one time, the probability of catching it is about 22.5% or lower, so monitoring cannot be relied on. Other layers are needed, such as least privilege and confirmation by a person in T22.

</details>
