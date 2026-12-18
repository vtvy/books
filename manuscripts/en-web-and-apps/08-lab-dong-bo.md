**Output.** Write a trace table complete enough for someone else to reproduce the bug. Start from the design in [W05](05-ghi-khi-mat-mang.md), [W06](06-thao-tac-lap.md) and [W07](07-phuc-hoi-phat-hanh.md). [MDN, IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)

## W08.01 · Initial data and the contract

A's note n1 is at version 4, title "Giấy" (Paper), body "Mua 1 ram" (Buy 1 ream). Two devices, X and Y, have read version 4. X sends X1 changing the title to "Vật tư" (Supplies); the server commits, then the response is lost. Y sends Y1 changing the body to "Mua 2 ram" (Buy 2 reams) from version 4. X resends X1. After that, both devices work normally. Assume the operation log stores only committed operations, the key is the owner plus the ID, and the result keeps the version at commit time. The table needs these columns, in order: request, prior version, committed or not, returned version or status, current version, pending requests.

### Run the simulated case

[Download the Python lab code](lab/w08-dong-bo.py). From the folder containing the file, run `python w08-dong-bo.py` or `python3 w08-dong-bo.py`, depending on your environment. The code uses in-memory SQLite and needs only the standard library. The lab data uses equivalent English phrases so the output reads the same on Windows and macOS.

Read the code and predict the sequence of results before running it. Then find the line `raise SimulatedDisconnect`, move the break point inside the transaction just before the log write, and predict the state of both tables after the exception rolls back the transaction. The lab file focuses on server-side transaction logic. The owner ID is simulated data that has passed authentication. In a real app it comes from a session the server checks.

### Exercise W08-E1 · Build the table for each step

Work out the results of X1, Y1 and the resent X1. Then let Y do a three-way comparison and send Y2. State the final state and the number of log rows.

<details>
<summary>Solution W08-E1</summary>

X1 commits version 5, the log has X1, and the device still has a pending request because the response was lost. Y1 hits the stale base version 4 and gets 412; the server is at 5. X resends X1 unchanged and gets the stored version 5 result; the note does not change. Y loads version 5, keeps the new title and replaces the body with the local version. Y2, based on version 5, commits version 6 with title "Vật tư" (Supplies) and body "Mua 2 ram" (Buy 2 reams). The log has two rows, X1 and Y2; Y1 creates no success row. If X read version 5 while Y2 had already committed, it can still report X1 as synced and needs to load the new version to show the shared state.

</details>

## W08.02 · Drill faults at the boundaries

Create three break points: before commit, after commit but before the response, and when the interface has received the response but not yet updated the queue. Run each point with exactly the same input and operation ID on the resend. Capture the version counter, the number of log rows and the device snapshot. For deterministic tests, control the break points in the simulated environment instead of trying to click fast.

### Exercise W08-E2 · Return an old result when the server has moved on

X resends X1 after Y2 has taken the server to version 6. Suppose X has seen snapshot 6 from another read before the X1 response arrives. Which state must X keep?

<details>
<summary>Solution W08-E2</summary>

X marks X1 as complete but keeps snapshot 6. The operation response refers to version 5 at the time X1 committed, while the version 6 read shows a newer snapshot. The check must make sure the known version number never goes backwards and that the version 6 content still shows after a reload.

</details>

### Exercise W08-E3 · Check the recovery path for the old API

Suppose Y is on an old app version that sends only the `title` field, and it queued requests before the migration to `display_title`. Write one read case and one write case for the stage where the read source switches.

<details>
<summary>Solution W08-E3</summary>

Read case: load with the old app against the version that has the new column, and confirm the API response still has the correct `title` under the old contract. Write case: use a request stored earlier, confirm the server understands the old field, writes both columns consistently and keeps the operation ID across retries. Check reads with both app versions. Stop the switch if the queue of a still-supported version cannot be resent yet.

</details>
