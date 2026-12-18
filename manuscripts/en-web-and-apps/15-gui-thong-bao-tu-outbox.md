**Output.** Build the lifecycle of a booking confirmation notification from commit to provider acceptance; test two break points and distinguish an unknown state from a sent one. This lesson continues [W11](11-dat-cho-dung-cho.md) and [W12](12-truy-vet-khi-timeout.md).

## W15.01 · One transaction writes two related facts

In the same transaction, save B17 and an outbox row N17 saying a confirmation notification must be sent. If the transaction rolls back, both are absent. The external send happens after commit. The outbox row carries the event type, the booking ID, a version, a state and the minimum data needed. If several systems receive the same event, record a stable ID so each receiver has its own way to handle duplicates. [AWS, transactional outbox and the need to handle duplicate messages](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

| State in this lesson | Meaning | Transition |
|---|---|---|
| `pending` | Work recorded, no worker holds it yet | A worker picks it when its retry time arrives |
| `sending` | A worker holds the claim until a deadline | Gets a response, or the claim is reclaimed when it expires |
| `accepted` | The provider has confirmed receipt of the request | Record the response ID; track delivery separately if available |
| `needs_review` | The automatic retry policy is exhausted or manual verification is needed | Keep the evidence and assign a person to handle it |

A provider accepting the request does not prove that the recipient opened it or that the mail system delivered it. If the business needs a delivery status, design a separate update source and keep its definition clear.

## W15.02 · Do not let an old claim overwrite a new one

The worker claims the record in a short transaction, writes a claim ID `claim_token` and a claim deadline, then makes the network call outside the transaction. When recording the result, only the current claim may update the record. For example:

~~~sql
UPDATE outbox
SET state = 'accepted', provider_ref = :provider_ref
WHERE event_id = :event_id
  AND state = 'sending'
  AND claim_token = :claim_token;
~~~

If no row changes, stop the update and examine the current data. This statement protects the state ledger, but it does not prevent two network calls while the old claim is still running. If the provider supports an idempotency key, send a stable key per event, not the new claim ID. Check how long the key is retained and how inputs are compared. Without a suitable mechanism, a timeout after sending can mean "unknown whether it was received". Look up evidence or hand it to a person before retrying actions with serious consequences.

## W15.03 · Set retry rules and check latency

Simulate a temporary error, a data error that a resend cannot fix, and a late response. Choose an increasing backoff with jitter, an overall deadline and a suitable maximum number of attempts. Keep the next retry date and the sanitised error. Monitor the age of the oldest pending item, the rate of items reaching the review queue and the time from commit to acceptance. After an incident, check the order of notifications per booking if a cancellation and a confirmation arrive close together.

### Exercise W15-E1 · The system stops after commit

B17 and N17 have committed, and the application stops before calling the provider. What should you look for after recovery?

<details>
<summary>Solution W15-E1</summary>

Confirm that N17 exists and is pending. A worker can claim and send it after recovery according to policy. There is no need to create B17 again. A test case logs the commit time, the time the worker picked it up and the final state, to check that the item stayed in the queue.

</details>

### Exercise W15-E2 · An old response arrives later

Worker X holds claim C1, which then expires. Y takes C2. X's response arrives before Y's. What condition removes X from the update path?

<details>
<summary>Solution W15-E2</summary>

The record now carries C2, so the UPDATE with C1 changes 0 rows. Keep the decision based on the current state and reconcile the call if needed. When calling the provider, both claims use the same key based on N17 if the service supports idempotency. C1 and C2 still differ, to protect the internal right to update.

</details>

### Exercise W15-E3 · Retries exhausted but the reader needs to know

The user's contact details are missing, and retrying alone cannot make the send succeed. Choose the action and the information for the support team.

<details>
<summary>Solution W15-E3</summary>

Stop automatic retries and move N17 to the review state according to policy. Record the operation ID, the sanitised error type and what needs verifying. Keep booking B17 if the business policy does not depend on the notification being delivered. The support team checks the information through an authorised channel and uses a new ID if the flow needs a different notification.

</details>
