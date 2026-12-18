This capstone exercise reuses chapters W19, W20, W22 and W06 on a new feature of the Mộc Library: group room booking. One person pays 100,000 VND for three places, then invites two friends. The system must split each person's share of the money so it can refund correctly when someone cancels, limit invitation sending and produce a report when an incident happens. Do each part yourself before opening the solutions. All data is simulated. [Google SRE, postmortem culture](https://sre.google/sre-book/postmortem-culture/)

## Feature brief

The money is split evenly across three people in ascending order of member ID, using the integer largest-remainder split from chapter W19. The result is stored on each member row as soon as payment completes. The invitation endpoint uses the token bucket from chapter W20, with capacity 3 and a refill of 1 token every 20 seconds per account. The reliability target is 99.9% successful group bookings every 30 days, with average traffic of 50 requests per minute.

After release, a bug caused 8% of group booking requests over 20 minutes to be charged twice and then report an error. The system recorded exactly one booking per request, but the payment gateway received two charge commands.

## How to submit

Submit three parts. Part one is the split table and the refund amount when one person cancels. Part two is the timeline of invitations and HTTP responses. Part three is a post-incident report using the chapter W22 template, with the impact in numbers and two action items with owners. The reviewer checks each number against the solutions below.

### Exercise W23-E1 · Split and refund

Split 100,000 VND across three members M1, M2 and M3. M2 cancels. How much is refunded to M2, and do the stored shares of M1 and M3 change?

<details>
<summary>Solution W23-E1</summary>

The integer part is 33,333 for each person, totalling 99,999. The remaining VND goes to M1, the lowest ID. The result is 33,334, 33,333 and 33,333. M2 is refunded 33,333 VND from the stored figure. The shares of M1 and M3 stay the same and are not split again.

</details>

### Exercise W23-E2 · Sending five invitations

An account sends five invitations at second 0, then one more at second 30. What response does each one get?

<details>
<summary>Solution W23-E2</summary>

The first three invitations succeed. The next two get 429 with `Retry-After: 20`, because it takes 20 seconds to refill one token. At second 30, the bucket has 1.5 tokens, so the sixth invitation succeeds and 0.5 tokens remain.

</details>

### Exercise W23-E3 · Impact of the incident

Calculate the number of failed requests and the share of the error budget used, and explain why that figure is not enough to describe the severity.

<details>
<summary>Solution W23-E3</summary>

In 20 minutes there are 1,000 requests. 8% is 80 failed requests. The 30-day budget is 0.1% × 2,160,000 = 2,160 requests, so the incident used about 3.7%. This figure is small, but 80 customers were charged twice. The report must include the list of transactions to refund, the total refund amount and the refund deadline. Add an action item: send each charge command with a unique operation ID and store the result under that ID, as in chapter W06, with an owner and a deadline.

</details>
