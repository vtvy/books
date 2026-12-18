This capstone builds a quarterly report for an evening class ad campaign, reusing the unique-user counting from M19, the frequency cap from M20 and the experiment report from M22. All data are simulated. The report is for the team lead, who must decide whether to continue the campaign and whether to change the frequency cap. [Binomial proportion confidence interval, English Wikipedia](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)

## Quarterly data

The monthly table shows reach of 3,000, 2,800 and 3,200 people. The anonymised ID list for the whole quarter gives 6,100 unique people. Total impressions are 30,000, each costing 200 VND. Distribution by person: 2,000 people saw the ad exactly once, 1,500 people exactly 2 times, and 2,600 people 3 or more times. Chapter M20 recommended a cap of 2 impressions, but the campaign has not applied it.

To measure impact, 10,000 people in the target group were randomised. 5,000 people were in the group that could see the ad, and 5,000 were in a control group that did not. The sign-up rate was 4.2% in the ad group and 3.6% in the control group.

## Deliverable

Submit a five-sentence report following chapter M22, with three supporting tables: reach, frequency, impact. Each table states the counting unit in the column names.

### Exercise M23-E1 · Reach

What is wrong with the total row “quarterly reach = 9,000”? What is the average frequency?

<details>
<summary>Solution M23-E1</summary>

9,000 is the sum of monthly reach, double-counting people who appear in several months. Quarterly reach is 6,100 unique people. Average frequency is 30,000 / 6,100 ≈ 4.9 impressions per person.

</details>

### Exercise M23-E2 · Impressions above the cap

Measured against a cap of 2 impressions, how many impressions were above the cap, and how much money was spent on them?

<details>
<summary>Solution M23-E2</summary>

Under a cap of 2, the impressions that could be kept are 2,000 × 1 + 1,500 × 2 + 2,600 × 2 = 10,200. The excess is 30,000 − 10,200 = 19,800 impressions, costing 3,960,000 VND. This is a cost, not a certain loss. The benefit of those impressions depends on the marginal value estimates in M20.

</details>

### Exercise M23-E3 · Impact

Calculate the difference and the approximate 95% confidence interval, then write the conclusion sentence.

<details>
<summary>Solution M23-E3</summary>

The difference is 0.6 percentage points. The standard error is about 0.39 points, and the 95% interval runs from about −0.16 to +1.36 points. Conclusion: “The ad group signed up at a rate 0.6 percentage points higher, but the true increase could be anywhere from slightly negative to about 1.4 points, so we cannot yet rule out that the ads had no effect. We recommend applying a cap of 2 impressions to cut about 4 million VND spent on impressions above the cap, then measuring again next quarter.”

</details>
