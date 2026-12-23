Drop a marble and it falls faster and faster. Drop a paper baking cup and it speeds up a little, then falls steadily. It has reached its *terminal velocity*: the drag of the air just equals its weight. With a stack of paper cups and a stopwatch, we can find the law of air resistance in an ordinary room. [Terminal velocity, English Wikipedia](https://en.wikipedia.org/wiki/Terminal_velocity)

## The idea

The faster a thing falls, the harder the air resists. For something the size of a baking cup, drag is proportional to the **square** of the speed. When the fall is steady:

weight = drag, so v² is proportional to the mass m, and **v is proportional to √m**.

The neat trick: put several cups inside one another and the mass grows, while the shape and the surface facing the air stay almost the same. We change just one thing.

## Method

1. Stick a mark on the wall 2 m above the floor. Drop the cups from 2.5 m, base downwards, so that they have half a metre of “run-up”. Ask an adult to do the dropping, and do not stand on a swivel chair or a weak table.
2. Start the watch as the cups pass the mark and stop it when they reach the floor. Turn off fans and shut the door.
3. Drop each stack five times and take the mean.

## Measurements (invented, for practice)

| Cups in the stack | Time to fall 2 m (s) |
| ---: | ---: |
| 1 | 2.22 |
| 2 | 1.57 |
| 4 | 1.11 |
| 9 | 0.76 |

### Exercise S69-E1 · Square root or simple proportion?

Work out the speed of each stack. Do four cups fall four times as fast as one? Test the law that v is proportional to √m by calculating v² / number of cups.

<details>
<summary>Solution S69-E1</summary>

| Cups n | v (m/s) | v² / n |
| ---: | ---: | ---: |
| 1 | 0.90 | 0.81 |
| 2 | 1.27 | 0.81 |
| 4 | 1.80 | 0.81 |
| 9 | 2.63 | 0.77 |

Four cups are only twice as fast, not four times. The last column hardly changes in the first three rows, which fits the square-root law. If v were proportional to mass, v / n would stay the same, but it falls from 0.90 to 0.45 within those rows. The row for nine cups is a little low; the next exercise looks for the reason.

</details>

### Exercise S69-E2 · Did the nine cups go wrong?

By the law, nine cups should fall at 2.70 m/s, but 2.63 was measured. Name two suspects. After falling a distance x from rest, the speed is the terminal velocity v times √(1 − e^(−2gx/v²)). Calculate this for 1 cup and for 9 cups at x = 0.5 m. How would you improve the experiment?

<details>
<summary>Solution S69-E2</summary>

Suspect one: the heavy stack has not yet reached terminal velocity when it passes the mark. Suspect two: the hand on the stopwatch. An error of 0.1 s in 0.76 s is already 13%, much more than the difference we are looking at.

Take g = 9.8. For 1 cup, v² = 0.81: 2gx / v² = 9.8 / 0.81 ≈ 12.1, so it has reached almost 100%. For 9 cups, v² = 7.29: 9.8 / 7.29 ≈ 1.34, and the square root of (1 − 0.26) ≈ 0.86. The stack of nine has reached only 86% as it passes the mark.

So suspect one is real, and it explains the direction of the error. To improve: drop from higher up, for example in a stairwell with an adult watching, or film in slow motion and measure only the last metre. Filming deals with suspect two as well.

</details>

### Exercise S69-E3 · The skydiver and the mouse

(a) The source says that a skydiver lying face down has a terminal velocity of about 55 m/s, and reaches 50% of it after 3 seconds, 90% after 8 and 99% after 15. Check this with v = terminal velocity × tanh(gt / terminal velocity). (b) Shrink an animal 10 times in all three dimensions, keeping its shape. By what factor do its mass and its area fall? And its terminal velocity? (c) “Heavy things fall faster than light things”: true or false?

<details>
<summary>Solution S69-E3</summary>

(a) After 3 s: tanh(0.535) ≈ 0.49. After 8 s: tanh(1.43) ≈ 0.89. After 15 s: tanh(2.67) ≈ 0.99. The source agrees with the formula.

(b) The mass falls 1,000 times and the area 100 times. v² is proportional to mass / area, so it falls 10 times, and v falls √10 ≈ 3.2 times. A small animal falls much more slowly, which is one reason why an insect can drop off a table unharmed. Do not try this with any animal.

(c) It depends. In a vacuum it is false: everything falls alike. In air, for the same shape and size, it is true, as with four cups and one. But for two marbles falling from a table, drag is still so small that we can hardly see a difference.

</details>
