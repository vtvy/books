A reader opens the list of the newest manuscripts. The first page shows IDs 54 and 53. While they read, a manuscript with ID 55 appears at the top. If the next request only says "skip two rows", page two starts with 53. The reader sees a row again, even though both queries did exactly what they were told.

## Choose a marker that both reads understand the same way

Assume each manuscript has a fixed, non-NULL publication time and a unique ID. Sort descending by both columns. When several are published in the same second, the higher ID comes first. After each page, store the full pair of values from the last row. This pair keeps its meaning when the number of rows before it changes. PostgreSQL requires a sufficiently deterministic order to get a predictable slice. [LIMIT and OFFSET documentation](https://www.postgresql.org/docs/current/queries-limit.html)

```sql
SELECT id, published_at, title
FROM manuscript
WHERE (published_at, id) < ($1, $2)
ORDER BY published_at DESC, id DESC
LIMIT 2
```

The first page drops the WHERE clause. The next page uses the time and ID at the end of the previous page as the two parameters. The row comparison takes every row with an older time, plus rows with the same time but a lower ID. For example, with 54, 53 and 52 all published at 09:00, the cursor (09:00, 53) still catches 52. Storing only 09:00 would lose that row. Keep the timestamp's precision when you pass it through the URL and read it back.

## When do you need a fixed snapshot?

Each page reads the state at query time. A record inserted late but carrying an old time can appear on a later page. To produce a record of the whole list at one point in time, you can store the list of IDs and content versions at export time. For a feed, you can accept updates, keep the reading order and let the reader reload from the top. When the filter changes, start again from the first page, because the old marker belongs to a different result set.

### Exercise W18-E1 · Deleting the top row

After the page [54, 53], row 54 is deleted. The list now has 53, 52 and 51 at the same time. What do the two reading methods return?

<details>
<summary>Solution W18-E1</summary>

Skipping two rows starts at 51 and misses 52. The cursor holding 53 returns 52 and then 51. Check by joining the two pages and looking for each ID not yet read.

</details>

### Exercise W18-E2 · Changing the time

Row 52, not yet read, is moved to one minute after the 53 marker. Does a reader who keeps scrolling see 52?

<details>
<summary>Solution W18-E2</summary>

52 now sits before the cursor, so the condition that takes older rows excludes it. Use an immutable sort key if you need to keep positions within a reading session. If you want to reflect edits, show them on the next reload.

</details>

### Exercise W18-E3 · Knowing whether there is another page

The page size is two. Is receiving exactly two rows enough to enable the Next button?

<details>
<summary>Solution W18-E3</summary>

These may be the last two rows. Query up to three rows. If there is a third row, return the first two and set the cursor at the second row. Setting it at the third row would skip that row on the next read.

</details>
