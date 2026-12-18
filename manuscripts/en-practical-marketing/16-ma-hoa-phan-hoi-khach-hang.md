**Output.** Write labelling rules, count feedback that covers several topics and check whether two people are reading the data the same way. The simulated case is feedback on booking at the Mộc library.

## M16.01 · Define the counting unit before labelling

The round has 50 voluntary responses, 12 of which report problems. Of these 12, 8 mention waiting time, 5 mention screen errors and 3 mention both. So 8 + 5 − 3 = 10 responses mention at least one of the two topics, and 2 are about something else. The total number of labels can exceed the number of people because one person can have several problems. Record whether the denominator is people who sent feedback, people who reported a problem or invited bookings, depending on the question. Do not use 8/50 as a frequency across all bookings if respondents self-selected.

A label definition includes inclusion conditions, exclusion conditions, hard examples and how to handle missing information. For example, “I waited but eventually got in” is labelled waiting time; “the schedule opens on Monday” does not by itself imply waiting. Have a small batch coded independently, then revise the rules, and keep a different sample for rechecking. [Pew Research Center on building coding rules for open-ended responses](https://www.pewresearch.org/global/2024/03/13/appendix-a-coding-methodology-democracy/)

## M16.02 · Separate agreement from agreement by chance

Two people independently code 40 responses for the “waiting time” label. This sample is reserved for checking the rules.

|  | B labels | B does not label | Total A |
|---|---:|---:|---:|
| A labels | 9 | 3 | 12 |
| A does not label | 6 | 22 | 28 |
| Total B | 15 | 25 | 40 |

Observed agreement is (9 + 22)/40 = 77.5%. Using each coder's labelled and unlabelled shares from the row and column totals, expected agreement under Cohen's marginal model is `(12×15 + 28×25)/40² = 55%`. Then `κ = (0.775 − 0.55)/(1 − 0.55) = 0.50`. Use the number to decide whether a review is needed, then read the 9 disagreements. Simple agreement and kappa can shift sharply with rare labels or skewed margins. Keep the table and examples rather than recording a single score. [Pew Research Center, an example using Cohen’s kappa to check coding](https://www.pewresearch.org/religion/2018/11/20/where-americans-find-meaning-methodology/)

## M16.03 · Choose the next step from the evidence

If waiting happens mostly when a session opens, compare the times in operational records and observe on site. Separate feedback about slow email confirmation from slowness at the desk. Choose one small change, define how to measure it and record conditions that could change the result. Keep the original feedback under access controls; summary reports should avoid content that lets readers identify the sender.

### Exercise M16-E1 · Count three groups

From 8 mentions of waiting, 5 mentions of the screen and 3 mentions of both, calculate the number mentioning only waiting, only the screen and at least one.

<details>
<summary>Solution M16-E1</summary>

Waiting only: 8 − 3 = 5. Screen only: 5 − 3 = 2. At least one: 5 + 2 + 3 = 10. If you report a rate within the 12 problem reports, write 10/12 ≈ 83.3% with exactly that denominator.

</details>

### Exercise M16-E2 · Recheck the disagreements

In the table of 40, how many responses did A and B label differently? Which group should you review first?

<details>
<summary>Solution M16-E2</summary>

There are 3 + 6 = 9, or 22.5%. Review both disagreement cells, especially examples that easily confuse “waiting for email” and “waiting on site”, then clarify the definition. After revising, test on a new batch and keep the before and after results.

</details>

### Exercise M16-E3 · A small sample with one serious report

One response shows signs of a large impact, but that label appears rarely. Describe how to prioritise.

<details>
<summary>Solution M16-E3</summary>

Use frequency to understand prevalence in the sample and a separate track to verify the impact of the serious report. Record the owner and the evidence to check. In the summary, present it as one response that needs review instead of generalising from a single case, and do not ignore it just because it is rare.

</details>
