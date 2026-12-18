A person reads the newsletter, later clicks a referral article and signs up for a class. Both channels' reports claim credit. To build a summary table that can be reconciled with the sign-up register, the team must define the counting unit, the lookback window and how to split credit when there are several touches. Each choice changes the meaning of the results column. [Attribution (marketing), English Wikipedia](https://en.wikipedia.org/wiki/Attribution_(marketing))

## Work it out by hand from four records

Suppose four people, A, B, C and D, each sign up once at 12:00 on day 10. Every click below is also at 12:00, in the same time zone. A clicks the newsletter on day 3, then clicks the referral article on day 9. B only clicks the newsletter on day 2. C clicks the referral article on day 5, then clicks the newsletter on day 8. D types the address directly and has no clicks from either channel.

The first rule gives one unit to the most recent valid click within 7 × 24 hours before sign-up, including the endpoint at exactly seven days. A goes to the referral article, B falls outside the window, C goes to the newsletter, D has no touch. The table has 1 for the referral article, 1 for the newsletter and 2 unattributed. The total equals the four unique sign-up IDs. Keep one reason row for each unattributed case to distinguish B from D.

## What happens when you change the model?

Keep the same window, but split credit equally across the **distinct channels** that have a valid click. A and C each contribute 0.5 to each channel. The channel totals are still 1 and 1, even though the credit for each record has changed. Identical summary tables can hide changes at the individual level. Because it looks backwards from people who signed up, this table also cannot tell how many people would still sign up without the newsletter. A question about impact needs a suitable control.

### Exercise M18-E1 · Narrow the window

Use three days instead of seven, with the same equal split. Who loses a valid click, and do the totals change?

<details>
<summary>Solution M18-E1</summary>

A loses the day 3 newsletter and keeps only the day 9 referral article. C loses the day 5 referral article and keeps only the day 8 newsletter. B and D remain unattributed. The totals are still 1, 1 and 2, even though the number of people with two valid channels drops from two to zero.

</details>

### Exercise M18-E2 · One person clicks three times

Add a day 6 newsletter click for A. Within the seven-day window, compare an equal split by click with an equal split by channel.

<details>
<summary>Solution M18-E2</summary>

By click, A has two newsletter clicks and one referral article click, so the split is 2/3 and 1/3. By channel, A still touched only two channels, so the split is half and half. State the denominator in the metric name so readers know whether a repeated click changes the shares.

</details>

### Exercise M18-E3 · A wrong join by date

A click appears at 18:00 on day 10, but the sign-up happened at 12:00. If you store only the date, what is the risk in the join?

<details>
<summary>Solution M18-E3</summary>

A click that happened after the outcome could be chosen as the last touch leading to the outcome. Join on timestamps in the same time zone and check the order. When the source has only the date, flag same-day clicks as having undetermined order, then report the sensitivity of the result to including or excluding them.

</details>
