A combined order has three lines at the same price. The shop gives a 20,000 VND discount on the whole order and must record each line's share of the discount so that later refunds are correct. An even split gives 6,666.67 VND per line. Rounding each line to 6,667 VND makes the total 20,001 VND, one VND more discount than the invoice promised. This chapter keeps money as whole VND and splits it so the parts always add up to the original total. [Largest remainder method, English Wikipedia](https://en.wikipedia.org/wiki/Largest_remainder_method)

## Why rounding each part does not add up

Each rounding is off by at most half a VND. Three roundings can add up to an error of one and a half VND, so the rounded total can be too high or too low. Floating-point numbers do not solve this. They also add small errors when you add many times. Store money as an integer in the smallest unit. For Vietnamese dong, that unit is the dong. For currencies with cents, it is the cent.

The rule in this chapter has three steps. Take the integer part of each share. Work out how many VND are still missing from the total. Give each missing VND to the lines with the largest remainders. When remainders are equal, favour the lower line ID. Each line gets at most one extra VND, so no line is off by more than one VND from its exact share.

## Splitting with integers and largest remainder

```js
function allocate(total, weights) {
  const sum = weights.reduce((a, w) => a + w, 0);
  const shares = weights.map((w) => Math.floor((total * w) / sum));
  const order = weights
    .map((w, i) => ({ i, rest: (total * w) % sum }))
    .sort((a, b) => b.rest - a.rest || a.i - b.i);
  let left = total - shares.reduce((a, s) => a + s, 0);
  for (const { i } of order) {
    if (left === 0) break;
    shares[i] += 1;
    left -= 1;
  }
  return shares;
}
```

The function takes a non-negative total and positive integer weights already sorted by line ID. A weight can be the line price or the quantity. `allocate(20000, [1, 1, 1])` returns `[6667, 6667, 6666]`. The three remainders are equal, so the first two lines each get one extra VND. The product `total * w` must stay below `Number.MAX_SAFE_INTEGER`. For larger numbers, use `BigInt` or a decimal type in the database.

Write two tests for any random input. The parts add up to `total`. Each part differs from `total * w / sum` by less than one VND. After splitting, store the result on each order line. Later operations such as refunds use the stored numbers and do not split again.

### Exercise W19-E1 · Splitting by ratio

Split 10,000 VND across three lines whose prices are in the ratio 7 : 5 : 3. What is the result?

<details>
<summary>Solution W19-E1</summary>

The total weight is 15. The integer parts are 4,666, 3,333 and 2,000, which add up to 9,999. The remainders are 10, 5 and 0 out of 15. The remaining VND goes to the first line. The result is 4,667, 3,333 and 2,000, which totals exactly 10,000.

</details>

### Exercise W19-E2 · Returning one line

The order at the start of the chapter stored discounts of 6,667, 6,667 and 6,666. Each line costs 50,000 VND. The customer returns the third line. How much do you refund?

<details>
<summary>Solution W19-E2</summary>

The customer paid 50,000 − 6,666 = 43,334 VND for that line, so you refund 43,334 VND. If you rerun the function on an order with only two lines left, each line gets 10,000 VND of discount. The discount recorded on the two kept lines would change, even though those two lines have no new transaction.

</details>

### Exercise W19-E3 · On-screen order

A developer passes the lines in the order they are displayed, and the user can drag to reorder them. What bug can happen?

<details>
<summary>Solution W19-E3</summary>

When remainders are equal, the extra VND follows the position on screen. The same order can be split differently in two calculations, such as on the client and on the server. Sort by a stable key such as line ID before splitting, calculate in only one place and store the result.

</details>
