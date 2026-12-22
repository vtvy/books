## The data model and the boundaries of responsibility

When you need to sync across several devices, the server keeps the primary record and each device sends update requests. Start with two questions: who owns a note, and when two devices edit at the same time, which version is saved? Below is the SQLite schema for the exercise. `owner_id` comes from the authenticated session on the server. `version` is used to detect overwrites.

~~~sql
CREATE TABLE note (
  id TEXT PRIMARY KEY NOT NULL,
  owner_id TEXT NOT NULL,
  title TEXT NOT NULL CHECK(length(trim(title)) BETWEEN 1 AND 80),
  body TEXT NOT NULL CHECK(length(body) <= 1000),
  version INTEGER NOT NULL DEFAULT 1 CHECK(version >= 1)
);
CREATE INDEX note_by_owner ON note(owner_id, id);
~~~

An edit can use the parameterised query below. Take `version` from the record version the interface read. The server checks the affected rows. For clients that use `If-Match`, return `412` when the version has changed and send instructions to reload or merge. For a record outside the account's scope, answer the same way as for a missing record.

~~~sql
UPDATE note
SET title = :title, body = :body, version = version + 1
WHERE id = :id AND owner_id = :owner_id AND version = :version;
~~~

### The minimal HTTP contract

- `GET /notes` returns the account's notes with status 200. When the list is long, add a limit and a stable cursor.
- `POST /notes` creates a note and returns 201 with the address of the new record. If the browser may resend when the network drops, keep one key per create action and a uniqueness constraint per account.
- `PATCH /notes/{id}` edits the fields sent and checks the version. Keep the data the user is typing in the interface when there is a conflict.
- `DELETE /notes/{id}` deletes or marks as deleted, according to the retention policy. State clearly what happens when the request is repeated.

### SQL exercise

Create record `n1` for person A at version 1. Simulate two devices reading version 1. The first device changes it to "Hạt giống" (Seeds) and the query changes one row. The second device uses the same version, and the query changes 0 rows. Read version 2 again and try person B's details; the query still changes 0 rows. Use bound variables in your data access library to keep the statement and the values separate.

[SQLite CREATE TABLE](https://www.sqlite.org/lang_createtable.html) · [RFC 9110 on HTTP](https://www.rfc-editor.org/rfc/rfc9110.html)

### Exercise W03-E1 · Five updates

Record `n1` belongs to person A and is at version 1. Run the chapter's `UPDATE` in turn with: (1) A, version 1; (2) A, version 1; (3) A, version 2; (4) B, version 3; (5) A, version 3, a title made only of spaces. How many rows change each time, and what is the final version?

<details>
<summary>Solution W03-E1</summary>

(1) one row, and the version becomes 2. (2) no rows: version 1 is out of date. (3) one row, version 3. (4) no rows: B does not own `n1`.

(5) is different in kind: SQLite reports a `CHECK` constraint failure, because `length(trim(title))` is 0. The final version is 3.

Changing no rows and raising an error are two different situations. The server must read both: one means a conflict or a missing record, the other means invalid data.

</details>

### Exercise W03-E2 · Dropping the version condition

Two devices read the note “Tưới cây” (Water the plants) with an empty body. Device one changes the title to “Hạt giống” (Seeds). Device two keeps the old title and writes the body “Mua đất” (Buy soil). Each save sends both fields. Without `AND version = :version`, what is the final record? And with it?

<details>
<summary>Solution W03-E2</summary>

Without the condition, device two overwrites both fields. The final record is “Tưới cây” with the body “Mua đất”. The title “Hạt giống” is lost, and both devices have reported a successful save.

With the condition, the second statement changes 0 rows. The server returns `412`; device two loads version 2 and merges. Here the two edits touch different fields, so you can keep both “Hạt giống” and “Mua đất”. If both had edited the same field, the user would have to choose.

</details>

### Exercise W03-E3 · Choosing the HTTP answer

Under the contract in this chapter, what should the server return when (a) a `PATCH` sends `If-Match` with an old version; (b) person B requests `GET /notes/n1`, which belongs to A; (c) the browser resends `POST /notes` with the same create key because it never received the first response; (d) the title has 90 characters?

<details>
<summary>Solution W03-E3</summary>

(a) `412`, with instructions to reload or merge.

(b) The same answer as for a record that does not exist, usually `404`. A `403` would tell B that `n1` is real.

(c) Create no second record. Return the result of the first creation, with the same record address.

(d) A client error such as `400` or `422`, naming the field and the limit of 80 characters. The chapter does not fix the code; what matters is that the whole API uses one consistently. Do not let the `CHECK` failure escape as a `500`.

</details>
