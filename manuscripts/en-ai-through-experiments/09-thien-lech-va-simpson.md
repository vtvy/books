A company uses a model to screen job applications. The share of applications selected differs between two groups of applicants. Is that bias in the model, or is there another reason? This chapter calculates selection rates, applies the four-fifths rule, then splits the data by department and meets Simpson’s paradox. [Simpson’s paradox, English Wikipedia](https://en.wikipedia.org/wiki/Simpson%27s_paradox)

## Selection rates and the four-fifths rule

Group A has 200 applications and the model selects 60, a rate of 30%. Group B has 150 applications and the model selects 27, a rate of 18%. The ratio of the two rates is 18 / 30 = 0.6. The 1978 hiring guidelines of US federal agencies use a rule of thumb. If one group’s selection rate is below four fifths, or 80%, of the rate of the highest group, that is generally taken as a sign of adverse impact that needs looking into. 0.6 is below 0.8, so this result must be examined further. [Disparate impact, English Wikipedia](https://en.wikipedia.org/wiki/Disparate_impact)

The four-fifths rule is a threshold for starting to ask questions, not a statistical test and not proof of discrimination. With small groups, the ratio can swing widely by chance alone. With large groups, a difference smaller than the threshold can still be a concern.

## Splitting by department

Applications go to two departments with different levels of competition. Department X: group A 150 applications, 54 selected (36%), group B 30 applications, 12 selected (40%). Department Y: group A 50 applications, 6 selected (12%), group B 120 applications, 15 selected (12.5%). Within each department, group B is selected at the same or a higher rate than group A. Added together, group B is far lower.

This is Simpson’s paradox. Group B applied mostly to department Y, where everyone finds it hard to be selected. Group A applied mostly to department X, where it is easier. The overall figure mixes two things: how the model scores each application, and where applicants applied. Splitting by department shows the model does not score group B more harshly within the same department. But the question is not closed: why did group B crowd into department Y, and did the job adverts reach both groups equally?

### Exercise T09-E1 · The ratios

Calculate the ratio of selection rates B / A in each department. Apply the four-fifths rule.

<details>
<summary>Solution T09-E1</summary>

Department X: 40% / 36% ≈ 1.11. Department Y: 12.5% / 12% ≈ 1.04. Both are above 0.8, and above 1, so within each department there is no sign of adverse impact against group B. The overall ratio of 0.6 comes from how applications are spread across the two departments.

</details>

### Exercise T09-E2 · Checking the sums

Show that the department figures add up to the overall figures.

<details>
<summary>Solution T09-E2</summary>

Group A: 150 + 50 = 200 applications, 54 + 6 = 60 selected. Group B: 30 + 120 = 150 applications, 12 + 15 = 27 selected. This matches 30% and 18%. Always check the sums before interpreting a split table, because one wrong cell can create a false paradox.

</details>

### Exercise T09-E3 · Writing the conclusion

Write a conclusion for the report to the HR department.

<details>
<summary>Solution T09-E3</summary>

“Overall, group B’s selection rate is only 0.6 times group A’s, below the four-fifths threshold. Split by department, group B’s rate is equal to or higher than group A’s in each department, so the gap comes from group B applying more often to department Y. The reason for that pattern should be investigated before concluding the process is fair.”

</details>
