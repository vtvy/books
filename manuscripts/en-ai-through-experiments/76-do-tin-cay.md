In T27, pass@k measures the probability that at least one of k tries is right. That number suits problems where someone checks the answer, but a sales assistant or a ticket-booking agent must get it right every single time. The 2026 review of AI research advises evaluating reliability, such as pass^k and multi-turn conversation, rather than a single try. This chapter works out both measures by hand. [τ-bench paper](https://arxiv.org/abs/2406.12045)

## Right all k times

Yao et al. in 2024 built τ-bench: an agent uses tools to serve simulated customers in two domains, retail and airline, and must follow each domain’s rules. They proposed pass^k, the probability that all k independent tries are right. For a task run n times with c successes, the unbiased estimate is pass^k = C(c, k) / C(n, k), while pass@k = 1 − C(n − c, k) / C(n, k), then averaged over tasks. With function calling, GPT-4o scores 61.2% on the first try in retail and 35.2% in airline. But the probability of getting a retail task right all 8 times is only about 25%. When the policy document is removed from the system prompt, the airline score falls from 33.2% to 10.8%.

![Plot of pass@k and pass^k for k from 1 to 8, illustrated with probability 0.6 per try: pass@k rises close to 1, pass^k falls to about 0.017. The two green dots are GPT-4o's real scores on τ-bench retail: 61.2% at k = 1 and about 25% at k = 8.](hinh/t76-do-tin-cay.svg)

## Lost in multi-turn conversation

Real users rarely state their whole request in one message. Laban et al. split each problem into several shards, revealing only one shard per conversation turn, and compared this with giving the full problem in one turn. Across 15 models, 600 problems from six kinds of task, and 10 runs per pair, more than 200,000 conversations in all, the average score fell by 39% in the multi-turn setting. They split the drop into two parts: aptitude, the 90th-percentile score over the 10 runs, fell by only 16%; unreliability, the gap between the 90th and 10th percentiles, rose by 112%. On average, the best and worst runs of the same problem were 50 percentage points apart. Models tend to guess early in the first turns, rush to a solution and then cling to it, and once they take a wrong turn they do not recover. Lowering the temperature of T07 to 0 does not save them either: unreliability stays at about 30%. This paper is one of the two Outstanding Papers of ICLR 2026. [LLMs Get Lost In Multi-Turn Conversation paper](https://arxiv.org/abs/2505.06120)

```mermaid
%% alt: Two ways of measuring reliability. pass^k requires all k tries of the same task to be right, and falls fast as k grows. Multi-turn conversation reveals the problem shard by shard; the model guesses early, clings to its first solution and does not turn back, so aptitude falls only slightly while unreliability more than doubles.
flowchart TD
  M[Measure a model] --> K[pass^k: run the same task k times]
  M --> H[Multi-turn conversation:<br>the problem is revealed shard by shard]
  K ==> K2[Must be right all k times:<br>falls fast as k grows]
  H --> H1[Guesses early, clings to its first solution]
  H1 ==> H2[Aptitude falls 16%,<br>unreliability rises 112%]
```

### Exercise T76-E1 · Estimating from four runs

A task is run n = 4 times and is right c = 3 times. Compute pass^1, pass^2 and pass@2 with the formulas above. Explain in words why pass@2 equals 1.

<details>
<summary>Solution T76-E1</summary>

pass^1 = C(3, 1) / C(4, 1) = 3/4 = 0.75. pass^2 = C(3, 2) / C(4, 2) = 3/6 = 0.5: of the 6 ways to pick 2 runs, 3 have both right. pass@2 = 1 − C(1, 2) / C(4, 2) = 1 − 0/6 = 1: there is only 1 wrong run, so no pair of runs can both be wrong. For the same task, pass@2 is 1 while pass^2 is only 0.5.

</details>

### Exercise T76-E2 · Why not 0.612^8

If every task had success probability 0.612 and tries were independent, what would pass^8 be? In reality it is about 25%. Suppose 25% of tasks are right every time, while 75% have success probability 0.483 per try. Check pass^1 and compute pass^8.

<details>
<summary>Solution T76-E2</summary>

0.612^8 ≈ 0.020, about 2%. With two groups: pass^1 = 0.25 × 1 + 0.75 × 0.483 ≈ 0.612. pass^8 = 0.25 × 1 + 0.75 × 0.483^8 ≈ 0.25 + 0.75 × 0.003 ≈ 0.252. The group of tasks that are right every time holds pass^8 at about 25%, while the other group contributes almost nothing. So pass^k tells how many tasks the agent does reliably, which pass^1 hides.

</details>

### Exercise T76-E3 · Unreliability

In multi-turn conversation, the average gap between the best and worst runs is about 50 points, after a 112% rise over single-turn. What is the gap in single-turn? If single-turn aptitude is 90 points and it falls by 16%, what is multi-turn aptitude? Why does lowering the temperature to 0 not help much?

<details>
<summary>Solution T76-E3</summary>

50 / 2.12 ≈ 23.6 points in single-turn. Multi-turn aptitude: 90 × (1 − 0.16) ≈ 75.6 points. The model can still do well, but not reliably every time. According to the authors, a single-turn conversation has little room to drift, while in a multi-turn conversation a single different token in an early turn can send the whole chain elsewhere. Moreover, current models are in practice not fully deterministic even at temperature 0.

</details>
