**Output.** Write a definition of a good booking, calculate the error budget and explain why the network status can differ from the business status. This chapter connects to [W12 on tracing timeouts](12-truy-vet-khi-timeout.md).

## W17.01 · Set the target on the experience you need to protect

The library wants users to get a correct and timely answer. In this chapter, an **eligible network request** is a valid booking sent to a still-supported endpoint. A good result is a confirmation, or a valid rejection because there are no places left, within two seconds and with correct content. A 200 response that does not carry the correct status counts as bad. A verified "no places left" counts as good because the system responded correctly. Internal test data and malformed requests are excluded by a predefined rule.

A different metric can measure the **booking operation** after all retries, instead of each network request. Both are useful. The network-based ratio reflects waiting; the business ledger tells you whether the booking was recorded and held the correct quantity. Record the unit, data source, threshold, window and how to handle requests with no final response. [Google SRE, event-based SLI and SLO definitions](https://sre.google/workbook/implementing-slos/)

## W17.02 · Read the error budget within a defined window

The target is 99.5% over 28 days, so the allowed bad ratio is 0.5% by definition. The table currently has 20,000 eligible requests and 70 bad ones. The good-event ratio is `(20,000 − 70)/20,000 = 99.65%`. At the observed count, 0.5% of 20,000 is 100 events. 70 are used, so 30 remain with this denominator. If more data arrives, the number of allowed errors changes with the new eligible total. In a rolling window, events leaving the window also change the numerator and the denominator.

In another hour within the window, there are 800 requests and 24 bad ones. The bad ratio for that hour is 3%, six times the allowed 0.5%. Read the budget burn rate over a short period alongside the long window. Do not add this hour's figures separately to the 20,000 if those rows are already in the total. [Google SRE on using burn rate for alerting](https://sre.google/workbook/alerting-on-slos/)

## W17.03 · Link the measurement to a conditional decision

Example policy: if the long window misses the target and errors are rising, prioritise fixes and limit further rollout of the deployment that is creating risk. Still keep a path open for recovery fixes and for decisions by those with authority. Review the cause with logs, customer reports and the operations ledger. A low reading caused by a tool missing data first needs a sample check, but do not exclude bad periods on your own to make the result look better. [Google SRE, example error budget policy](https://sre.google/workbook/error-budget-policy/)

### Exercise W17-E1 · Recalculate after a new batch of data

Suppose 4,000 requests with 20 bad ones are added to the same window, and no events have rolled out yet. Calculate the metric and the remaining budget with the new denominator.

<details>
<summary>Solution W17-E1</summary>

Total 24,000, bad 90, good 23,910, so the metric is 99.625%. The budget with the new denominator is 120; 30 remain. Errors rose by 20, but the maximum allowed for the new total also rose by 20. State clearly that the window has not dropped any old events in this calculation.

</details>

### Exercise W17-E2 · A correct rejection because places ran out

A batch contains an accurate "no places left" response within one second, and a 200 response saying a place was held, but the ledger has no record of it. Classify the two requests.

<details>
<summary>Solution W17-E2</summary>

A correct and timely "no places left" is a good request by definition. A 200 response that disagrees with the ledger is a bad request. Counting only technical responses can miss business errors. Use the operation ID and data you are allowed to cross-check to verify the content.

</details>

### Exercise W17-E3 · Missing data during an incident

Part of the gateway sends no logs for 15 minutes. Should you count all those minutes as good because you see no errors?

<details>
<summary>Solution W17-E3</summary>

Mark the period with missing data. Check other sources, such as active probes, ingress logs and the business ledger. Report the result with the observed scope and the unclear period; do not assign good or bad from the absence of rows. Find a way to fix monitoring before the next decision.

</details>
