A loan of 30 million VND is repaid over three months at 1% per month on the opening balance of each month. The level-payment formula gives a payment per period of 10,200,663.34 VND. Nobody transfers that odd amount. The lender rounds the payment, then lets the final period absorb the difference. This exercise builds a schedule with rounding and checks how much total interest changes. This is a practice model. A real loan contract may have different rules on fees, day count and rounding. [Amortizing loan, English Wikipedia](https://en.wikipedia.org/wiki/Amortizing_loan)

## Building the schedule line by line

Each period, interest equals the opening balance times 1%, rounded to the dong. The payment is rounded up to 10,201,000 VND. The principal portion equals the payment minus interest. The closing balance equals the opening balance minus the principal portion. The final period pays exactly the remaining balance plus that period's interest.

| Period | Opening balance | Interest | Payment | Principal | Closing balance |
|---|---:|---:|---:|---:|---:|
| 1 | 30,000,000 | 300,000 | 10,201,000 | 9,901,000 | 20,099,000 |
| 2 | 20,099,000 | 200,990 | 10,201,000 | 10,000,010 | 10,098,990 |
| 3 | 10,098,990 | 100,990 | 10,199,980 | 10,098,990 | 0 |

Check by column. The principal column adds up to 30,000,000. The interest column adds up to 601,980, which equals total payments of 30,601,980 minus the loan amount. The final period is 1,020 VND lower than the first two, because the first two periods paid slightly more than the exact level payment.

## What does rounding change in the total?

If you round the payment down to 10,200,000 VND, the first two periods repay less principal. The remaining balance is larger and keeps earning interest. The final period is then higher than the regular payment. Record the rounding direction and the final-period rule in the file, so that whoever receives the schedule knows why the final period differs from the others.

### Exercise F19-E1 · Rounding down

Rebuild the schedule with a payment of 10,200,000 VND. What are the final payment and total interest?

<details>
<summary>Solution F19-E1</summary>

Period 1: interest 300,000, remaining balance 20,100,000. Period 2: interest 201,000, remaining balance 10,101,000. Period 3: interest 101,010, payment 10,202,010. Total interest is 602,010, which is 30 VND higher than the rounded-up schedule.

</details>

### Exercise F19-E2 · Paying extra in the first period

Using the schedule from the start of the chapter, the borrower pays an extra 5 million VND in period 1 and keeps the payment of 10,201,000 in period 2. What remains for period 3?

<details>
<summary>Solution F19-E2</summary>

After period 1, the balance is 30,000,000 + 300,000 − 15,201,000 = 15,099,000. Period 2 has interest of 150,990, leaving a balance of 5,048,990. Period 3 has interest of 50,490 and a payment of 5,099,480. Total interest falls from 601,980 to 501,480. Before paying extra, check whether the contract has an early repayment fee.

</details>

### Exercise F19-E3 · Interest by number of days

Switch to interest of 12% per year, calculated on actual days on a 365-day basis. The three periods are 31, 30 and 31 days long, and the payment is still 10,201,000. Calculate the interest for each period.

<details>
<summary>Solution F19-E3</summary>

Period 1: 30,000,000 × 12% × 31/365 = 305,753, leaving a balance of 20,104,753. Period 2: interest 198,293, leaving a balance of 10,102,046. Period 3: interest 102,958, payment 10,205,004. Period 1 interest is higher than 300,000 because 31 days is longer than one twelfth of a year.

</details>
