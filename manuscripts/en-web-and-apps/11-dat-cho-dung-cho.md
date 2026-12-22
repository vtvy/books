**Output.** Design a booking transaction that survives two requests arriving at once, a dropped connection while returning the result, and a resend. The case file uses the [Mộc library scenario](../lo-trinh.html#tinh-huong-chung). The simulation has a slot with exactly one free place and covers only the hold transaction, before the service is delivered.

## W11.01 · Write what must be true after every commit

Remaining places are never negative. Each confirmed booking takes exactly one place. Available places plus active holds equal capacity, unless the configuration has changed or a separate adjustment was entered. One operation ID within an account maps to only one input. When a customer retries because a response was lost, they get the result tied to the operation already performed.

Two requests can both read "1 left" before either writes. Keep the check and the decrement in the same conditional statement. Use bound parameters from the application and check the number of rows updated. Once a place is confirmed, save the booking and the operation log in the same transaction. Forbid any code path that sends email before commit, because a failure midway could send a confirmation for a transaction that does not exist.

~~~sql
UPDATE slot
SET remaining = remaining - 1
WHERE slot_id = :slot_id AND remaining > 0;
~~~

Assume the slot exists and the server has authenticated the session. In this lesson, updating 0 rows means the slot was full when checked inside the transaction. At the API level, distinguish a missing slot, a forbidden slot and a full slot according to the contract. When a write cannot start immediately, coordinate a bounded retry and distinguish a busy error from a sold-out result. [SQLite, transactions and how writes begin](https://www.sqlite.org/lang_transaction.html)

## W11.02 · Run the order and work out the result

An's P1 arrives first, creates booking B17 and commits, but the response is lost. Then Bình's P2 arrives. The handler sees 0 left and returns sold out. Finally An sends P1 again. The system checks that the sender, the target and the input fingerprint are the same, and reads the B17 result from the operation log before considering current capacity. So the hold decision happens once. To store an invoice or send a confirmation asynchronously, the application can write the pending send into the same transaction and let a worker perform it. The send has its own ID so the receiver can handle duplicates by its own mechanism.

## W11.03 · Check at the data level before reading a dashboard

A checker program reads the booking records, total available places and the operation log after both connections finish. Logs need the success or rejection status together with the operation ID. Use fake IDs when testing. A marketing table may see duplicate rows caused by the transport, so do not infer the number of bookings from the number of log lines. See [M11](../en-practical-marketing/11-doc-lai-thu-nghiem-dat-cho.html) on units of measurement, [K11](../en-practical-accounting/11-dat-cho-va-nhan-truoc.html) on money, and [L11](../en-reading-vietnamese-law/11-ho-so-su-co-dat-cho.html) on limits for keeping evidence.

### Run the simulation with two connections

[Download the W11 Python lab](lab/w11-dat-cho.py) and run `python w11-dat-cho.py` or `python3 w11-dat-cho.py`. The code needs only the standard library and creates its database file in a temporary folder. Two threads reach the same barrier before they start writing. The winner can differ between runs. The file stores both confirmed and sold-out results so that a repeated ID reads back the same result. To test a new request after a place frees up, use a new ID. In a real product the account must come from an authenticated session; the simulation takes a fake name as input.

### Exercise W11-E1 · Two people arrive at once

The slot has one place left. Both requests are valid, each with its own ID, and both run to completion. After the transactions finish, which results are allowed?

<details>
<summary>Solution W11-E1</summary>

One booking is confirmed, 0 places remain, and the other person gets sold out after the committed state is rechecked. Either An or Bình may come first, depending on the real order. If an operation hits a temporary busy error, the application can retry with the same ID before reporting the final result. The number of confirmations never exceeds one.

</details>

### Exercise W11-E2 · Lost after commit

P1 has committed B17, but An's screen does not know. When P1 is resent, a staff member proposes returning sold out. Fix the flow.

<details>
<summary>Solution W11-E2</summary>

Use the account scope and check the input fingerprint to find the stored result for P1 before treating it as a new request. Return B17 for P1 unchanged. If the content has changed, return a contract error and require a new ID. A test that simulates a dropped connection after commit must find exactly one record and one decrement of capacity.

</details>

### Exercise W11-E3 · Stop between the decrement and writing the booking

Raise an exception after the UPDATE but before creating record B17. If the transaction has not committed, how many places remain after the failure?

<details>
<summary>Solution W11-E3</summary>

One. Rollback reverts the UPDATE. The post-commit send log has no task for B17. Check the state with a new connection, then resend P1 to confirm that the place can be used once.

</details>
