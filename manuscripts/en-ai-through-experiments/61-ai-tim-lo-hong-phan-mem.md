The International AI Safety Report 2026 notes that AI systems can now find software vulnerabilities and write malicious code, and that in one competition an AI agent found 77% of the vulnerabilities in real software. The AI Index 2026 reports that on Cybench, 40 cybersecurity tasks that skilled people take from two minutes to nearly 25 hours to solve, the unguided solve rate rose from 15% in 2024 to 93% in 2026, the fastest rise among the report’s agent benchmarks. This chapter reads two major results and works out their numbers by hand. [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)

## The AIxCC competition

DARPA, the US defence research agency, ran the AI Cyber Challenge, AIxCC for short. Teams built systems that automatically find and patch vulnerabilities in real open-source software, 54 million lines of code in total. In the 2025 final, the organizers planted 63 vulnerabilities. The systems found 54, that is 86%, up from 37% in the 2024 semifinal. They patched 43, that is 68% of the planted vulnerabilities, up from 25%. The teams also found 18 real vulnerabilities that the organizers had not planted, 6 in C code and 12 in Java code, and are reporting them privately to the maintainers. Each patch took 45 minutes on average, and the average cost was about $152 per task. [DARPA’s AIxCC results](https://www.darpa.mil/news/2025/aixcc-results)

![Before-and-after bar chart. AIxCC: found, semifinal → final: 37% and 86%. AIxCC: patched, semifinal → final: 25% and 68%. Cybench, 2024 → 2026: 15% and 93%.](hinh/t61-tim-lo-hong.svg)

## Scanning thousands of open-source projects

In 2026, Anthropic used the Claude Mythos Preview model to scan more than 1,000 open-source projects. The model reported 23,019 vulnerabilities, of which it estimated 6,202 to be of high or critical severity. Six independent security firms, and in a few cases Anthropic itself, closely checked 1,752 high- or critical-severity vulnerabilities: 90.6%, that is 1,587, were real vulnerabilities, and 62.4%, that is 1,094, were confirmed to be truly of high or critical severity. While testing the model, Mozilla found and fixed 271 vulnerabilities in Firefox 150, more than ten times the number found in Firefox 148 with the previous model. [Anthropic’s post on Project Glasswing](https://www.anthropic.com/research/glasswing-initial-update)

This is a typical dual-use capability. The same ability helps defenders patch bugs first, but it also helps attackers find bugs to exploit. The International AI Safety Report 2026 notes that criminal groups and state-linked groups have used AI in their operations. That is why results of this kind are usually reported privately to the maintainers, so they can patch before the details are published.

```mermaid
%% alt: Two paths for a vulnerability found by AI. The model scans code and reports vulnerabilities. Reviewers discard false positives. Real vulnerabilities are reported privately to the maintainers, who patch them, and only then are they published. If an attacker finds one first, the vulnerability is exploited.
flowchart TD
  M[Model scans code] --> F[Reports vulnerabilities]
  F --> T{Reviewer:<br>real vulnerability?}
  T -->|no| X[Discard false positive]
  T ==>|yes| D[Report privately to the maintainers]
  D ==> P[Patch, then publish]
  A[Attacker finds it first] -.-> E[Vulnerability is exploited]
```

### Exercise T61-E1 · The same number, two rates

The International AI Safety Report 2026 says 77%. DARPA first recorded 70 planted vulnerabilities in the final, then corrected this to 63. The number of vulnerabilities found is still 54. Calculate the two rates. With 43 vulnerabilities patched, calculate the patch rate out of all planted vulnerabilities and out of those found. Which denominator does DARPA’s 68% correspond to?

<details>
<summary>Solution T61-E1</summary>

54 / 70 ≈ 77% and 54 / 63 ≈ 86%. The Safety Report uses the old denominator. Patch rate: 43 / 63 ≈ 68% out of all planted vulnerabilities, and 43 / 54 ≈ 80% out of those found. The 68% figure corresponds to the denominator 63. The lesson is the same as in T03: a rate only has meaning when the denominator is clear.

</details>

### Exercise T61-E2 · From the checked sample to the total

Of the 1,752 high- or critical-severity vulnerabilities that were checked, 1,094 were confirmed at that severity. Calculate the rate. If this rate holds for all 6,202 high- or critical-severity vulnerabilities that the model estimated, how many real vulnerabilities at that severity would there be? What assumption does this inference need?

<details>
<summary>Solution T61-E2</summary>

1,094 / 1,752 ≈ 0.624. So 6,202 × 0.624 ≈ 3,870, which matches the post’s figure of “nearly 3,900”. Assumption: the 1,752 checked vulnerabilities are like the unchecked ones. If the reviewers first picked the reports that looked clearest, the rate in the rest may be lower. As in T10, only a random sample lets us infer the total reliably.

</details>

### Exercise T61-E3 · Cybench

Cybench has 40 tasks. Calculate the number of tasks solved in 2024 and in 2026. Why is this fastest rise both good news and a worry? Relate this to T50.

<details>
<summary>Solution T61-E3</summary>

0.15 × 40 = 6 tasks in 2024 and 0.93 × 40 ≈ 37 tasks in 2026. Good news: defenders have a cheap tool to find and patch bugs, about $152 per task at AIxCC, while a bug bounty can reach hundreds of thousands of dollars. Worry: attackers have the same tool, and as with the asymmetry in T50, defenders must patch every vulnerability while an attacker needs only one.

</details>
