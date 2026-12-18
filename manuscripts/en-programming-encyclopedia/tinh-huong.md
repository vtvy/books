Each case study links chapters around one simulated dataset. Record the object IDs, events, the state after each event, and the evidence used to reach a conclusion. Try to solve the case before you open the solution, and then change one fact to test your reasoning. [OMG BPMN](https://www.omg.org/spec/BPMN/) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## T01 — Orders, inventory, payments, and journal entries

- **Chapters:** [B04](b04.md), [B08](b08.md), [C01](c01.md), [D02](d02.md), [D04](d04.md), [D05](d05.md), D07.
- **Sample data:** `ORD-01` buys 3 units of `SKU-01`. Warehouse A ships 2 and warehouse B ships 0. The provider confirms capture `C9` for 100,000 VND with a 2,000 VND fee. The log receives `E1`, a redelivery of `E1`, and then `E2`. All three messages confirm `C9` on the same account.
- **Try it yourself:** Make three columns: quantity still to ship, number of distinct event IDs, and number of captures recorded. Compute the net amount. Name the identifying key for each column.
- **Try a variant:** `E3` confirms `C9` on a different account. Under the simulated contract in this exercise, a capture ID is unique only within one account of one provider. How many additional captures should the system record?

<details>
<summary>Solution</summary>

The order is still short by 1 unit. The log has two distinct event IDs, and the ledger records one capture, net 98,000 VND. Separate the event intake key `(provider, account, event ID)` from the capture recording key `(provider, account, capture ID)`. A refund branch creates its own document and links back to the original capture. In the variant, the capture key has a different account, so the system records one more capture.

</details>

[GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents)

## T02 — From shifts to payroll

- **Chapters:** [A03](a03.md), [B02](b02.md), [C05](c05.md), [D01](d01.md), [D02](d02.md), D03.
- **Sample data:** `SHIFT-01` starts at 22:00 on 30/11 and ends at 05:00 on 01/12, both in UTC+7. The shift has no break. The simulated rule `RULE-01` pays 80,000 VND per hour, with no other multiplier. After the timesheet lock, `ADJ-01` is approved to pay an extra 30 minutes in the next period.
- **Try it yourself:** Compute the amount on the locked run and the adjustment amount, and then describe the facts you must store to recheck both lines.
- **Try a variant:** The system receives `ADJ-01` again after it was already recorded successfully. Determine the amount to add on this receipt.

<details>
<summary>Solution</summary>

The shift has 7 paid hours, so the locked run records 560,000 VND. The adjustment creates a 40,000 VND line in the next period, linked to `SHIFT-01`, `RULE-01`, and the approval decision `ADJ-01`. Use the adjustment ID so that the redelivery adds 0 VND. Check that the locked run still shows 560,000 VND after the adjustment is recorded.

</details>

[Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [IANA Time Zone Database](https://www.iana.org/time-zones)

## T03 — A bank transaction with a late result

- **Chapters:** [B04](b04.md), [C01](c01.md), [C04](c04.md), [C05](c05.md), [D02](d02.md), [D07](d07.md), D08.
- **Sample data:** A disbursement request `TX-01` for 60 million VND times out after the processor has received it. The client resends it with the same idempotency key and the same content. The period-close report has one line confirming `TX-01` for the correct amount, with a processing time later than the client's send time.
- **Try it yourself:** Describe the state shown at timeout and the criteria for closing the reconciliation. Choose the ID, amount, and period scope as evidence.
- **Try a variant:** The report is closed but has no `TX-01` line. Set the case status and state the missing evidence.

<details>
<summary>Solution</summary>

At timeout, the channel shows "verifying". In this dataset, one confirmation line with the same ID and amount in the correct period is enough to close the reconciliation. The send time and processing time are recorded as two separate timestamps. If the line is missing, keep the investigation case open with the close cutoff and ask the processor to verify the result for ID `TX-01`.

</details>

[ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

## T04 — Temperature monitoring and lot traceability

- **Chapters:** [C04](c04.md), [C07](c07.md), [D05](d05.md), [D14](d14.md), [E02](e02.md), E03.
- **Sample data:** On the same day and in the same time zone, the old sensor of `LOT-01` measures at A at 09:00, and the server receives the reading at 13:00. After a replacement, the new sensor measures at B at 11:00, and the server receives the reading at 12:00.
- **Try it yourself:** Sort by measurement time and by receipt time. Compute the delay of each sample. Choose the fields used to recheck alerts when data arrives late.
- **Try a variant:** A late sample has a measurement time after the old sensor's validity end. Describe how to handle it before using the sample to compute alerts.

<details>
<summary>Solution</summary>

By measurement time, the route is A then B. By receipt time, it is B then A. Sample A is 4 hours late; sample B is 1 hour late. Keep both timestamps, the sensor ID, and the validity interval. If the measurement time falls outside the validity interval of the sending device, keep the sample with a reason so that the source and measurement time can be verified before it is used for alerts.

</details>

[GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [OGC SensorThings](https://www.ogc.org/standards/sensorthings/)

## T05 — Support knowledge search with citations

- **Chapters:** [B05](b05.md), [B09](b09.md), [C05](c05.md), [C08](c08.md), [C09](c09.md), D17.
- **Sample data:** Customers often ask, “How many days do I have to return an item?” The public guide `v1` has expired and states 14 days. The public guide `v2` is in effect and states 30 days for standard items and 7 days for custom orders. An admin document states 90 days and is available only to administrators. The customer has not said which item type it is.
- **Try it yourself:** Choose the documents eligible for retrieval, and then write a sourced answer or a clarifying question. Grade the document selection and the answer against two separate criteria.
- **Try a variant:** The customer replies that it is a custom order. Determine the answer and the source to cite.

<details>
<summary>Solution</summary>

Only `v2` passes both the validity and the access conditions. Ask for the item type, because the two limits differ. Once the customer confirms a custom order, answer 7 days and cite the relevant section of `v2`. Even when retrieval finds the right source, you still need to check that the answer uses the right clause.

</details>

[RAG paper](https://arxiv.org/abs/2005.11401) · [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
