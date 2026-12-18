A campaign shows an ad to the same person many times. The first impression usually has the largest effect; later ones add less. A frequency cap is the maximum number of times one person can see the ad in a period. This lesson chooses the cap by marginal value, meaning the benefit that the extra impression alone brings, and compares it with the cost of that impression. [Frequency capping, English Wikipedia](https://en.wikipedia.org/wiki/Frequency_capping)

## Reading marginal value

Suppose an experiment randomly assigned users to arms with caps of 1, 2, 3, 4 and 5 impressions. Comparing adjacent arms gives the incremental sign-up probability of each impression: the 1st is 2.0%, the 2nd 1.2%, the 3rd 0.6%, the 4th 0.3% and the 5th 0.1%. Each impression costs 200 VND. Each sign-up brings 30,000 VND of contribution.

The marginal value of each impression equals the incremental probability times 30,000: 600, 360, 180, 90 and 30 VND. The third impression brings 180 VND but costs 200. The most profitable cap is **2 impressions**. At a cap of 5, the average value per impression is (600 + 360 + 180 + 90 + 30) / 5 = 252 VND, higher than 200. The average makes the whole campaign look profitable, while the last three impressions each reduce profit.

## Why you need randomised arms

A typical report shows that people who saw the ad 5 times sign up more than people who saw it once. Heavy internet users see more ads and are also usually more interested, so the observed data mix the ad's effect with the viewers' characteristics. When you cannot run an experiment yet, state clearly that the cap in use is an assumption and plan to test nearby levels.

### Exercise M20-E1 · A higher sign-up value

If each sign-up brings 40,000 VND, what should the cap be?

<details>
<summary>Solution M20-E1</summary>

The marginal values become 800, 480, 240, 120 and 40 VND. The third impression has 240 > 200; the fourth has 120 < 200. The cap should be 3 impressions.

</details>

### Exercise M20-E2 · Profit at each cap

With a value of 30,000 VND, calculate the profit per person at caps of 2 and 5, assuming everyone sees the full number of impressions.

<details>
<summary>Solution M20-E2</summary>

Cap 2: benefit 960, cost 400, profit 560 VND. Cap 5: benefit 1,260, cost 1,000, profit 260 VND. The last three impressions are worth 300 but cost 600, losing 300 VND per person.

</details>

### Exercise M20-E3 · Does everyone see them all?

In practice, only 40% of users appear often enough to see a second impression. What changes in the calculation above?

<details>
<summary>Solution M20-E3</summary>

The decision for each impression still rests on that impression's marginal value, so a cap of 2 is still reasonable if the probabilities apply to the group that can see a second impression. Check whether this 40% group resembles the rest. If they are more interested, the incremental probabilities measured on the whole sample may not hold for this group.

</details>
