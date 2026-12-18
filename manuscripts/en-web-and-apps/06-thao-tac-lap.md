After this chapter, you can design two independent guards for editing a note: the operation ID blocks the repeated effect of a request, and the version blocks overwriting a newer edit. The example continues from [W05](05-ghi-khi-mat-mang.md).

## W06.01 · Two questions in every request

A client sends a PATCH when the version on screen was built from version 7. The server successfully writes version 8, but the network drops before the response. The client resends. If you run only the version condition, the repeated request gets 412 even though the result of the earlier request already exists. If you use only the operation key, two different clients, each with its own key, can still overwrite each other's changes. Keep both the operation ID and the version.

HTTP `If-Match` uses strong ETag comparison and applies the precondition before the corresponding action. For this app, the example uses `If-Match: "n1-v7"` on a deterministic JSON representation. An HTTP 412 response tells the device that the base version has changed. When the server has firm evidence that a repeated request is the same operation that already succeeded, the application contract can return the recorded success result. Keep this contract separate from how a new request is resent. [RFC 9110 §13.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1)

## W06.02 · Design an operation log in the same database

Create the unique key `(owner_id, operation_id)`. The log holds a summary of the input, made up of the action, the target, the base version and a hash of the normalised content, together with the result to return. The example uses a `result_version` column for a minimal read. If the API promises to return the exact response after the operation, store the response representation you need. Use a retention period long enough for the time the app allows resending, and handle the case of an expired copy explicitly.

~~~sql
CREATE TABLE note_operation (
  owner_id TEXT NOT NULL,
  operation_id TEXT NOT NULL,
  input_hash TEXT NOT NULL,
  result_version INTEGER NOT NULL CHECK(result_version >= 1),
  PRIMARY KEY (owner_id, operation_id)
);
~~~

The flow for SQLite in the example:

1. Authenticate the sender and check permission on the target against its current state.
2. Begin a write transaction. Look up an entry with the same scope and operation ID. If one exists and the hash matches, return the stored result. If the hash differs, return a contract error, for example 409.
3. If none exists, try to update the note with a condition on both the owner and the version. When freshness does not match, end the transaction through the conflict flow.
4. Write the result to the log, then commit. Respond with success after the commit.

SQLite allows one write transaction at a time. A lab can use `BEGIN IMMEDIATE` and handle busy errors with a retry limit. Make network calls or call other services after you have saved the data you need. If an effect outside the database must also run, store the work to do in the same transaction and let a background process hand it off under its own ID. The receiver needs a suitable mechanism for receiving repeats. [SQLite on transactions](https://www.sqlite.org/lang_transaction.html)

## W06.03 · Three-way merge at field level

A phone and a computer both read version 7. On the phone, the user changes the title. On the computer, the user edits the body. When the computer receives 412, compare each field across **base version 7**, **server version 8** and **the local edit**. A field changed on only one side takes that side's value. If both sides changed it to the same value, keep the shared value. If both changed it differently, open a clear choice for the reader. The merge operation sends the new base version and a new operation ID.

Deletion needs its own policy. If the server has deleted the note while the client is editing, keep enough of the draft for the user to copy it or create a new note as they wish. Detect deletions with tombstones or a sync mechanism that has a clear scope, retention period and rules.

### Exercise W06-E1 · One key, two contents

K1 has taken note n1 to version 8. The next three requests are: K1 unchanged, K1 with a changed body, and K2 based on version 7. Work out the results and the final version.

<details>
<summary>Solution W06-E1</summary>

K1 unchanged returns the recorded result for version 8, if current permissions and the retention period still allow it. K1 with changed content fails, because one operation ID corresponds to only one input. K2 is a new request; it hits the old-version precondition and gets 412. The final version is still 8. Check this by counting the log rows and counting the number of note updates.

</details>

### Exercise W06-E2 · Both sides change the body

Version 7 says "Mua giấy" (Buy paper). Server version 8 says "Mua giấy A4" (Buy A4 paper). The local edit from 7 says "Mua giấy A5" (Buy A5 paper) and has a new title. Fill in the merge result.

<details>
<summary>Solution W06-E2</summary>

The title changed only locally, so it can be kept automatically. The body has two different changes, so show both and keep the draft. After the user chooses or types a merged version, send a new ID with base version 8. If version 9 appears before sending, repeat the process with the right base.

</details>

### Exercise W06-E3 · The server stops between two statements

Suppose the note is updated to version 8 and the process dies just before writing to the operation log. Compare the target outcome when using one shared transaction and when using two independent transactions.

<details>
<summary>Solution W06-E3</summary>

If both statements belong to one uncommitted transaction, the update is rolled back and the request can run again once. If the two statements are independent, the note may already be at 8 while the log entry is missing. On resend, the mechanism no longer has firm evidence that the operation succeeded and may wrongly return a conflict. Set a test breakpoint before the commit and check both tables, then try again just after the commit and before the response.

</details>
