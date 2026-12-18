**Output.** Write two queries yourself: one opens the first page and one opens the next page. Change the data between the two requests and check whether the user reads a note twice, misses one, or sees a note outside their scope.

## W09.01 · Fix the order before splitting into pages

Open a Sổ Tay list with 50,000 notes. If you only write `LIMIT 20`, the program has not said which 20 rows come first. If you use `ORDER BY created_key DESC` and many notes share the same value, the order inside each group of equal values still has no rule. Choose a stable and unique key: `(created_key, id)`. In this lesson, `created_key` is an integer the server assigns at creation and never changes on edit. The ID is unique within one user's scope. Both columns are required.

Suppose the data is sorted descending: `(107,"d"), (107,"c"), (106,"z"), (105,"a")`. A first page of two rows ends at `(107,"c")`. The next page must select rows **smaller than the whole pair in lexicographic order**: keys smaller than 107, or key 107 with an ID lower than c. Keep the operator, the sort direction and the string comparison rule consistent. [SQLite on row values and scrolling window queries](https://www.sqlite.org/rowvalue.html)

## W09.02 · Implement a keyset cursor

In SQLite, create an index with the owner column first, then the two sort columns. The first page drops the pair condition. The next page adds it and still uses a limit of 21 to learn whether a row exists after the 20th. Return only 20 rows to the browser. Build the cursor from **the 20th row returned**; row 21 is handled on the next request.

~~~sql
CREATE INDEX note_by_owner_and_created ON note(owner_id, created_key DESC, id DESC);

SELECT id, created_key, title
FROM note
WHERE owner_id = :owner_id
  AND (created_key, id) < (:last_key, :last_id)
ORDER BY created_key DESC, id DESC
LIMIT :limit_plus_one;
~~~

If the query for 21 returns 20 rows or fewer, send an end-of-list marker. A service that filters through several layers or scans partitions may return fewer rows than requested and still have a cursor. State the contract clearly: the client continues based on the cursor. Bind the cursor to the filter and the order, give it an expiry, and either check a signature or keep state on the server, depending on the design. A signed string only prevents tampering. If the data is sensitive, use a reference ID or another suitable mechanism to keep it private. Even with a valid cursor, authenticate and authorise again against the current session on every request. [Google AIP-158, guidance on page tokens](https://google.aip.dev/158)

## W09.03 · Decide what "load more" means

If a new row is inserted above the cursor, it does not appear on the next page. For a live list, the UI can show "New notes available" and reload from the top. If an old row is deleted, the next page simply no longer has it. If you sort by a mutable attribute such as `updated_at`, a row can move across the page boundary and cause a miss or a duplicate. Decide whether the product follows creation order, allows a refresh, or needs a consistent snapshot.

Capping results at the highest creation key of the first page can exclude rows created after that key. It still does not preserve the old state of rows that were edited or deleted. For an export that needs a true snapshot, use a snapshot mechanism suited to the data store, such as reading versioned data at a consistent point. Choose the snapshot lifetime to balance user experience and storage.

### Exercise W09-E1 · An insert between two loads

At first the order is D, C, B, A. The first page takes D/C. Before page two loads, a new X appears ahead of D. Compare `OFFSET 2` with a cursor after C.

<details>
<summary>Solution W09-E1</summary>

The list becomes X/D/C/B/A. Skipping the first two rows reads C again, then B. The cursor after C returns B/A, and X only appears on refresh. This is a property of an order that keeps changing, even when the data is always sorted correctly.

</details>

### Exercise W09-E2 · Exactly equal creation values

With data `(107,"d"), (107,"c"), (107,"b"), (106,"a")`, the first page takes d/c. Show the bug if the next page only uses `created_key < 107`.

<details>
<summary>Solution W09-E2</summary>

Row b, also at 107, is skipped. The pair condition `(created_key, id) < (107,"c")` keeps b, then a. Write a test case with at least three rows sharing a key, where the tied rows cross the page boundary.

</details>

### Exercise W09-E3 · Changing the filter while loading

The first page uses the "all" filter. The user switches to "tagged work", but the UI sends the old cursor again. Settle how the browser and the server handle this.

<details>
<summary>Solution W09-E3</summary>

The browser drops the old list and cursor and loads the first page with the new filter. The server checks that the filter matches the one bound to the cursor and returns a contract error if it differs. If a response for the old filter arrives later, the UI uses a request ID or query session to discard responses that no longer apply. On every request, the server restricts results to the current account's permissions.

</details>
