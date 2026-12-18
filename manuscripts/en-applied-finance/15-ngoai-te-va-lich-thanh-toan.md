**Output.** Build a schedule by currency, calculate three conversion scenarios and show the remaining risk when the exchange rate is partly fixed. All exchange rates, fees and schedules below are assumed for the exercise. The exercise compares cash flows, separate from the accounting treatment of exchange rates and real transaction terms.

## F15.01 · Offsetting foreign currency flows when both the currency and the timing match

The workshop must pay 4,000 USD; on the same day it expects to receive a certain 1,500 USD before the payment time and may use this amount. The amount still to buy is 2,500 USD. The schedule must keep both gross amounts and the net amount, to show what happens if the receipt is late, restricted or arrives after the cut-off time. A receipt can offset price risk in many cases, but it does not by itself cover the liquidity need on the day. See [F05 on the working capital schedule](05-von-luu-dong.md).

## F15.02 · Running three scenarios with the same assumptions

Compare buying the full 2,500 USD at the rate on the payment date with an assumed option that has locked in 1,000 USD forward at 25,300 VND/USD, with the remaining 1,500 bought at the rate on the payment date. A fixed fee of 0.15 million applies on the settlement date. Ignore other spreads and assume the contract is delivered in full and on time. A forward contract is a commitment under its terms, so check delivery obligations, fees, collateral, and the ability to cancel or change the date before putting it in a real model. [BIS, definition of an outright forward foreign exchange contract](https://data.bis.org/help/glossary?item=Outright+forwards)

| Assumed rate on payment date, VND/USD | Buy all on payment date, million VND | Partly fixed plus fee, million VND |
|---|---:|---:|
| 24,500 | 61.25 | 62.20 |
| 25,000 | 62.50 | 62.95 |
| 26,500 | 66.25 | 65.20 |

The partly fixed option narrows the gap between the two ends of the scenarios from 5.00 to 3.00 million. In the low-rate scenario it costs more. The two options are equal when the spot rate is 25,450 VND/USD under this assumption. Compare risk tolerance and daily cash flows; the break-even rate is only a threshold calculated from the two cost structures.

## F15.03 · When the receipt is late or the invoice changes

If the 1,500 USD arrives the next day, the payment date still needs the full 4,000 USD. Even with 1,000 fixed, the amount not yet available that day is 3,000, instead of 1,500 in the base schedule. Plan a cash reserve and the date you can buy. If the invoice is cancelled, check whether the locked commitment must still be performed and how to handle the resulting foreign currency. Put the milestones in one table by currency, timing and certainty, then test scenarios as in [F10](10-gia-tri-ky-vong-va-rui-ro.md).

### Exercise F15-E1 · Finding the break-even exchange rate

Let the rate on the payment date be `s`. Write the break-even equation between the two options, including exactly the assumed fee.

<details>
<summary>Solution F15-E1</summary>

In Vietnamese dong, `2,500s = 1,000×25,300 + 1,500s + 150,000`. So `1,000s = 25,450,000`, which is 25,450 VND/USD. If the fee falls on a different date, you must also consider timing or present value, depending on the question.

</details>

### Exercise F15-E2 · Receiving one day late

The rate on the payment date is 26,500. 1,000 is fixed and the 1,500 receipt has not arrived. Calculate the cash to arrange on the payment date under the fee assumption in the exercise.

<details>
<summary>Solution F15-E2</summary>

You must buy 3,000 at the payment-date rate: 79.50 million. Add 25.30 for the fixed portion and 0.15 for the fee, a total of 104.95 million on the day. The 1,500 USD arriving the next day is a separate flow. If you will sell that currency back, record a transaction at the rate on the receipt date; do not subtract it at the previous day's rate.

</details>

### Exercise F15-E3 · A higher fee

If the fee changes to 0.30 million and the 25,300 rate for 1,000 USD stays, what is the new break-even rate?

<details>
<summary>Solution F15-E3</summary>

Add 300,000 to 25,300,000 and divide by 1,000 to get 25,600 VND/USD. The high-rate scenario still reduces sensitivity on the fixed portion, but you must remove the old fee when updating the model and record the fee payment date exactly as in the contract.

</details>
