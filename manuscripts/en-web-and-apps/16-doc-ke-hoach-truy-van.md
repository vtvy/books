**Output.** Run a query on simulated data, compare results before and after adding an index, then explain which cost changed. This lesson uses SQLite and the list screen from [W09](09-phan-trang-va-con-tro.md).

## W16.01 · State the read path clearly

Branch A's list needs slots in a time range, sorted by start time and slot ID. The start bound is included and the end bound is excluded, as in [W13](13-mui-gio-va-ranh-gioi.md). Times in the database are instants normalised to integers. The branch ID in the query comes from the server's verified scope.

~~~sql
CREATE TABLE slot (
    slot_id TEXT PRIMARY KEY NOT NULL,
    branch_id TEXT NOT NULL,
    starts_at INTEGER NOT NULL,
    capacity INTEGER NOT NULL
);

SELECT slot_id, starts_at
FROM slot
WHERE branch_id = :branch
  AND starts_at >= :start
  AND starts_at < :end
ORDER BY starts_at, slot_id
LIMIT :page_size;
~~~

With larger data, project only the fields the list needs. If the page must open details, keep the permission decision and the returned content of the detail flow separate. Fewer columns let an index cover the read path, but you must measure both the real query and the writes.

## W16.02 · Compare plans against a sample with the same result

Put `EXPLAIN QUERY PLAN` before the SELECT. At first, with the simulated table lacking a suitable index, SQLite may report `SCAN slot` and a sort step using a temporary B-tree for ORDER BY. Then create an index:

~~~sql
CREATE INDEX slot_branch_start_id
    ON slot (branch_id, starts_at, slot_id);
~~~

The first column matches the equality condition on branch. Within a branch, the order of the next two columns matches the time range and the query's sort order. With the two columns returned in this lesson, the plan can use a covering index and does not need to open table rows. How plans are described and chosen can change with version, statistics and data. Read the meaning; do not write an application that depends on a fixed description string. [SQLite on EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) · [SQLite on multi-column indexes](https://www.sqlite.org/queryplanner.html)

## W16.03 · Measure instead of just seeing the word SEARCH

Keep the same dataset and the inputs for the first page, the end of the range, and branches with few and many slots. Compare the ID lists, the timings and the write load. Run several times, because the first run may read from disk and later runs use the cache. Also check index size and data load time. A small table may in practice be faster to scan. Keep an index only if it helps a necessary read path at an acceptable operating cost.

### Exercise W16-E1 · Omitting the secondary column

Within one branch, two slots are both at instant 150. The screen sorts only by instant. What must you fix so the result has a stable order?

<details>
<summary>Solution W16-E1</summary>

Add the tie-breaker key `slot_id` to ORDER BY. When using a cursor, carry the pair `(starts_at, slot_id)` to continue. Test that two slots with the same time crossing the page boundary are neither skipped nor repeated.

</details>

### Exercise W16-E2 · Adding a column to display

The page now also needs `capacity`, which is not in the index. Should you drop the index because it is no longer covering?

<details>
<summary>Solution W16-E2</summary>

SQLite can still use the index to find and sort, then open the table to fetch `capacity`. Look at the plan and measure. You can try adding the column to the end of the index if the read path is heavy and the benefit significant; an extra column costs space and write work. Keep the permission constraints and the results identical in both versions.

</details>

### Exercise W16-E3 · Check the end bound and the scope

Branch A has slots at 100, 150 and 200; branch B has one slot at 150. Read A in `[100, 200)`. How many rows does the result have?

<details>
<summary>Solution W16-E3</summary>

Two A rows, at 100 and 150. The A slot at 200 is excluded by the end bound, and B is excluded because it is out of scope. Run the same test set before and after the index. A faster query that adds the B row or takes 200 is still wrong for the business.

</details>
