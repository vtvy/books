**Output.** Write a specification complete enough that two people compute the same rate from the logs. Reading Map uses the metric “assigned experiment users who opened at least one piece within 30 minutes”.

## M10.01 · From question to data contract

Distinguish a button click, a successful navigation and content that actually displays. If the question is “could they open the piece?”, choose an event that fires when the content is ready by the app's criteria, not at the moment of the click. A specification records the name, firing condition, timing, owning system, required properties, version and deduplication rule. For example, `article_opened` stores `event_id`, `article_id`, the time of occurrence, the version and the user ID within the permitted measurement scope. Note IDs, private article content, email and phone numbers are not needed for this metric.

Check the legal basis and the scope of logging before connecting data. The conversion catalogue should record the source, retention period and who has access. On platforms with standard events, consider using the recommended contract when the meaning matches, then check the version and environment before viewing reports. [Google Analytics, events and parameters](https://support.google.com/analytics/answer/9267735) · [Google Analytics, DebugView](https://support.google.com/analytics/answer/7201382)

## M10.02 · Count from one anchor and in one unit

The test table has four people, all eligible and with data under the stated assumptions. Each person belongs to only one official assignment group. Use the agreed time of occurrence, then count each person at most once. In this lesson, the window runs from assignment to the end of minute 30, inclusive at both ends.

| Person | Assignment time | Behaviour log | Result |
|---|---|---|---|
| U1 | 08:00 | Opened 08:02, event resent with the same ID | Qualifies, count once |
| U2 | 09:00 | Opened 08:59, no open after assignment | Outside window |
| U3 | 10:00 | Clicked 10:01, page load error | Not opened |
| U4 | 23:55 | Opened 00:05 the next day | Qualifies, 10 minutes later |

The rate is 2/4 = 50%. If you split the window by calendar day, U4 may be dropped. If you switch the event to clicks, U3 may be counted wrongly. If one valid open also sends two different IDs because two code snippets run at once, deduplicating by `event_id` only removes resends that share an ID. Check the person-level rate and the action-level event firing error rate side by side.

## M10.03 · Check the numbers with cases whose results are known

Create fake test users. Click once, fail a load once, cut the connection then resend, open the same piece twice, change the date and check another device. Compare the browser signal, the ingestion log and the report table after the logging delay. Read the order with three fields where applicable: event time, received time and processed time. In some cases a log arrives late but still falls within the behaviour window. Always define the report close time so you know when the numbers may still update.

If arm B leads because of a different log delivery rate, check the [sample ratio](06-tac-dong-tang-them.md) and compare with an independent source first. The experiment denominator must keep the group of assigned people under the chosen definition. For groups that cannot be observed because of the legal basis or the measurement tool, record the scope and analyse the missing data before drawing a conclusion.

### Exercise M10-E1 · Received time versus open time

U5 is assigned at 12:00. The app opens the piece at 12:20, and the device resends at 12:45. Under the definition above, is it counted?

<details>
<summary>Solution M10-E1</summary>

If the event time is reliable and the system receives it within the set late-data limit, count it, because 12:20 is within the window. Keep 12:45 to track latency, and record the rule for correcting device clocks. If you cannot yet verify 12:20, flag the data for checking.

</details>

### Exercise M10-E2 · Same ID and different ID

A person genuinely opens a piece twice. The first event is resent with the same ID. Calculate the number of opens and the number of openers.

<details>
<summary>Solution M10-E2</summary>

There are three raw rows. After removing the resent row by ID, two opens remain. The openers metric counts one person if there is at least one open in the window. The report must name the unit correctly so that 2 is not read as two people.

</details>

### Exercise M10-E3 · Check before comparing versions

After the logger changes, arm B's opens rise 6% while successful page loads in an independent source stay flat. Write two reconciliation steps.

<details>
<summary>Solution M10-E3</summary>

Split by version, then run one action with a test account to see how many events a single display generates and whether they share an ID. Next, join a sample to the successful-load log by time, test user and article ID where sufficient, and check the gap by arm. Read the effect only after explaining the part of the gap caused by the tool change.

</details>
