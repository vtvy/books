ChatGPT and Claude do not read letter by letter, nor word by word. They read tokens: pieces of text chosen so that common text fits into few tokens. The price of using a model, the length of the context and even a few strange errors are all counted in tokens. This chapter runs the BPE algorithm by hand on a small corpus, then works out what it means for cost. [Byte pair encoding, English Wikipedia](https://en.wikipedia.org/wiki/Byte_pair_encoding)

## Merging the most common pair

BPE starts with each character as one token. At each step, it counts every pair of tokens that stand next to each other, merges the most common pair into a new token, and repeats. Sennrich et al. brought this method into machine translation in 2016 to handle rare words. [Sennrich et al.'s paper](https://arxiv.org/abs/1508.07909)

The corpus has four Vietnamese words: “nhanh” (fast) 5 times, “nhà” (house) 4 times, “anh” (elder brother) 6 times, “tranh” (picture) 3 times. At first the corpus has 5 × 5 + 3 × 4 + 3 × 6 + 5 × 3 = 70 tokens. The pair “n h” appears 10 times in “nhanh”, 4 times in “nhà”, 6 times in “anh” and 3 times in “tranh”, 23 times in total, the most. Merge it into “nh”, and the corpus has 47 tokens left. Count again: the pair “a nh” occurs 5 + 6 + 3 = 14 times. Merge it into “anh”, leaving 33 tokens. Next, “nh anh” occurs 5 times and is merged into “nhanh”, leaving 28 tokens. After three steps, “nhanh” and “anh” are each just one token, while “tranh” is three tokens: “t”, “r”, “anh”.

| Step | Pair merged | Occurrences | Total tokens |
| --- | --- | --- | --- |
| 0 | (characters) | | 70 |
| 1 | n + h → nh | 23 | 47 |
| 2 | a + nh → anh | 14 | 33 |
| 3 | nh + anh → nhanh | 5 | 28 |

## Tokens decide price and limits

A real tokenizer learns tens of thousands to a few hundred thousand merges from a huge body of text. Text that is common in that body becomes compact tokens, while rare text is split into small pieces. If the body is mostly English, the same content written in another language usually costs more tokens. A 2023 study measured differences in length of up to 15 times between some pairs of languages. Users of those languages pay more and fit less content into the same context window. [Petrov et al.'s paper](https://arxiv.org/abs/2305.15425)

Tokens also explain a few strange errors. The model sees “nhanh” as one block, not the five letters inside it. So the question “how many h's are in this word?” is much harder for it than for a person. Arithmetic on long numbers is also hard, because a number can be split into pieces that do not line up with the ones, tens and hundreds.

### Exercise T14-E1 · The fourth merge

After three steps, the remaining pairs are “nh à” (4 times), “t r” (3 times) and “r anh” (3 times). Carry out the fourth step. How many tokens are left in total?

<details>
<summary>Solution T14-E1</summary>

Merge the most common pair, “nh à”, into “nhà”. Each occurrence removes one token, so the corpus has 28 − 4 = 24 tokens left. Now “nhanh”, “nhà” and “anh” are each one token, and only “tranh” still has three.

</details>

### Exercise T14-E2 · Same content, different language

A document is 3,000 words long. Assume the tokenizer needs 1.3 tokens per word for the English version and 2.0 tokens per word for a translation. Assume an input price of 3 dollars per million tokens. The document is sent 1,000 times a day. Calculate the daily cost of the two versions.

<details>
<summary>Solution T14-E2</summary>

English version: 3,000 × 1.3 = 3,900 tokens each time, 3.9 million tokens a day, or 11.7 dollars. Translation: 6,000 tokens each time, 6 million tokens a day, or 18 dollars, about 54% more expensive. The same context window also holds fewer pages of the translation. The factors 1.3 and 2.0 are assumptions. To know the real numbers, count with the tokenizer of the model you actually use.

</details>

### Exercise T14-E3 · Counting letters

Someone asks a chatbot: “How many n's are in the word ‘nhanh’?” and gets a wrong answer. Use the ideas of this chapter to explain why. Suggest a way of asking that is more likely to get a correct answer.

<details>
<summary>Solution T14-E3</summary>

If “nhanh” is one token, the model sees only one code number for the whole word, not the letters n, h, a, n, h. It has to remember the spelling from its training data instead of counting. A better way is to ask the model to write each letter separated by spaces and only then count. Then each letter becomes its own token. If the model has a tool for running code, the best is to have it count with code, see T21.

</details>
