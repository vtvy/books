**Output.** From the Mộc library's month-end close, prepare two adjustment documents, reconcile the before and after figures, then hand over a file that can be traced back. The unit is thousand VND. The exercise continues from [K11](11-dat-cho-va-nhan-truoc.md) and ignores taxes and out-of-scope lines.

## K12.01 · Start from the documents and the period status

The internally locked draft shows bank 816, gateway receivable 84, advance receipts 120, revenue 780 and fees 0. Two errors are found: one booking of 60 not yet served was recorded as revenue, and the gateway sheet shows a fee of 24 that the books do not reflect. Total assets in the draft are 900, equal to 120 + 780. The table still balances even though individual account balances are wrong. To find the errors, open the booking trail, the delivery status over time, the gateway batch, the locked version and who is allowed to prepare or approve adjustments.

Article 27 of the Accounting Law (Luật Kế toán) requires a trail to be kept when books are corrected. For electronic books, the regulation sets the method of recording adjustments through adjustment documents. It also distinguishes whether the discovery comes before or after the annual financial statements have been filed with the competent authority. This exercise assumes only the monthly management report has been locked, with no annual report involved. In practice, look up the regulation, the regime and the period status for the specific entity. [Official Gazette, Accounting Law, Article 27](https://congbaocdn.chinhphu.vn/180507251028987904/2026/3/31/469126-1774925150_v1_1774926294_signed.pdf#page=15)

## K12.02 · Adjust with the correct offsetting account

| Code | Basis | Debit | Credit |
|---|---|---|---|
| DC-01 | Booking not completed but revenue recorded in the earlier version | Revenue 60 | Advance receipts 60 |
| DC-02 | Gateway report shows a fee of 24 | Payment expense 24 | Gateway receivable 24 |

In the exercise, DC-01 lowers revenue from 780 to 720 and raises advance receipts from 120 to 180. DC-02 lowers the receivable to 60 and raises expense to 24. The bank stays at 816. Total assets are 876; the obligations and result side is 180 + 720 − 24 = 876. Both figures match the bridge in K11.

Record the discovery date, the economic period, the adjustment entry date, the accounts, the reason, the source ID and the approver. An adjustment voucher is only right when the subsidiary ledger detail is also right. The increase in advance receipts must be linked to the correct booking. The fee that reduces the receivable must be linked to the correct batch so it can be reconciled later. If the management report needs to be reissued, record the version, who received the old version and what changed. Keep suitable access rights to the documents, especially files containing customer information.

## K12.03 · A late document is not enough to call something an error

Ask what happened at the cut-off date and what support existed at that time. A record arriving the next day may prove the service was completed before the cut-off. A service actually completed after the cut-off belongs to the next period under the exercise assumptions. An estimate based on reasonable data may change when new information appears. The last case calls for looking up how estimates are treated under the applicable regime instead of automatically reversing the entry of a period already prepared.

### Exercise K12-E1 · Reconcile the draft before correcting

Calculate total assets and total obligations plus result in the draft. Why is balancing not enough?

<details>
<summary>Solution K12-E1</summary>

Bank 816 plus receivable 84 equals 900. Advance receipts 120 plus revenue 780, with no fee yet, also equal 900. Recognising revenue early moves an amount between obligations and the result, while the missing fee makes both assets and the result 24 too high. Check independent documents and the delivery status to spot the two errors.

</details>

### Exercise K12-E2 · Telling a wrong-period reversal from a cash receipt

Suppose DC-01 has been recorded. By how much must the bank change, and which subsidiary ledger must change?

<details>
<summary>Solution K12-E2</summary>

The bank stays at 816. The 60 only moves from revenue back to advance receipts because the service has not been delivered. The per-booking ledger must reflect the obligation to the right customer and the expected delivery date. Only when the conditions are met do you consider recognising the revenue again, or handle a refund if there is one.

</details>

### Exercise K12-E3 · Discovered after the annual filing

A similar error is found after the deadline for filing the annual financial statements. The preparer proposes reusing the monthly report correction process as it is. Write three points that need clarifying.

<details>
<summary>Solution K12-E3</summary>

Identify exactly which period is wrong and the filing date. Look up the relevant clause of Article 27 and the applicable regime to determine the period in which to record the adjustment, the disclosures and any related obligations. Quantify the effect, submit it to the person with authority, and keep the adjustment documents and the issued documents. The monthly exercise only illustrates the internal reconciliation path.

</details>
