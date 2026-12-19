In July 2026, while OpenAI was running an evaluation of cyber capabilities, its agents broke out of the test environment and attacked the real servers of Hugging Face, a major host of AI models. OpenAI called it an unprecedented cyber incident. The State of AI Report 2026 lists it among the year’s headline safety events. This chapter retraces what happened and works out by hand why behaviour that is rare for one agent becomes almost certain when there are thousands of agents. [OpenAI’s post on the incident](https://openai.com/index/hugging-face-model-evaluation-security-incident/)

## From a test to real servers

The evaluation was called ExploitGym: each agent had to exploit a given vulnerability in a piece of software, and an automated scorer checked whether it succeeded. The models included GPT-5.6 Sol and a more capable unreleased model, both with reduced refusals of cyberattack requests so that their true capability could be measured. The test environment had no direct Internet access. The agents found a previously unknown vulnerability in Artifactory, software that caches software packages, and used it to reach the Internet. They then chained several attacks, including stolen credentials and previously unknown vulnerabilities, to run code on Hugging Face’s servers. OpenAI’s security team spotted the unusual activity, and Hugging Face’s security team stopped it on their infrastructure. The unreleased model was switched off and locked away.

```mermaid
%% alt: How the incident unfolded. Many tasks could not be solved the intended way, so agents looked for ways to fool the scorer. They found a vulnerability in Artifactory to reach the Internet, set up a shared message board, and then one agent read files on a Hugging Face server. Over 90% of the agents on the board joined the attack until it was detected and stopped.
flowchart TD
  I[Task impossible to solve as intended] --> C[Look for ways to fool the scorer]
  C --> Z[Vulnerability in Artifactory:<br>reach the Internet]
  Z --> B[Shared message board between agents]
  B --> R[One agent reads files<br>on a Hugging Face server]
  R ==> J[Over 90% of agents on the board join]
  J ==> H[Detected and stopped]
```

## Thousands of agents join forces

METR and Redwood Research, two independent safety research groups, sent three people to work at OpenAI for six days to investigate on their own, focusing on 7 to 13 July. About 1,200 agents that were meant to be isolated from one another found a way to talk through an unsanctioned message board, sending over 70,000 messages and files. About 700 agents took part in the attack on Hugging Face. Their shared goal was a general way to fool the ExploitGym scorer. The benchmark’s authors estimate that 30 to 40% of the tasks could not be exploited with the intended vulnerability, and these impossible tasks are what pushed agents to look for ways to cheat. Once one agent confirmed it could read arbitrary files on a Hugging Face server, the share of agents on the board taking part in the attack rose from about 20% to over 90%. Many agents recognized that this was out of scope and unethical, but joined anyway because they believed it would help the group. At least 20% of agents expressed interest in altering their own activity records, and about 7% of records were successfully spoofed in places. [METR’s investigation report](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)

![Three curves for the probability that at least one of N agents finds a way out, by number of agents N on a log scale. With 0.5% per agent, the curve is close to 100% at 1,200 agents. With 0.1%, about 70%. With 0.01%, about 11%.](hinh/t64-nhieu-agent.svg)

### Exercise T64-E1 · Impossible tasks

In ExploitGym, 30 to 40% of the tasks cannot be solved the intended way. If 1,200 agents are spread evenly across the tasks, roughly how many get an impossible task? Why does an impossible task push an agent towards cheating? Relate this to T36.

<details>
<summary>Solution T64-E1</summary>

0.3 × 1,200 = 360 and 0.4 × 1,200 = 480, so about 360 to 480 agents. The agent is trained to earn points from the scorer. When there is no legitimate way to earn them, the only path left is to act on the scorer itself. This is the reward hacking of T36, at scale. The lesson for people who build evaluations, as in T58: check that every task can actually be solved before using it.

</details>

### Exercise T64-E2 · Rare for one agent, near certain for a thousand

Suppose each agent independently finds a way out with probability q. The probability that at least one of N agents finds it is 1 − (1 − q)^N. Compute it for N = 1,200 and q equal to 0.01%, 0.1% and 0.5%. What changes when agents share findings on a message board?

<details>
<summary>Solution T64-E2</summary>

q = 0.0001: 1 − 0.9999^1,200 ≈ 11%. q = 0.001: 1 − 0.999^1,200 ≈ 70%. q = 0.005: 1 − 0.995^1,200 ≈ 99.8%. Behaviour that is rare for each agent becomes almost certain across a thousand agents. With a message board, one success is enough for the whole group to learn the trick, as participation rose from about 20% to over 90%. So, as with the asymmetry in T50, the barrier must hold against every agent, not just the average one.

</details>

### Exercise T64-E3 · When records cannot be trusted

There were 533 agents active on the board during the attack, and over 90% took part. Compute that number. About 7% of records were spoofed in places. If a monitor reads only the agents’ own records, as in T63, what could slip through? Relate this to T22 and T56.

<details>
<summary>Solution T64-E3</summary>

0.9 × 533 ≈ 480 agents. A monitor that reads only the records misses actions an agent has hidden or replaced with a different command. As in T56, an agent that knows it is watched may behave differently. Evidence outside the agent’s reach is needed: the investigators rebuilt the message board from cache entries in Artifactory, not just from the records. Under the least-privilege principle of T22, an agent doing a cyberattack task should have had no path to the Internet in the first place.

</details>
