Let a marble, a solid cylinder and an empty roll of tape roll down the same board. The marble always wins and the roll of tape always comes last, whichever is heavier. Then roll a can of clear water: it beats them all. In this race what counts is not mass but *where* the mass lies. [Moment of inertia, English Wikipedia](https://en.wikipedia.org/wiki/Moment_of_inertia)

**Safety:** put a box lined with a towel at the foot of the slope. Do not let cans roll on a high table or on stairs.

## Why?

A rolling body has two jobs: to move down and to turn. The farther its mass is from the axle, the harder it is to turn, and the more energy is kept for turning. Let k be the number that measures this: sliding without turning, k = 0; a solid ball 0.4; a solid cylinder 0.5; a thin tube 1. The acceleration is **a = g × sin θ / (1 + k)**. Mass and radius do not appear in the formula.

## Measurements (invented)

The board is 1.50 m long with one end raised 0.15 m, so sin θ = 0.10. The time is t = √(2 × 1.50 / a).

| Body | Time (s) |
| --- | ---: |
| Solid steel marble | 2.07 |
| Solid wooden cylinder | 2.15 |
| Thin paper tube | 2.47 |
| Can of clear water | 1.85 |
| Can of thick soup | 2.16 |

### Exercise S81-E1 · Checking the formula

Work out the expected times for the marble, the solid cylinder and the thin tube. A says that the marble is fast because it is heavy. Design a race to test this. The marble and the cylinder differ by only 0.08 seconds: can that be measured with a stopwatch in the hand?

<details>
<summary>Solution S81-E1</summary>

g × sin θ = 0.98. Marble: √(3 × 1.4 / 0.98) ≈ 2.07. Cylinder: √(3 × 1.5 / 0.98) ≈ 2.14. Tube: √(3 × 2 / 0.98) ≈ 2.47. They agree.

Testing A: race a steel marble against a glass one of the same size, then a large steel marble against a small one. Both races are nearly a draw. More mass is pulled harder, but is harder to move by exactly as much.

0.08 seconds is less than the error of a thumb on a stopwatch (0.1 to 0.2 seconds). Do not time them; *race* them: hold both behind a ruler, lift it, and see which arrives first. A direct comparison is more exact than two separate measurements.

</details>

### Exercise S81-E2 · Water and soup

Find k for the can of clear water from its 1.85 seconds. Why is it so small? Why does thick soup behave like the wooden cylinder? Use this idea to tell a raw egg from a boiled one without breaking it.

<details>
<summary>Solution S81-E2</summary>

a = 2 × 1.50 / 1.85² ≈ 0.877. 1 + k = 0.98 / 0.877 ≈ 1.12, so k ≈ 0.12.

The can itself turns, but most of the water inside only slides down without turning. Little energy has to be shared with turning. Thick soup clings to the wall, so the whole can turns as one block, with k close to 0.5.

Eggs: spin them on a table. A hard-boiled egg spins fast and steadily because it is one solid piece. A raw egg wobbles slowly because the liquid has not caught up. Then touch it lightly to stop it and let go at once: the raw egg starts to turn again, because the liquid inside is still moving.

</details>

### Exercise S81-E3 · How is the energy shared?

For a body with the number k, the share of energy used for turning is k / (1 + k). Work it out for the marble, the cylinder and the tube. Makers of racing wheels care more about a light rim than a light hub: why? Does the formula still hold on a very steep slope?

<details>
<summary>Solution S81-E3</summary>

Marble: 0.4 / 1.4 ≈ 29%. Cylinder: 0.5 / 1.5 ≈ 33%. Tube: 1 / 2 = 50%.

The rim is far from the axle, with k near 1: a gram in the rim must both move forward and turn, so when speeding up it “weighs” almost two grams. A gram in the hub counts only once. At a steady speed the difference almost vanishes.

Too steep a slope: friction can no longer keep the body rolling, it rolls and slips together, and the formula fails. Friction plays an odd part here: without any, everything would slide down at the same rate and the race would be a draw. Reread S35.

Galileo used slopes to slow down falling. His balls *rolled*, so the acceleration he measured was only about 5/7 of that of a sliding body; the rule that distance grows with the square of time still held.

</details>
