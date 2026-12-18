**Output.** Compare the effect in two predefined groups, calculate the difference between the two effects and know when a separate experiment is needed to confirm it. The metric is people who open the page after assignment; each person appears in only one device row, defined before the test.

## M12.01 · State the hypothesis before splitting groups

The team suspects that showing the number of seats works differently on desktop and mobile. Record the hypothesis, how devices are classified before the intervention, the denominators, the measurement goal and whether users switch devices. If the device is inferred from the path after the intervention, the split may select groups that differ through the very behaviour being affected. Check the data contract in [M10](10-dac-ta-su-kien.md).

| Group | A opened / assigned | B opened / assigned | Difference B − A |
|---|---:|---:|---:|
| Desktop | 100 / 500 = 20% | 120 / 500 = 24% | +4.0 points |
| Mobile | 100 / 1,000 = 10% | 105 / 1,000 = 10.5% | +0.5 points |
| Pooled | 200 / 1,500 ≈ 13.33% | 225 / 1,500 = 15% | +1.67 points |

The pooled level is the result under the observed mix. If you report the unweighted average of +4 and +0.5, you get 2.25, which differs because desktop makes up only one third. Choose the number that fits the question, and record the mix and the denominators. [M07 on mix changes](07-nhom-quay-lai.md)

## M12.02 · Calculate the difference directly

The desktop effect minus the mobile effect is 4 − 0.5 = 3.5 points. To estimate an interval for this difference itself, add the approximate variances of the four proportions, assumed independent in this lesson, then take the square root. Use `p(1−p)/n` for each proportion. The standard error is about 2.95 points. The rough 95% interval is about −2.28 to +9.28 points. A difference in how certain two separate results are does not by itself show that the effects differ. Test the interaction directly on the difference in effects and state the range of uncertainty. If the groups overlap by account, replace the model that adds independent variances with a suitable method.

## M12.03 · Separate confirmatory analysis from idea hunting

An experiment can open up many more segments after you look at the numbers. Label them exploratory. State which groups were defined in advance, how many comparisons there are and the testing method. With ten valid tests in a defined family, dividing the 5% level into 0.5% per test is one Bonferroni approach to control the probability of at least one false positive in the family. This approach can reduce power. Use it only if it fits the problem and the plan, then confirm exploratory hypotheses with new data. [NIST on Bonferroni](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm)

### Exercise M12-E1 · Calculate under a new mix

Assume the future target is 50% desktop, 50% mobile, and the effect within each group carries over to that setting. Calculate the standardised difference.

<details>
<summary>Solution M12-E1</summary>

0.5 × 4 + 0.5 × 0.5 = 2.25 points. This is the effect under the assumed mix, provided the effect in each group carries over. Keep the pooled figure of +1.67 points for the experiment that ran; changing the target mix does not change the observed number.

</details>

### Exercise M12-E2 · Choose the scope of the conclusion

A report says “only desktop helps; mobile has no effect”. Correct it using the interval for the difference in effects.

<details>
<summary>Solution M12-E2</summary>

“The point estimate is higher on desktop, but the rough interval for the difference in effects includes 0. The data are not sufficient to conclude that the effect differs by device.” If device is an important decision hypothesis, use the useful between-group difference to size the sample for an interaction test.

</details>

### Exercise M12-E3 · A group found after looking

Among ten segments planned for analysis, one group has p = 0.02. Compare it with the chosen threshold of 0.005 and state the action.

<details>
<summary>Solution M12-E3</summary>

0.02 does not pass the plan's threshold. Report the result as an exploratory signal if appropriate, and review measurement quality, segment size and plausibility of the effect. If there is a product reason, build a separate confirmatory experiment and define the segment, metric and sample size in advance.

</details>
