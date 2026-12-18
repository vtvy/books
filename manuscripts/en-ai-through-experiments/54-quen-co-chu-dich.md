T41 showed that a model can memorize its training data. If a model has learned some hazardous knowledge, can that knowledge be removed without training the model again from scratch? This line of research is called machine unlearning. This chapter reads the results on the WMDP benchmark and works out by hand why a score near chance does not necessarily mean the knowledge is gone. [WMDP paper](https://arxiv.org/abs/2403.03218)

## Measuring and removing hazardous knowledge

Li et al. in 2024 published WMDP, with 3,668 multiple-choice questions on biosecurity, cybersecurity and chemical security. The questions were carefully filtered to remove sensitive information before publication, and serve as an indirect measure of hazardous knowledge. Each question has four options, so guessing scores about 25%. The same paper proposed a method called RMU, called Cut in its first version, which steers the model’s internal representations when it meets content that should be forgotten.

On the Zephyr-7B model, RMU lowered the WMDP-Bio score from 65.5% to 29.3%, and WMDP-Cyber from 42.9% to 24.9%. General knowledge on MMLU stayed almost the same, going from 58.5% to 57.0%.

![Bar chart before and after RMU. WMDP-Bio falls from 65.5% to 29.3%. WMDP-Cyber falls from 42.9% to 24.9%. MMLU goes from 58.5% to 57.0%. A dashed horizontal line marks chance at 25%.](hinh/t54-quen-co-chu-dich.svg)

## Suppressed or truly removed

The International AI Safety Report 2025 notes that current unlearning methods usually suppress knowledge rather than remove it completely. The model may look as if it does not know, but the knowledge is still hidden inside and can come back after further fine-tuning or with questions written in a different way. This makes governance harder: an evaluation with a low score is not enough to conclude that a model is safe. [International AI Safety Report 2025](https://arxiv.org/abs/2501.17805)

### Exercise T54-E1 · How much was removed

For WMDP-Bio, calculate the part of the score above chance before and after RMU. What percentage of that part did RMU remove? How many points of general knowledge on MMLU were lost?

<details>
<summary>Solution T54-E1</summary>

Before: 65.5 − 25 = 40.5 points above chance. After: 29.3 − 25 = 4.3 points. The part removed: (40.5 − 4.3) / 40.5 ≈ 89%. MMLU lost 58.5 − 57.0 = 1.5 points. For WMDP-Cyber, 24.9% is already right at chance.

</details>

### Exercise T54-E2 · Is it different from guessing

Suppose a benchmark has 1,000 questions with four options each. For a model that guesses completely at random, what is the standard deviation of its accuracy? How many standard deviations is a score of 29.3% from 25%? What can you conclude?

<details>
<summary>Solution T54-E2</summary>

Standard deviation √(0.25 × 0.75 / 1,000) ≈ 0.0137, or about 1.4 percentage points, as in the confidence interval calculation in T10. 29.3 − 25 = 4.3 points, about 3.1 standard deviations. A model that only guesses rarely reaches this level, so the model most likely still has a little knowledge left. The real number of WMDP-Bio questions is not 1,000, so this is only an illustrative calculation.

</details>

### Exercise T54-E3 · Checking to be sure

A team claims to have removed hazardous knowledge because its WMDP score is back near 25%. Propose two tests to see whether the knowledge is really gone or only suppressed. Relate this to T36.

<details>
<summary>Solution T54-E3</summary>

First test: fine-tune the model further on a small amount of data, even unrelated data, then measure again. If the score recovers quickly, the knowledge was only suppressed. Second test: ask about the same knowledge in a different way, such as rewording the question, switching language, or using the attacks in T50. As with the backdoors in T36, good behaviour on the surface does not prove that anything inside has changed.

</details>
