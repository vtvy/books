**Output.** Build a bridge table from three orders to one amount reaching the bank, identify the amount still sitting at the gateway and correct a transaction recorded twice. The illustrative figures are in million VND. The management books apply Mây Paper Store's assumption of ignoring taxes. [Bank reconciliation, English Wikipedia](https://en.wikipedia.org/wiki/Bank_reconciliation)

## K09.01 · Open three sources at once

The order ledger shows which goods were delivered and what the buyer still owes. The gateway report shows cash collected, fees, refunds, amounts withheld and the payout schedule. The bank statement shows which amounts actually reached the account. Each source answers a different question. One amount arriving at the bank may combine several orders and fall on a different date from the revenue.

| Order | Collected through the gateway | Status at the cut-off point | Classification in the exercise |
|---|---:|---|---|
| O126 | 1.8 | Delivered, meets recognition conditions | Revenue |
| O127 | 2.4 | Delivered, meets recognition conditions | Revenue |
| O128 | 1.2 | Not delivered, fully refunded | Advance receipt, then settled on refund |

Assume the collections have been confirmed at the gateway. The amount customers paid increases the payment clearing account. For an order not yet delivered, the initial offsetting entry is an advance receipt. If delivery comes first and the gateway collects later, the books may reduce receivables when the gateway confirms the collection. Keep the date layers from the source system to explain timing.

## K09.02 · From gross to net

The gateway sheet for batch P72 shows confirmed collections of 5.4, refunds made of 1.2, fees of 0.15 and a withheld amount of 0.4. The payout is 5.4 − 1.2 − 0.15 − 0.4 = 3.65. Order O128 no longer carries an advance-receipt obligation after the refund. Revenue from the two delivered orders is 4.2, and the fee of 0.15 is tracked separately under the exercise assumptions. The 0.4 withheld is still a receivable, provided the terms give it sufficient support. Check the due date, the release conditions and the collectability. The gateway notice closes on 31 October; the bank actually receives the funds on 2 November.

At 31 October, the management books may separate the 3.65 in transit from the 0.4 withheld by the gateway, if the transfer order evidence is sufficient and the policy states the classification clearly. Both sit outside the cash that has reached the bank. When the money arrives, match code P72 and record the transfer to the correct account. How this appears in the cash flow statement must follow the definition of cash and cash equivalents and the regime applicable to the entity, and it must be consistent with the statement of financial position.

## K09.03 · Use different keys for orders and payout batches

Keep the order code, the gateway transaction code, the refund event code, the payout batch code and the statement code. One order may have several collections or refunds. One payout batch contains several orders. Load events by a code that is unique within its source and channel. Then build a reconciliation table to allocate by order code. If the amounts differ, look for a refund close to the cut-off time, a fee from another period, a withheld amount or a returned transfer. Do not allocate to the first order on the list just because the amount matches.

### Exercise K09-E1 · Treating cash received as revenue

The data entry clerk uses the 3.65 of bank cash as revenue. State the correct figure in the exercise and the two parts to trace from the gateway report.

<details>
<summary>Solution K09-E1</summary>

Revenue is 4.2 from O126 and O127. The net 3.65 equals collected revenue of 4.2 minus the fee of 0.15 and the withheld amount of 0.4. In the full bridge, O128 passes through a collection of 1.2 and then a refund of 1.2, so the two ends offset. Fees and withheld amounts affect the reports differently.

</details>

### Exercise K09-E2 · A payout arriving next month

On 31 October the bank ledger does not yet show the 3.65. On 2 November the statement shows exactly that amount. Choose three pieces of evidence to close the reconciliation.

<details>
<summary>Solution K09-E2</summary>

Take the P72 sheet with codes and adjustments, the evidence that the gateway initiated the payout, then the 2 November statement with a reference or clear enough linking evidence. Keep the 0.4 on a separate line by due date. Establish the status at 31 October from the terms and the data known, then clear the cash-in-transit status on the actual receipt date.

</details>

### Exercise K09-E3 · A refund webhook sent again

The O128 refund event arrives twice with the same code, while the P72 report shows only one refund. Calculate the misstatement if both are recorded the same way.

<details>
<summary>Solution K09-E3</summary>

The payment clearing ledger is reduced by an extra 1.2, and the advance-receipt obligation is reduced by 1.2 a second time beyond the balance that needs settling. Open a reconciliation by event code, reverse the duplicate load through a linked entry and check the duplicate-prevention constraint by source. The order code is still kept, because one order can have two valid refunds with two different event codes.

</details>
