**Output.** Choose the assignment level when customers all see the same change, calculate results by branch and state the conditions for inference. The example replaces signage at eight branches.

## M17.01 · Choose the assignment level by how the intervention works

A sign at the door affects everyone at that location. If you assign by individual customer, customers still see the same sign. Randomising by branch helps limit contamination within one location. Record a rule for when one customer visits several places. If branches share staff or readers, effects can still spill over. [World Bank on spillover effects in experiments](https://blogs.worldbank.org/en/impactevaluations/designing-experiments-to-measure-spillover-effects)

A has four branches with completion rates of 20%, 25%, 25% and 30%, averaging 25%. B has 25%, 30%, 30% and 35%, averaging 30%. The difference is +5 points by average branch. The branch average answers a question about a typical service location, while pooling by person describes the observed customer mix. If sizes differ, the two results can diverge.

## M17.02 · Report sample size by cluster

Eight branches with 100 customers each make 800 observations and eight units of assignment. Customers at the same branch may be more alike because they go through the same process. With equal cluster sizes and an intra-cluster correlation of 0.03, the design effect is about `1 + (100 − 1) × 0.03 = 3.97`. Dividing 800/3.97 ≈ 202 only expresses relative precision in a simple model. The calculation does not create more independent units of assignment. Size the sample and analyse by the number of clusters, the stratification and the original outcomes. [World Bank on intra-cluster correlation](https://blogs.worldbank.org/en/impactevaluations/tools-of-the-trade-intra-cluster-correlations)

## M17.03 · Check movement between the two groups

If B customers go to A to avoid crowds, traffic at both places can change. Record the connections before the test, the rule for analysing by unit of assignment and how exposure is measured. Choose guardrail metrics such as waiting time or the number who leave the queue, and keep the measurement rules from [M10](10-dac-ta-su-kien.md). A few clusters can still help you learn about operations; the conclusion must stay within its scope and state its uncertainty.

### Exercise M17-E1 · Weighted pooling

Two branches have 20/100 and 90/300 completions. Calculate the branch average and the pooled rate.

<details>
<summary>Solution M17-E1</summary>

The branch average is (20% + 30%)/2 = 25%. Pooled by customer, it is 110/400 = 27.5%. The larger branch carries more weight in the pooled figure. Choose according to the goal you set.

</details>

### Exercise M17-E2 · Measuring 100 more visits

Compare adding visits at existing branches with adding new branches to increase information.

<details>
<summary>Solution M17-E2</summary>

With a positive intra-cluster correlation, adding independently assigned branches usually provides more valuable information than many visits at the same place. Check the cost, feasibility, number of clusters and assignment method. Plan power for the cluster design instead of only increasing the total number of people.

</details>

### Exercise M17-E3 · Customers see the sign at both places

Group B often goes to A. Write what to check and how to report.

<details>
<summary>Solution M17-E3</summary>

Record the assigned branch, the exposure branch and the outcome to assess the degree of contamination. Report by the predefined method and note the limitation due to spillover. If you need to separate the spillover effect, design the next round with enough clusters and analysis rules, instead of reassigning customers by where they moved.

</details>
