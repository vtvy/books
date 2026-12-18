**Output.** From one booking request, separate the time the user sees from the instant the server compares, then test cases near midnight and on clock-change days. This lesson connects to [W11 on booking invariants](11-dat-cho-dung-cho.md) and [W12 on timestamps in logs](12-truy-vet-khi-timeout.md).

## W13.01 · Store instants, keep local rules

An instant is a point on the UTC timeline. Local time is how that point appears on a calendar. The offset `+07:00` states the difference from UTC at one instant. The zone name `Asia/Ho_Chi_Minh` supplies the set of rules for interpreting many different days, including calendar boundaries. For a booked slot, store both ends as UTC instants and keep the zone name of the location. For a recurring schedule such as "every Thursday at 9" or an intent to book directly in local time, keep the rule, the date/time and the zone to interpret it in. These two meanings need different data fields and different handling when the rules change. [RFC 9557 on instants, offsets and zones](https://www.rfc-editor.org/rfc/rfc9557.html)

Example: a slot opens on Thursday, 3 December 2026, from 01:30 to 02:30 in Vietnam. With offset +07:00, the two UTC instants are 18:30 and 19:30 on 2 December. A library report of "bookings for 3 December" must use the date in the location's zone. Separate "date the request was created" from "date the slot takes place". Use the range from the start of the local day to the start of the next day, then convert both ends to instants for the query. This works even for days longer or shorter than 24 hours.

## W13.02 · Set rules for repeated and missing times

In a zone with daylight saving time, a local time can fall into a gap or occur twice. For example, in Berlin on 29 March 2026, 02:30 local time does not exist under the rules used in this lesson. On 25 October 2026, 02:30 maps to two instants: 00:30 UTC with offset +02:00, or 01:30 UTC with +01:00. When accepting a slot outside library hours, the rule can reject a missing time or ask the user to choose the earlier or later instance of a repeated time. When a schedule must move automatically, notify the change according to the product contract. Do not silently force a missing time to another time and then show the old confirmation.

In the API, send and receive formats with an explicit offset. If you receive both a zone name and an offset, check that they agree at that instant under the rules in use. Store the time zone database version when you need to reproduce long-term scheduling decisions. In the UI, show library time as the primary time and label the zone or offset if the customer is viewing from another zone. [RFC 3339 on date and time on the internet](https://www.rfc-editor.org/info/rfc3339/)

## W13.03 · Choose half-open intervals

Use the interval `[start, end)`: it includes the start and excludes the end. Two bookings overlap only when `A.start < B.end` and `B.start < A.end`. So a 09:00–10:00 slot and a 10:00–11:00 slot can sit back to back. If the room needs 15 minutes of cleaning, model the buffer explicitly and compare the intervals the room is actually occupied. Use a separate constraint to reject an end time that is not after the start. Keeping two instants also lets you test slots that cross midnight.

### Exercise W13-E1 · Which day for the library?

A request has a slot starting at `2026-12-02T18:30:00Z` at a library in Vietnam. Settle the local date and the query range for that date.

<details>
<summary>Solution W13-E1</summary>

It shows as 01:30 on 3 December with offset +07:00. The local date 3 December covers `2026-12-02T17:00:00Z` up to but not including `2026-12-03T17:00:00Z`. If the report counts every slot touching the day, including ones that start the day before, use an overlap condition instead of only taking start times within the range.

</details>

### Exercise W13-E2 · The same time printed on a ticket

Two Berlin tickets show 02:30 on 25 October 2026; the first has +02:00, the second +01:00. Are the instants the same?

<details>
<summary>Solution W13-E2</summary>

The first is 00:30 UTC, the second 01:30 UTC, one hour apart. Test confirming both on screen, in the outgoing calendar and in the log. Compare by instant; keep the zone name or offset in notifications so the two tickets can be told apart.

</details>

### Exercise W13-E3 · Is there time to clean between adjacent slots?

Slot A is 09:00–10:00, B is 10:00–11:00. The room needs 15 minutes of cleaning after A. Work out the earliest start for B.

<details>
<summary>Solution W13-E3</summary>

If you only consider the customer's usage time, the two half-open intervals do not overlap. If A occupies the room 15 more minutes for cleaning, occupancy runs until 10:15. B can start at 10:15 at the earliest if there are no other conditions. Keep the customer's booked time, the room's busy time and the cleaning in appropriate fields.

</details>
