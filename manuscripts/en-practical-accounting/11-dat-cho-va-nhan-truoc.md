**Output.** From the data of [the booking round at the Mộc library](../lo-trinh.html#tinh-huong-chung), build a bridge between revenue, obligations and cash through the gateway. The unit is **thousand VND**. This is a hypothetical management-books exercise. It ignores taxes and assumes each booking has one performance obligation completed within one time slot.

## K11.01 · Booking status creates different kinds of figures

There are 20 bookings, each paid 60. In the same round, 5 bookings were cancelled and fully refunded, 12 bookings were served and 3 slots have not yet come. Total collected is 1,200. When the gateway confirms collection first, the exercise records an increase in the amount receivable from the gateway and an increase in advance receipts from customers. When the 5 refunds are complete, reduce both the receivable and the matching obligation by 300. When the 12 bookings are delivered, move 720 from advance receipts to revenue. The remaining advance receipts of 180 have not gone through a delivery event.

The recognition date follows the terms and how the service is performed. This example uses completion of the time slot as the event, for simplicity. For files applying IFRS, look at performance obligations, transfer of services and how to measure progress when recognising over time. In practice, you need the right regime and evidence for the entity. [IFRS Foundation on the timing of service revenue recognition](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/)

## K11.02 · Bridge to the bank statement

| Gateway reconciliation line | Value |
|---|---:|
| Confirmed bookings paid | 1,200 |
| Less refunded bookings | −300 |
| Less fees | −24 |
| Less withheld amount | −60 |
| Net payout | 816 |

The fee of 24 is an expense under the exercise assumptions. The 60 withheld is still a receivable if there is support for the right to collect, the due date and collectability. Move it from the payment clearing account to a withheld sub-account for tracking. The 816 arrives on day 3 under the assumptions. Before the bank credit date, reconcile the payout order status and handle the amount in transit under the policy in use. The detailed bridge template is in [K09](09-doi-soat-kenh-thanh-toan.md).

Once everything has arrived, and ignoring other transactions, the related increase in assets is 816 in the bank + 60 still receivable = 876. The increase in obligations and the result is 180 advance receipts + 720 revenue − 24 fees = 876. This is a check, because net cash flow differs from revenue. [F11](../tai-chinh-ung-dung/11-dong-tien-khi-ra-mat.html) continues from the actual bank schedule.

### Exercise K11-E1 · Lock four figures

Calculate revenue, remaining advance receipts, fees and the cash reaching the bank when the batch is received. Reconcile the total on each side.

<details>
<summary>Solution K11-E1</summary>

Revenue 720, advance receipts 180, fees 24 and bank 816. Add the 60 receivable and the related total assets are 876. The obligations and result side is also 180 + 720 − 24 = 876. Check three independent codes: booking, collection/refund transaction and payout batch.

</details>

### Exercise K11-E2 · Refund completed after the cut-off date

Suppose one of the five cancellations was approved before the cut-off but not yet refunded through the gateway. Choose the two events you must distinguish and calculate the amount the gateway holds compared with the main exercise, before payouts.

<details>
<summary>Solution K11-E2</summary>

Distinguish refund approval from the actual refund payment. The gateway has not yet transferred the 60 refund, so the pre-payout amount is 60 higher, with everything else unchanged. In the obligations ledger, this item may need to be presented as a refund payable rather than an advance receipt expected to be served, depending on the policy. Revenue for the 12 completed bookings is still 720. Do not reduce the clearing balance as if the refund were complete when there is no document.

</details>

### Exercise K11-E3 · Refunding a service not yet delivered

After the stated point, one of the three remaining bookings is refunded the full 60, paid from the bank with no extra fee. Calculate the change.

<details>
<summary>Solution K11-E3</summary>

Bank cash falls by 60 and the advance-receipt obligation falls by 60, leaving 120. Revenue does not change because this booking was not delivered. If in practice the gateway advances the cash and then offsets it in a later batch, replace the direct bank decrease with the payment clearing movement that matches the documents.

</details>
