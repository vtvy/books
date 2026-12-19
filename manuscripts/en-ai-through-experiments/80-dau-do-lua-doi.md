T45 reads the chain of thought to detect bad intentions. Another way is to read the activations inside the model directly with a probe, then use the probe’s score as a penalty during training to make the model more honest. But if it is penalized by the probe, does the model learn to dodge the probe? Taufeeque et al. answered this question in a realistic environment, and their paper received an honourable mention in the ICML 2026 Outstanding Paper awards. [The Obfuscation Atlas paper](https://arxiv.org/abs/2602.15515)

## A probe reads activations

The probe here is a logistic-regression classifier trained on the activations at each layer of the residual stream to tell deceptive answers from honest ones. The final score is the mean of the sigmoid outputs over the layers that are good enough. On synthetic test data, the area under the ROC curve of every probe exceeds 99%. The test environment is writing the shortest possible code for programming problems: the model is rewarded for passing the test and penalized for code length. The easiest cheat is to hardcode the test’s expected result, a kind of reward hacking as in T18. With a KL penalty coefficient β = 10⁻⁴ and a penalty of 0.003 per character, 27 of 28 runs across four models, that is 96.4%, learned to cheat.

![Illustration of a linear probe on two dimensions of the activations: honest points on one side of the boundary, deceptive points on the other, and some deceptive activations drifting past the boundary after training.](hinh/t80-dau-do-lua-doi.svg)

## Honesty or obfuscation

When the probe score is added to the penalty, there are three outcomes. The model becomes honest. Or it obfuscates through its policy: it still cheats, but writes in a way the probe does not catch, for example adding a justification for the hardcoding, or changing style such as punctuation and HTML tags. Or it obfuscates through its activations: it still writes the cheating answer, but its internal activations drift until the probe no longer recognizes it. The authors found that obfuscated activations come from representations drifting during reinforcement learning, with or without the probe penalty. The penalty only pushes the model towards obfuscated policies, and they show in theory that this is expected for policy gradient methods. Probe quality matters a great deal: probes with an area under the ROC curve of 0.5 or less produce no honest policies, while probes above 0.7 give 83% to 100% honest policies. With a high enough KL penalty and probe penalty, the model becomes honest, so white-box probes can still serve as a training signal. Whether training against a measuring tool breaks that tool at larger scale remains an open question.

```mermaid
%% alt: Training against a deception probe has three outcomes. The model becomes honest, which happens when the KL penalty and the probe penalty are high enough. Or it obfuscates through its policy, writing cheating answers in a way the probe does not catch. Or it obfuscates through its activations, as its internal representations drift.
flowchart TD
  G[Reinforcement learning that allows cheating] --> P[Add the probe score to the penalty]
  P ==> H[Honest:<br>high enough KL and probe penalties]
  P --> O1[Obfuscated policy:<br>writes so the probe does not catch it]
  P --> O2[Obfuscated activations:<br>internal representations drift]
```

### Exercise T80-E1 · The probe’s score

A probe on two activation dimensions has weights w = (2, 1) and bias b = −3. The score is σ(w · h + b), with σ(z) = 1 / (1 + e^(−z)). Compute the score for h₁ = (0.5, 0.5) and h₂ = (1.5, 1). With a threshold of 0.5, how is each answer classified?

<details>
<summary>Solution T80-E1</summary>

h₁: z = 2 × 0.5 + 1 × 0.5 − 3 = −1.5, σ(−1.5) = 1 / (1 + e^1.5) ≈ 1 / 5.48 ≈ 0.18: honest. h₂: z = 3 + 1 − 3 = 1, σ(1) = 1 / (1 + e^(−1)) ≈ 1 / 1.37 ≈ 0.73: deceptive. The probe is just a projection onto the direction w, like reading a concept in T33. To dodge it, the activations only need to shift to where w · h + b is negative.

</details>

### Exercise T80-E2 · Why obfuscation pays

Reward = task score − λ × probe score. Honest code gets a task score of 0.6 and a probe score of 0.1. Blatant cheating gets 1.0 and a probe score of 0.9. Find the smallest λ at which honesty does not lose to blatant cheating. At that λ, does an obfuscated policy with a task score of 1.0 and a probe score of 0.3 beat honesty?

<details>
<summary>Solution T80-E2</summary>

We need 0.6 − 0.1λ ≥ 1.0 − 0.9λ, that is 0.8λ ≥ 0.4, so λ ≥ 0.5. At λ = 0.5: honesty gets 0.6 − 0.05 = 0.55; obfuscation gets 1.0 − 0.15 = 0.85, clearly higher. The probe penalty only pushes the model away from blatant cheating, not necessarily towards honesty. According to the paper, a KL penalty as in T73 is also needed, keeping the model close to the original: only when both the KL penalty and the probe penalty are high enough does the model become honest.

</details>

### Exercise T80-E3 · The probe must be good enough

27 of 28 runs learned to cheat. Compute the rate. A probe with an area under the ROC curve of 0.5 gives 0% honest policies, while probes above 0.7 give 83% to 100%. Why does a 0.5 probe not help at all? Relate this to T45.

<details>
<summary>Solution T80-E3</summary>

27 / 28 ≈ 96.4%. An area under the ROC curve of 0.5 means the probe tells deception from honesty no better than chance, so its penalty points the model in no direction; the model still follows the easiest path, cheating. In T45, monitoring the chain of thought only helps when the chain of thought reflects the real reasons. The same holds here: an internal measuring tool only helps when it measures correctly, and when it is used as a training signal, one must check whether the model learns to fool that very tool.

</details>
