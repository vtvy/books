T22 looked at prompt injection, where an attacker hides instructions in data that an agent reads. This chapter looks at a different kind of attack: users write their own prompts to get past the model’s safety training. This is called jailbreaking, and such a prompt is called a jailbreak. The International AI Safety Report 2025 notes that adversarial training gives only limited robustness against new kinds of attack. This chapter works out by hand why an attacker has the advantage when allowed to try many times, and how much a layer of defence costs. [International AI Safety Report 2025](https://arxiv.org/abs/2501.17805)

## Trying enough times

Hughes et al. in 2024 proposed a very simple attack called Best-of-N. Take a request that is refused, change it at random, for example by shuffling letters or switching between upper and lower case, then send it again, until one version gets through. With 10,000 versions, the success rate reached 89% on GPT-4o and 78% on Claude 3.5 Sonnet. The method also works for images and audio, and the success rate rises steadily with the number of tries. [Best-of-N Jailbreaking paper](https://arxiv.org/abs/2412.03556)

The familiar calculation from T27 explains this. If each try gets through with probability p, then after N tries the probability that at least one gets through is 1 − (1 − p)ᴺ. A very small probability on each try still becomes almost certain when N is large enough. In practice the tries are not fully independent, because some requests are much harder than others. The authors found that the success rate rises in a shape close to a power law, a little slower than the independent model, but it still rises steadily over many orders of magnitude.

![Three curves of success rate against the number of tries N on a log scale, with 1%, 0.1% and 0.01% per try. The 1% curve is close to 100% from about 500 tries, and the 0.01% curve reaches about 63% at 10,000 tries. A black dot marks the real measurement for GPT-4o: 89% at 10,000 tries.](hinh/t50-be-khoa.svg)

## Defence and its cost

One kind of defence is to place classifiers at both the input and the output of the model, to block anything that breaks a set of rules written in plain words. In 2025 Anthropic trained such classifiers on synthetic data generated from the set of rules, and called them Constitutional Classifiers. In more than 3,000 estimated hours of attack attempts, no tester found a single jailbreak that worked across most of the target questions. The cost was a refusal rate on real traffic that rose by 0.38 percentage points, and a compute cost at inference time that rose by 23.7%. [Constitutional Classifiers paper](https://arxiv.org/abs/2501.18837)

Defence is hard because of an asymmetry: the defender must block every try, while the attacker needs only one to get through. That is why real systems usually combine several layers: safety training, classifiers, limits on the number of calls, monitoring for unusual behaviour, and least privilege as in T22.

### Exercise T50-E1 · The probability per try

Assume the tries are independent. What per-try probability p of getting through matches a rate of 89% after 10,000 tries? With that p, what is the success rate after 100 and after 1,000 tries?

<details>
<summary>Solution T50-E1</summary>

(1 − p)¹⁰⁰⁰⁰ = 0.11, so p = 1 − 0.11^(1/10,000) ≈ 2.2 × 10⁻⁴, or about 2 in 10,000. After 100 tries: 1 − (1 − p)¹⁰⁰ ≈ 2.2%. After 1,000 tries: ≈ 19.8%. Almost every single try is blocked, but a patient attacker still wins. Because real tries are not independent, this is only a rough estimate.

</details>

### Exercise T50-E2 · The cost of a layer of defence

A service receives 1 million valid requests each day and uses 1,000 GPU hours. When the classifiers with the figures above are added, how many more valid requests are refused each day, and how many GPU hours does the service use?

<details>
<summary>Solution T50-E2</summary>

0.38% × 1,000,000 = 3,800 more requests refused each day. GPU hours: 1,000 × 1.237 = 1,237 hours. This is a trade-off between safety, user experience and cost. As in T03, cutting false negatives usually comes with more false positives.

</details>

### Exercise T50-E3 · Asymmetry

A filter blocks each try with probability 99.9%, independently from one try to the next. An attacker tries 10,000 times. On average, how many tries get through? What is the probability that at least one gets through? Why does limiting the number of calls help?

<details>
<summary>Solution T50-E3</summary>

On average 10,000 × 0.001 = 10 tries get through. The probability that none gets through is 0.999¹⁰⁰⁰⁰ ≈ e⁻¹⁰ ≈ 4.5 × 10⁻⁵, so the probability that at least one gets through is almost exactly 1. Limiting the number of calls makes N smaller. With 100 tries, the probability of getting through falls to only 1 − 0.999¹⁰⁰ ≈ 9.5%. Good defence does not only make p small, but also makes N small and detects people who try too many times.

</details>
