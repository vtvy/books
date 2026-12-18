**Output.** Build a timeline from the gateway, the service and the worker. From it, determine which request timed out, which booking was written and which evidence is still missing. This lesson continues [W11](11-dat-cho-dung-cho.md).

## W12.01 · Use the right ID to ask the right question

The HTTP attempt ID answers "which network request?". The business operation ID answers "what is the customer asking to write?". The booking ID answers "which record was created?". One operation (P1) can pass through two attempts with different traces and still create exactly one B17. A trace consists of spans describing each part of the processing. Trace and span IDs help join the relevant logs along the same path. If a worker processes later through a queue, carry the job ID and a suitable causal link. For two independent traces, join them with a designed ID or span links instead of forcing a shared ID. [OpenTelemetry, trace data model](https://opentelemetry.io/docs/specs/otel/trace/data-model/) · [OpenTelemetry, log data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/)

Keep event time separate from the time the system recorded it. In this lesson, all timestamps have been aligned to the same clock. In a distributed system, compare clock skew and use durations measured in the same process or a parent–child relationship before placing timestamps next to each other. Use fake IDs in this lesson. In production, choose the level of detail and retention period, and do not put request bodies, tokens or user data into logs unless diagnosis needs them.

## W12.02 · Follow the commit path and the response path

| Offset from 10:00:00 | Source | Trace / operation | Observation |
|---|---|---|---|
| 0 ms | Gateway | T1 / P1 | Receives request, response deadline 300 ms |
| 20 ms | Service | T1 / P1 | Starts transaction |
| 140 ms | Database | T1 / P1 | Commits B17 and the confirmation send |
| 300 ms | Gateway | T1 / P1 | Times out waiting for the result, returns 504 |
| 500 ms | Gateway | T2 / P1 | User retries with the same ID |
| 550 ms | Service | T2 / P1 | Reads B17 from the stored result, returns 200 |
| 900 ms | Worker | Job J17 for B17 | Confirms first email send |

The 504 says the gateway did not receive a response in time in the simulated system; the commit line says the effect was written. The 900 ms mark belongs to a background job and does not directly explain why the T1 response did not arrive after commit. Check the window from 140 to 300; sources may include response-send logs, further processing time or transport errors. Then review the conditions for [retrying with the same ID](06-thao-tac-lap.md).

## W12.03 · Separate network metrics from business metrics

The network table counts two requests, one 504 and one 200. The per-operation booking table counts one successful booking. Use the per-request timeout rate to detect poor experience; use the per-operation final-status rate to assess the business. State clearly when the final status is unknown because logs or the business ledger are missing. Keep a timing matrix: before commit, after commit but before the response, resend, background processing. For each case, define the outcome as seen from three sides: the customer, the business ledger and the jobs emitted.

### Exercise W12-E1 · A time window with no evidence

Which window must you check to diagnose T1? Can you conclude from the table that a slow worker caused the 504?

<details>
<summary>Solution W12-E1</summary>

Check the post-commit path around 140–300 ms, and look at the response-write timestamp, processing time in the application, the connection or the gateway configuration. The worker sends email at 900 ms on the background path. There is no evidence that it sits on the T1 response path, so keep that claim as a hypothesis in case the configuration later shows a dependency.

</details>

### Exercise W12-E2 · A missing line

Suppose the commit line is lost and T2 also returns 504. Can you conclude that no booking was made?

<details>
<summary>Solution W12-E2</summary>

Not enough. Two timeouts are network observations. Check the booking ledger and the operation log with suitable permissions, and find P1 and its recorded status. If the system cannot confirm yet, report that it is being checked instead of creating a new request with a different ID. The check also needs to establish why the log is missing and which source is reliable enough for a conclusion.

</details>

### Exercise W12-E3 · Rates at two layers

Out of 500 operations, there are 540 network requests and 45 timeouts. After reconciliation, 475 operations have a success record, 20 failed and 5 are unknown. Compute the two metrics and explain the 5 unknown ones.

<details>
<summary>Solution W12-E3</summary>

The network timeout rate is 45/540 ≈ 8.33%. The confirmed success rate across all operations is 475/500 = 95%. Also report 1% unknown. Among known operations, 475/495 ≈ 95.96%, which answers a different question. Keep the 5 unknown ones in the report, open a reconciliation ticket and update when evidence arrives.

</details>
