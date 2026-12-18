A simple pendulum gives a way to measure the gravitational acceleration g with simple equipment. For small oscillations, the period T of a pendulum of length L satisfies T = 2π √(L/g), so g = 4π² L / T². This chapter measures several times, calculates the mean, the standard deviation and the standard error, then writes g with its uncertainty.

## Measuring and calculating

Hang a small object on a string. Measure L = 1.000 m from the pivot to the centre of the object. Pull it aside by a small angle, under about 10 degrees. Time 10 oscillations to reduce the effect of your reaction time when pressing the stopwatch. Five trials give 20.08 s, 20.12 s, 19.98 s, 20.05 s and 20.10 s.

The mean is 20.066 s, so T = 2.0066 s. The standard deviation of the five trials is about 0.055 s. The standard error of the mean is 0.055 / √5 ≈ 0.024 s for 10 oscillations, or about 0.0024 s for one period. Substitute into the formula: g = 4π² × 1.000 / 2.0066² ≈ 9.80 m/s². The relative error of g is twice the relative error of T, so the uncertainty of g is about 0.02 m/s². Write the result: g = 9.80 ± 0.02 m/s².

## Comparing with the reference value

Standard gravitational acceleration is defined by convention as 9.80665 m/s². The true value changes with latitude and altitude. The result in this chapter lies within the uncertainty range around the standard value. The standard error reflects only the random variation between trials. A systematic error, such as measuring the string length wrongly, does not shrink when you take more measurements. [NIST, value of standard acceleration of gravity](https://physics.nist.gov/cgi-bin/cuu/Value?gn)

### Exercise S02-E1 · Wrong string length

If the true L is 0.980 m but you still use 1.000 m, how far off is the calculated g?

<details>
<summary>Solution S02-E1</summary>

With L = 0.980 m and the same period, g = 4π² × 0.980 / 2.0066² ≈ 9.61 m/s². Using 1.000 m gives 9.80 m/s², about 2% higher. This bias is about ten times the random uncertainty and does not shrink with more measurements.

</details>

### Exercise S02-E2 · Timing one oscillation

Why not time each oscillation separately and then take the mean?

<details>
<summary>Solution S02-E2</summary>

The error in pressing the stopwatch, about a few tenths of a second, stays almost the same whether you time one oscillation or ten. Timing ten oscillations divides that error by ten when you calculate T. If you time only one oscillation, that error is a large share of a period of about 2 seconds.

</details>

### Exercise S02-E3 · Large angle

A student pulls the pendulum aside by 45 degrees. How will the measured period compare with the formula?

<details>
<summary>Solution S02-E3</summary>

The formula T = 2π √(L/g) is only an approximation for small angles. At large angles, the true period is longer than the formula gives, so the calculated g will be lower. Record the starting angle in the report and keep the angle small.

</details>
