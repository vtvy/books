During the Second World War the Allies wanted to know how many tanks Germany made each month. Ordinary intelligence said about 1,400. One group of analysts asked nobody. They read the numbers stamped on the gearboxes of captured tanks and calculated 246. After the war the German records showed 245. This chapter looks at what a number on a spare part can tell, and when it misleads. [German tank problem, English Wikipedia](https://en.wikipedia.org/wiki/German_tank_problem)

## The idea in one minute

Things are numbered 1, 2, 3… up to N. You come across a few at random. Call the largest number you see *m*, and the number of things you see *k*. N is certainly not smaller than m, and is usually a little larger. By how much? By about the average gap between the numbers seen:

N ≈ m + m / k − 1

For example, having seen 19, 40, 42 and 60: 60 + 60 / 4 − 1 = 74.

## Against the records

| Month | Estimate from serial numbers | Ordinary intelligence | German records |
| --- | ---: | ---: | ---: |
| June 1940 | 169 | 1,000 | 122 |
| June 1941 | 244 | 1,550 | 271 |
| August 1942 | 327 | 1,550 | 342 |

### Exercise H69-E1 · Reading the table fairly

Calculate the error of the serial number method for each month, in tanks and as a percentage. Do the averages, 246 against 245, make us rate the method too highly? Which method is still better?

<details>
<summary>Solution H69-E1</summary>

June 1940: 169 − 122 = +47, or 39% too high. June 1941: −27, 10% too low. August 1942: −15, 4% too low.

An average of 246 against 245 looks like magic, because some months are over and others under, and they cancel. For single months the error is much larger. To tell only the 246 and the 245 is to tell the prettiest part.

Even so, ordinary intelligence was 4 to 8 times as high as the records. An error of 39% is far better than an error of eight times. A fair sentence: “not perfect, but very much better.”

</details>

### Exercise H69-E2 · Tickets at the fair

A school fair sells tickets numbered from 1. You ask five people, and their numbers are 12, 35, 41, 66 and 87. Estimate how many tickets have been sold. Then you learn that this year’s roll began at 1,001, and the real numbers are 1,012, 1,035, 1,041, 1,066 and 1,087. What does the formula give if you use it as it stands? How do you mend it?

<details>
<summary>Solution H69-E2</summary>

m = 87, k = 5: 87 + 87 / 5 − 1 ≈ 103 tickets.

Used directly on the real numbers: 1,087 + 1,087 / 5 − 1 ≈ 1,303. Quite wrong, because the formula assumes that the series begins at 1. Subtract 1,000 first, and it gives 103 again.

How can we tell where a series begins if nobody says? Look at the numbers: five tickets and none below 1,000 is very suspicious. The source tells us that the analysts chose gearboxes because their numbers ran in two unbroken sequences, easier to use than those on the chassis.

There is one more assumption: the five people must be met at random. If you ask the five at the front of the queue, they bought early and have small numbers, and you will guess too low.

</details>

### Exercise H69-E3 · Numbers that did not mean to speak

Serial numbers are stamped to keep track of parts, not to tell anyone about production. Why does that make them a good historical source? Give two other examples of accidental evidence. What could a factory do if it knew that somebody was reading the numbers?

<details>
<summary>Solution H69-E3</summary>

Whoever stamped the number had no reason to boast or to hide. Testimony has a listener, and so may be bent. An accidental trace is more honest, though harder to read.

Examples: the wear on stone steps shows which way people walked; a heap of shells shows what they ate, which few think of writing down; a market bill shows the price of rice, though the writer only wanted to be paid.

A factory could number at random, or skip numbers. Then the trace is no longer accidental and must be read as one reads testimony.

It is the same today: if an online shop numbers its orders one by one, two purchases a week apart show how much it sells. That is why many use random order codes.

</details>
