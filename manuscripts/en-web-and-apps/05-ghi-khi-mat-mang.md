After this chapter, you can follow one edit from the moment the user presses Save to the moment the server confirms it, even if the browser closes partway through. The practice file contains one note, a send queue and a state log.

## W05.01 · Separate the version being read, the version being edited and the send request

In [the single-device version](02-trang-thai.md), the notes array and `localStorage` are enough to show the data again after a page load. Once there is a server, you must also remember which work has been sent, which version the server has confirmed up to, and which edit the interface is showing. Storing only a "not synced" flag on a note easily blurs the boundary between two consecutive edits.

Sổ Tay uses three records:

- **The last known server version**, holding the ID, content and version. It is the base for a three-way comparison.
- **The edit on screen**, for instant feedback. Two presses of Save can take the version on screen further than the version the server has confirmed.
- **The durable save request**, holding the operation ID, note ID, content sent, base version and status. Keep a request in flight immutable so that a retry carries exactly the same data as before.

A simplified first implementation allows each note at most one request in flight, plus one newer edit if the user keeps typing. Different notes can be sent independently. After the response arrives, record the new server version and build the next request from the pending edit.

## W05.02 · Change state through one local transaction

IndexedDB provides transactions across several object stores in the same database. Use one `readwrite` transaction over the `notes` and `outbox` stores. Write both the edit and the request. When the transaction's complete event arrives, the interface can report "Saved on this device". A single successful write request can still belong to a transaction that is aborted later. Open a separate transaction when the network response arrives. Keep the HTTP connection outside the IndexedDB transaction. [MDN on IDBTransaction](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction)

| Event | Durable change on the device | Message |
|---|---|---|
| User saves while offline | Write the edit and the request in one transaction | Saved on this device |
| Send, and the connection drops before the response | Keep the operation ID and content unchanged | Waiting to sync |
| Receive 200 with a new version | Update the server version, confirm the matching request | Synced, if no operations are pending |
| Receive 412 | Keep the edit, store the new server version through the reload process | Conflict needs checking |
| Login session expires | Keep data scoped to the account and pause sending | Log in again to sync |

When the app opens again, load the queue before deciding on a message. The "synced" message is based on durable state. Data in the browser still depends on the device and its storage policy. For important work, offer data export and state clearly when a backup is still needed.

## W05.03 · Follow two edits to the same note

The known version is version 7, title "Hạt giống" (Seeds). Mai changes the title to "Hạt giống tháng tư" (April seeds) and creates O1 based on version 7. While O1 is in flight, Mai adds "Mua hai túi" (Buy two bags). The interface keeps the new content. The server returns success for O1 and records version 8. The device records confirmed version 8 and builds O2 from the new edit with base 8. O1 leaves the queue. O2 goes after it, so the final content and title still match the screen.

If the server returns the O1 response a second time, the app matches the O1 ID against the pending request. Update only when the response belongs to an operation that is still valid and the version received fits; handling a repeat should leave the state unchanged. To understand why the server can return an old result after a network loss, read [W06](06-thao-tac-lap.md).

### Exercise W05-E1 · Power off at exactly the wrong time

Suppose the machine turns off after a row is written to `notes` but before the `outbox` entry is created. Compare two sequential transactions with one shared transaction. When the app reopens, which outcomes are allowed?

<details>
<summary>Solution W05-E1</summary>

With two sequential transactions, there is a window in which the note is saved but the queue entry is missing. Use one shared transaction so both changes complete together or are aborted together. After reopening, check for either the old version with the old queue, or both the new version and the send request. Test this by deliberately aborting the transaction after issuing the first write, then reloading both stores.

</details>

### Exercise W05-E2 · The response arrives while an edit is pending

The server confirms O1 as version 8. The interface is showing a new edit made after O1. Describe three updates and one thing the reader must see on screen.

<details>
<summary>Solution W05-E2</summary>

Keep the screen on the new edit, record confirmed snapshot 8, then create O2 from the current version based on 8 and finish O1, all in the same local transaction. The screen keeps the pending message. A useful test case delays the O1 response, types the next change, then lets O1 return. The result must keep both changes.

</details>

### Exercise W05-E3 · Login session expires after a train ride

A edits three notes privately while offline. Then B logs in to the same browser. Design a storage key and a send policy for this situation.

<details>
<summary>Solution W05-E3</summary>

Scope local data by account ID and workspace, for example with a compound key of scope ID and note ID. The send worker checks the scope of the current session before taking an item off the queue. B gets a separate store. Only when A logs in again is A's queue restored, under the chosen policy. Test by switching accounts while the network is unstable, watch the outgoing requests, and make sure A's content is absent from B's session.

</details>
