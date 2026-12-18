T35 looked at data contamination and saturated benchmarks. The AI Index 2026 raises two more problems: the questions in a benchmark may themselves be wrong, and a rank on a leaderboard may reflect adapting to the platform more than real capability. This chapter works out by hand why picking the best of many variants inflates the score, and reads correctly the “up to 42%” figure that the report gives. [AI Index 2026, Stanford HAI](https://hai.stanford.edu/ai-index/2026-ai-index-report)

## Wrong questions in benchmarks

Truong et al. in 2025 used statistics on how models answer each question to flag suspicious questions, then asked experts to review them. Across nine popular benchmarks, this method reached a precision of up to 84%. The AI Index 2026 reports rates of invalid questions from 2% on MMLU Math to 42% on GSM8K. This needs a careful reading: the number in the chart is the precision on the first 50 flagged questions, that is, of the 50 questions the method finds most suspicious, what percentage experts confirmed as wrong. It does not mean that 42% of all of GSM8K is wrong. [Fantastic Bugs and Where to Find Them in AI Benchmarks paper](https://arxiv.org/abs/2511.16842)

## The leaderboard illusion

Singh et al. in 2025 examined Chatbot Arena, a leaderboard based on users comparing pairs of answers with the Bradley–Terry model from T18. They found that some developers privately test many variants before release, then keep only the score of the best one. The extreme case is 27 private variants from Meta before the release of Llama 4. The data is also uneven: Google and OpenAI are estimated to receive 19.2% and 20.4% of all Arena data, while 83 open-weight models together receive only 29.7%. Adding Arena data can raise relative performance by up to 112% on the Arena distribution itself. [The Leaderboard Illusion paper](https://arxiv.org/abs/2504.20879)

Why does picking the best variant inflate the score? The measured score of each variant equals its real capability plus noise. Even if all variants are equally good, the one with the luckiest noise will have the highest score. This is the same effect as Goodhart’s law in T36: when a number becomes a target for selection, it is pushed above real capability.

![Line of the expected best score against the number of variants N from 1 to 30, in standard deviations of the noise: 0 with 1 variant, 0.56 with 2, 1.16 with 5, 1.54 with 10 and 2.00 with 27 variants.](hinh/t58-diem-cao-nhat.svg)

### Exercise T58-E1 · 27 variants

27 variants have the same real capability. Their measured scores vary with a standard deviation of 5 points. Use the figure to estimate how many points the best variant is above its real capability. What if only 2 variants are tested?

<details>
<summary>Solution T58-E1</summary>

With 27 variants, the expected best score is about 2.00 standard deviations higher, that is 2 × 5 = 10 points. With 2 variants, about 0.56 × 5 ≈ 2.8 points. Nobody cheats, but picking the best variant and publishing only that one is enough to put the score above real capability. The fix is to publish every variant tested, or to measure the chosen variant again on new data.

</details>

### Exercise T58-E2 · Uneven data

Calculate the total share of Arena data for Google and OpenAI. How much does each open-weight model receive on average? How many times more does one large developer receive than an average open model?

<details>
<summary>Solution T58-E2</summary>

Google and OpenAI: 19.2 + 20.4 = 39.6%. Each open model on average: 29.7 / 83 ≈ 0.36%. Google receives about 19.2 / 0.36 ≈ 54 times as much, and OpenAI about 20.4 / 0.36 ≈ 57 times. Whoever has more of a leaderboard’s data can fine-tune more closely to that leaderboard.

</details>

### Exercise T58-E3 · Reading the 42% correctly

On GSM8K, of the 50 questions flagged by the method, 42% were confirmed by experts as wrong. How many questions is that? Why can we not conclude that 42% of GSM8K is wrong? If 3% of the questions in a benchmark cannot be answered correctly, what is the true maximum score, and what does this mean when every model is close to 97%?

<details>
<summary>Solution T58-E3</summary>

0.42 × 50 = 21 questions. The method picks the 50 most suspicious questions, so the error rate in this group is much higher than in the whole benchmark. To know the rate for the whole benchmark, you must check a random sample as in T10. If 3% of the questions cannot be answered correctly, the true maximum score is 97%. When models are all close to 97%, the remaining differences are mostly noise and wrong questions, like the saturation effect in T35.

</details>
