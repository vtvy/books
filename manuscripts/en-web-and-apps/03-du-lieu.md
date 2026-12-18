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
