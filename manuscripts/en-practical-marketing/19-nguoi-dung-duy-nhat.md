The weekly report shows 4 users in week 1 and 4 users in week 2. The two-week summary table shows 8. The channel table shows email 4, social media 5, total 9. When reconciling against the list of user IDs, the team finds only 6 people. Unique user counts do not add across weeks or channels, because one person can appear in several cells. This lesson rebuilds the numbers from user-level data. [HyperLogLog, English Wikipedia](https://en.wikipedia.org/wiki/HyperLogLog)

## Build the table from each visit

The simulated data have six anonymised user IDs. A visits through email in both weeks. B visits through social media in week 1. C visits through both channels in week 1. D visits through social media in week 2. E visits through both channels in week 2. F visits through social media in week 1 and through email in week 2.

| Cell | User IDs | Count |
|---|---|---:|
| Week 1 · email | A, C | 2 |
| Week 1 · social media | B, C, F | 3 |
| Week 2 · email | A, E, F | 3 |
| Week 2 · social media | D, E | 2 |

The four cells add up to 10. This is the number of distinct person–week–channel combinations, not the number of people. Week 1 has A, B, C and F, so 4 people; week 2 has A, D, E and F, so also 4 people. The two weeks have 6 people because A and F appear in both. Email has A, C, E and F; social media has B, C, D, E and F. Three people, C, E and F, used both channels, so the total is 4 + 5 − 3 = 6.

## Name columns by their counting unit

Each column must state its unit clearly: visits, person–week pairs, or unique users over which period. The total row of a unique-users column must be recounted from the list of user IDs. When you only need approximate counts on very large data, you can store a mergeable estimation structure such as HyperLogLog for each cell. The report then states the error. Anonymised user IDs are still data that need a retention period and access controls.

### Exercise M19-E1 · Returning the next week

Of week 1 users, what percentage return in week 2?

<details>
<summary>Solution M19-E1</summary>

Week 1 has A, B, C and F. The people present in both weeks are A and F. The return rate is 2/4 = 50%. The denominator is week 1 users, not the 6 people across both weeks.

</details>

### Exercise M19-E2 · Sign-up rate by channel

C and F sign up. One table shows “sign-up rate 2/9 = 22%”, with 9 being the total of the two channels. Correct it and add one metric by channel.

<details>
<summary>Solution M19-E2</summary>

The rate over unique users is 2/6 ≈ 33%. By channel, email has 2 of 4 people signing up (C, F) and social media has 2 of 5. These two rows do not add up to the total, because C and F are in both channels. Note this directly under the table.

</details>

### Exercise M19-E3 · Only the weekly table is left

Two weeks later, only the summary table remains: week 3 has 5 people, week 4 has 3 people, and the user IDs are gone. How many unique users do these two weeks have?

<details>
<summary>Solution M19-E3</summary>

It cannot be calculated exactly. The number is at least 5, if everyone in week 4 was also in week 3, and at most 8, if the two weeks share no one. Report the range 5–8 and record the reason. From the next period, store anonymised IDs or an estimation structure for each week.

</details>
