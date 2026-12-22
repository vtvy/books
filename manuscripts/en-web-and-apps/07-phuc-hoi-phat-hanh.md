After this chapter, you can split a data change into compatible steps and write a recovery drill with stop conditions. The example is Sổ Tay moving a `title` field to `display_title`. [Martin Fowler, Parallel Change](https://martinfowler.com/bliki/ParallelChange.html)

## W07.01 · Identify the versions that coexist

A tab may still have yesterday's code open. A request from the queue may carry the old format. A new server version may run alongside the old one during a deploy. Draw a matrix of old and new code, old and new data, old and new browsers. After each step, ask which read and write tasks must keep working.

The example uses a database where the new field can be added as nullable in the first stage. While both fields exist, fix one source of truth at each stage. When copying in parallel, put both updates in the same transaction and measure rows whose two values differ.

| Stage | Read | Write | Condition to move on |
|---|---|---|---|
| Expand the schema | `title` | Old code writes `title` | Every old code version can still read and write |
| Ship compatible code | `title` | The new version writes both columns | Every old writing process has gone |
| Backfill data | `title` | Dual write | No empty values left, both fields reconciled |
| Switch the read source | `display_title` | Dual write | The new version reads correctly and a way back still exists |
| Contract | `display_title` | New column | Old code and the old API contract are out of support under the policy |

Do not conclude that the number of old processes is 0 from a single signal. Check request versions, background processes, queued operations and the support period. Keep a compatible API path when you rename things internally, so old devices keep sending correct data. Rolling back to a version that writes the old column during the dual-write stage can make the new column drift again; recheck before switching reads.

## W07.02 · Split the recovery budget

A recovery target has two axes. **RPO** expresses how much data loss, measured in time, the plan accepts. **RTO** is the target time to restore usability. For example, in the drill, the team sets an RPO of 15 minutes and an RTO of 45 minutes. A backup is taken at 10:00, the fault is detected at 10:12, and restore into an isolated environment finishes at 10:38. If the last good data in the backup really is at 10:00, the potential loss window is 12 minutes. The span to 10:38 is 26 minutes counted from 10:12. Add the time for checks and for switching traffic back before you conclude the RTO was met.

Having a backup does not prove you can restore it. Check row counts and sample IDs, reconcile owners, try opening a note with Vietnamese diacritics, try an update after the restore, and compare the state of the operation log. Isolate notification sending and other external effects in the test environment. Record the app version, schema version and backup time in the log so the drill can be repeated next time.

## W07.03 · Read the evidence after a deploy

Track the save error rate, the number of resent requests, sync time, the 412 rate by client version, and the number of rows that differ between the two columns. Each metric has a source, a window and a trial threshold. Do not write private note content to the log. Use the operation ID, version, status and time span to trace a request.

During the trial stage, set example thresholds on simulated data: pause the rollout if more than 5 out of 500 save requests fail outside the expected conflict group, or if any mismatched row appears in the reconciliation sample after switching reads. Record who decides, when they decide, and which actions can be reversed. Keep fixing the application separate from fixing the data, so nobody assumes a redeploy automatically returns the data to its old state.

### Exercise W07-E1 · An old tab still sends data

After the new column has data, an old worker still writes `title` every night. Choose the stage to hold at and the signal to watch.

<details>
<summary>Solution W07-E1</summary>

Keep reading from the old column. Upgrade the worker to the dual-write contract or replace it with a compatible process, and check the version log and scheduled jobs. Then rerun the backfill from the source of truth and reconcile the number of mismatched rows. When no single-column writers remain, you can try switching the read source for a small group.

</details>

### Exercise W07-E2 · Two recovery targets

The fault starts at 09:58. The latest clean backup is up to 09:45. From detection to restoring notes takes 30 minutes, checking data takes 12 minutes, and bringing the service back takes 7 minutes. Assess against an RPO of 15 minutes and an RTO of 45 minutes.

<details>
<summary>Solution W07-E2</summary>

The RPO is met, assuming the clean data ends at 09:45, because the gap to the fault is 13 minutes. The full RTO is 30 + 12 + 7 = 49 minutes, so it exceeds the target by 4 minutes from the stated measurement start. The next step is to time each check and identify what can be automated while still covering checks of permissions, data and the ability to save.

</details>

### Exercise W07-E3 · Pause or go on?

Use the two thresholds from W07.03. Batch one: 500 save requests, 14 failures, of which 8 are `412` responses from expected conflicts. Batch two, after switching reads: 1,200 requests, 11 failures outside the conflict group, and one mismatched row in the reconciliation sample. What should you do after each batch?

<details>
<summary>Solution W07-E3</summary>

Batch one: 14 − 8 = 6 unexpected failures, more than 5 in 500. Pause.

Batch two: 5 in 500 is 1%, which corresponds to 12 failures in 1,200. There are 11, about 0.92%, so the failure threshold has not been passed. But the second threshold allows 0 mismatched rows, so pause anyway.

Before going on, find which version wrote the mismatched row. Redeploying the code does not repair data that have already drifted. It also helps to state from the start that the threshold is a rate, so that nobody reads it as “more than 5 failures” for a batch of any size.

</details>
