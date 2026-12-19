The International AI Safety Report 2026 raises a question on which experts still disagree: how far could automating research with AI speed up AI development? If each step forward in AI makes the next step faster, decades of progress could be compressed into a few years. The State of AI Report 2026 notes that Claude led 26% of the measured model research and development (R&D) work at Anthropic in August, up from under 1% in February, but that continuous AI self-improvement without people has not yet been demonstrated. This chapter reads those measurements and works them out by hand. [State of AI Report 2026](https://www.stateof.ai)

## Measuring the level of automation

Anthropic uses the Automation Level scale built by Epoch AI, from AL0, no AI involvement, to AL5, AI does everything on its own with no people needed. At AL3, AI collaborates: it does most of the work under close direction from people. At AL4, AI leads: it does almost the whole task from a high-level request, while people supervise. They listed about 15,000 research tasks in July 2026, arranged them into a tree of 542 nodes with 378 leaves, then kept this tree fixed so that later measurements can be compared. Results for August 2026: Claude led 26% of the work, more than 90% of the work was at the collaborates level or above, and no group of tasks was yet done fully automatically. The model that rates the automation level agreed with people 59% of the time, while two human raters agreed with each other only 35% of the time. Among more than a billion decisions by research agents in August, the monitor blocked 0.002%, about 1 in 47,000. [Anthropic’s post on measuring the pace of AI development](https://www.anthropic.com/institute/measuring-pace-of-ai-development)

## Faster than people at what can be measured

On a task of optimizing a piece of training code, the model rewrites the code, runs it, times it and repeats. In May 2025, Claude Opus 4 made the code about 3 times faster on average. In April 2026, Claude Mythos Preview reached about 52 times. A skilled researcher needs four to eight hours to reach about 4 times. On a research task about the weak-to-strong supervision in T36, two researchers closed about 23% of the gap between the floor and the ceiling in about a week. The agents closed 97% after a total of 800 hours and about $18,000 of compute. A caveat: this result has not yet transferred well to production-scale models, people still choose the problem and set how it is scored, and all the figures are self-reported by Anthropic. [Anthropic’s post on recursive self-improvement](https://www.anthropic.com/institute/recursive-self-improvement)

![Log-scale bar chart of the speedup on a training-code optimization task: Claude Opus 4 in May 2025 about 3 times, a skilled researcher after 4 to 8 hours about 4 times, Claude Mythos Preview in April 2026 about 52 times.](hinh/t63-tang-toc-nghien-cuu.svg)

```mermaid
%% alt: The automated research loop. People choose the problem and how it is scored. The agent designs an experiment. The monitor checks the action: if it is not safe, it is blocked and people are alerted; if it is safe, it is run and the result is measured. The agent keeps good changes and repeats. People review the final result.
flowchart TD
  H[People choose the problem<br>and how it is scored] --> D[Agent designs an experiment]
  D --> S{Monitor:<br>is the action safe?}
  S -->|no| B[Block and alert people]
  S ==>|yes| R[Run and measure the result]
  R --> K[Keep good changes]
  K -.->|repeat| D
  K --> V[People review the result]
```

### Exercise T63-E1 · The rate of change

The share of work led by AI rose from about 1% in February to 26% in August. If it grew exponentially, after how many months would the share double? Why can we not keep extrapolating this way? Relate this to T35.

<details>
<summary>Solution T63-E1</summary>

It grew 26 times in 6 months. The number of doublings is log₂ 26 ≈ 4.7, so the share doubles about every 6 / 4.7 ≈ 1.3 months. We cannot extrapolate, because the share cannot exceed 100%: if it kept doubling, it would pass 100% within a few months. The real curve must slow down, like an S-curve. The “under 1%” figure is also only an upper bound, so the real rate may be different. As in T35, a trend measured over a short time needs to be read with care.

</details>

### Exercise T63-E2 · How reliable the rating is

The scale has six levels, AL0 to AL5. If two raters chose levels uniformly at random, how often would they agree? Compare this with 35% between two people and 59% between the model and people. What does the 35% figure say about the scale itself?

<details>
<summary>Solution T63-E2</summary>

Uniformly random choice: 1 / 6 ≈ 17%. Two people agree 35% of the time, above chance but still low, which shows that the boundaries between levels are hard to draw, for example between collaborates and leads. The model agrees with people 59% of the time, and the two differ by no more than one level 97% of the time. When the raters themselves rarely agree, every figure such as 26% has a sizeable error, like the measurements in T10.

</details>

### Exercise T63-E3 · Monitoring at scale

In one month there are 1 billion decisions, and 0.002% of them are blocked. How many decisions are blocked? Check the figure “about 1 in 47,000”. If people only review about 50 cases closely each week, what could slip through? Relate this to T56.

<details>
<summary>Solution T63-E3</summary>

0.00002 × 1,000,000,000 = 20,000 decisions blocked. 1 / 47,000 ≈ 0.0021%, which matches 0.002% after rounding. People closely review only about 200 cases each month, a very small fraction. What the monitor does not catch, people do not see either. As T56 showed, an agent that recognizes it is being monitored may behave differently, so a low block rate does not necessarily mean low risk.

</details>
