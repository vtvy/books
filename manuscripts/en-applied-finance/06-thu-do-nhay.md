After this chapter, you can go from operating assumptions to incremental cash flows and show the level at which the decision changes. The exercise uses the binding machine from chapter 4, with year-end cash flows and an assumed annual rate of 10%.

## F06.01 · Choosing what is incremental against the baseline

An amount already paid that cannot be recovered, such as 1 million for a survey last year, belongs to a past decision. A room that could be rented out but is assigned to the project creates an opportunity cost equal to the net rent given up. Reusing staff may not raise wages immediately, but if it forces them to drop valuable work elsewhere, reflect the opportunity cost. State clearly the option you continue with if you do not take the project.

To build the cash flow, start each year from volume × net price. Subtract incremental operating costs and tax as assumed, then subtract investment and the increase in working capital. Add the recovery value if there is a basis for it. If you start from profit that already includes depreciation, add the non-cash item back and keep the tax treatment consistent. When you use the whole project's cash flows, reflect financing through an appropriate rate in the model, then analyse debt service capacity separately. [OpenStax, the NPV method](https://openstax.org/books/principles-finance-2e/pages/16-2-net-present-value-npv-method)

## F06.02 · Building a bridge from the base model

The base model pays −30 at time 0 and receives net 12, 13, 14 at the end of years 1–3. NPV is 2.17. Assume you must put in an extra 2 of working capital at the start, add 0.5 more at the end of year 1, and recover the full 2.5 at the end of year 3. The new cash flows are −32, 11.5, 13 and 16.5. NPV is about 1.60 million. Full recovery at the end still comes with a lower present value, because cash is tied up in between.

Record each assumption separately. If volume falls 10% and costs rise 10% at the same time, run both in one named scenario. If you need to know which variable changes the conclusion, change only that variable and hold the other lines. The two runs answer two different questions. [OpenStax, forecasting and scenario analysis](https://openstax.org/books/principles-finance-2e/pages/18-5-forecasting-cash-flow-and-assessing-the-value-of-growth)

## F06.03 · Finding the point where the sign flips

Assume NPV is based on 12, 13, 14 and an investment of 30. The present value of the three amounts is about 32.1713. If all net cash varies by a common factor, NPV equals 0 at 30/32.1713 ≈ 0.9325. This is a model test, because in practice price, volume and cost rarely change by the same factor.

Keep fields that check inputs: timing of the investment, period of the rate, capacity, the sign of payments and the condition for a salvage receipt. In a spreadsheet tool that uses an NPV function with even periods, check whether the tool treats the first flow as the end of period 1 or as time 0. If the initial flow occurs at time 0, add it outside the discounted part, by definition. Test the model at a rate of zero: NPV must equal the signed sum of the flows.

### Exercise F06-E1 · Choosing the opportunity cost

The room used could be rented out for a net 0.8 at the end of each year for three years. A survey cost of 1 from last year has been paid and cannot be recovered. Calculate the adjusted NPV from the base model.

<details>
<summary>Solution F06-E1</summary>

Treat 0.8 per year as cash forgone. The present value of this part is about 1.99. NPV falls to about 0.18 million. The past survey cost stays in the historical record; it does not differ between the two current options.

</details>

### Exercise F06-E2 · Recovering only 80% of working capital

Keep the model with 2.5 of working capital. At the end of year 3 you recover only 2 instead of 2.5. How much does NPV change?

<details>
<summary>Solution F06-E2</summary>

The year 3 flow falls by 0.5, and present value falls by 0.5/1.10³ ≈ 0.376. NPV falls to about 1.22 million. Check the reason for the loss and record evidence so you can update the recovery rate when data arrives.

</details>

### Exercise F06-E3 · Price margin, volume margin

Capacity is 320 sets per month, fixed costs 9 million, net price 120 thousand, variable cost 84 thousand. To reach a result of 3 million at maximum capacity, what is the minimum net price?

<details>
<summary>Solution F06-E3</summary>

You need a contribution of (9 + 3) million / 320 = 37.5 thousand per set. The required net price is 121.5 thousand per set. If the price stays at 120, the volume works out to 12 million / 36 thousand, which must be rounded up to 334 sets and exceeds capacity. Then check whether the new price lowers sales volume or changes fees that depend on price.

</details>
