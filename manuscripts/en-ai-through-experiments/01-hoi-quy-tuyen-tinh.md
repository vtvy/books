Most of machine learning starts from something simple: find a pattern that fits the data you have, then use it to guess new cases. The simplest way is to fit a straight line. This chapter fits a line to five students by least squares, reads the residuals and asks when a prediction should not be trusted. [Ordinary least squares, English Wikipedia](https://en.wikipedia.org/wiki/Ordinary_least_squares)

## Fitting a line by hand

Five students record their hours of self-study per week x and their test score y: (2, 55), (4, 62), (6, 70), (8, 74), (10, 84). We look for the line y = a + b x that makes the sum of squared vertical distances from the points to the line as small as possible. The formulas are b = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)² and a = ȳ − b x̄.

The means are x̄ = 6 hours and ȳ = 69 points. The deviations of x are −4, −2, 0, 2, 4. The deviations of y are −14, −7, 1, 5, 15. The sum of products is 56 + 14 + 0 + 10 + 60 = 140. The sum of squared x deviations is 16 + 4 + 0 + 4 + 16 = 40. So b = 140 / 40 = 3.5 points per hour and a = 69 − 3.5 × 6 = 48. The fitted line is y = 48 + 3.5 x.

## Residuals and goodness of fit

A residual is the actual score minus the predicted score. The line predicts 55, 62, 69, 76, 83, so the residuals are 0, 0, 1, −2, 1. They sum to 0, which is always true for a least-squares line with an intercept. The sum of squared residuals is 6. The sum of squared deviations of y around its mean is 196 + 49 + 1 + 25 + 225 = 496. The ratio R² = 1 − 6 / 496 ≈ 0.988 says the line accounts for almost all the variation in score among these five students.

A high R² does not mean that one more hour of study will add 3.5 points for anyone. The line only describes the five students we have. Students who study more may also sleep more or have extra tutoring. Observational data shows an association, not yet a cause.

### Exercise T01-E1 · Predicting inside the range

Use the fitted line to predict the score of a student who studies 7 hours a week.

<details>
<summary>Solution T01-E1</summary>

y = 48 + 3.5 × 7 = 72.5 points. 7 hours lies within the 2–10 hours of the data, so this is interpolation. With five data points, say “about 72 points” rather than 72.5.

</details>

### Exercise T01-E2 · Predicting outside the range

Predict the score for a student who studies 15 hours and one who studies 30 hours. What do the results say about extrapolation?

<details>
<summary>Solution T01-E2</summary>

15 hours gives 48 + 52.5 = 100.5 points and 30 hours gives 153 points. Both exceed the 100-point scale. The line does not know the scale has a ceiling. The model is only trustworthy in the region covered by data, here 2–10 hours.

</details>

### Exercise T01-E3 · From association to advice

A classmate concludes: “Anyone who studies 2 more hours a week will gain 7 points.” Correct the sentence so it matches the data.

<details>
<summary>Solution T01-E3</summary>

“Among these five students, each extra hour of self-study goes with a score about 3.5 points higher on average.” The new sentence only describes the data we have. To know whether studying more raises scores, you need a controlled experiment, or at least data on other factors such as sleep and tutoring.

</details>
