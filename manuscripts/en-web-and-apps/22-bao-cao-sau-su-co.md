On Tuesday morning, the class registration page returned errors to some users for 45 minutes. The incident has been fixed. The team lead needs a post-incident report to decide whether to postpone a new feature. The report is not meant to find someone to blame. It describes what happened, the measured impact, the contributing causes and the actions to take, each with an owner and a deadline. [Google SRE, postmortem culture](https://sre.google/sre-book/postmortem-culture/)

## A timeline from timestamped sources

Take the timestamps from the deployment log, the error chart and the on-call messages, and record them in the same time zone. At 10:00, a new release changed the database connection configuration. At 10:02, the error rate rose from the baseline of 0.1% to about 12%. At 10:15, an alert reached the on-call engineer. At 10:40, the on-call engineer decided to roll back to the previous release. At 10:47, the error rate returned to baseline. The period from 10:02 to 10:15 is the time to detect. The period from 10:15 to 10:47 is the time to recover. These two periods need different measures.

## Impact in numbers

Average traffic is 400 requests per minute. In 45 minutes there were 18,000 requests. At a 12% rate, 2,160 requests failed. The baseline alone produces about 18 errors, so the incident caused about 2,142 extra errors. With a target of 99.9% good requests every 30 days, the monthly error budget is 0.1% × 17,280,000 = 17,280 requests. The budget counts every failed request, so the 45 minutes of the incident used 2,160 / 17,280 = 12.5% of it. Also state the number of affected users if you can count them from the logs. Make clear that the number of failed requests is not the number of users, because one person may retry many times.

### Exercise W22-E1 · Writing action items

One action item says "be more careful when changing configuration". Rewrite it as two actions that can be checked.

<details>
<summary>Solution W22-E1</summary>

Add a database connection check to the post-deployment tests; owner: the platform team; deadline: Friday. Lower the alert threshold so it fires when the error rate exceeds 2% for 3 minutes; owner: this week's on-call engineer; deadline: Thursday. Each action has a checkable outcome and one owner.

</details>

### Exercise W22-E2 · Detecting sooner

If the alert had arrived at 10:05 and every later step had been as fast as before, how much error budget would the incident have used?

<details>
<summary>Solution W22-E2</summary>

From alert to return to baseline took 32 minutes. With an alert at 10:05, the incident ends at 10:37 and lasts 35 minutes. The number of errors is 35 × 400 × 12% = 1,680, about 9.7% of the budget. Detecting 10 minutes sooner saves 480 failed requests.

</details>

### Exercise W22-E3 · A blaming sentence

Fix the sentence "H. deployed the wrong configuration so the system went down".

<details>
<summary>Solution W22-E3</summary>

The 10:00 release contained an incorrect connection configuration. The release process had no connection check step, so the error was not stopped before it reached users. The new sentence describes the system conditions that let the error through and leads directly to what needs fixing.

</details>
