A large language model does one thing over and over: it looks at the text so far and gives a probability for each unit of text that could come next. Before neural networks, people did this by counting. This chapter builds a bigram model from four short sentences, calculates the probability of a sentence and deals with a word pair that has never been seen. [Word n-gram language model, English Wikipedia](https://en.wikipedia.org/wiki/Word_n-gram_language_model)

## Counting word pairs

The corpus has four sentences: “cat eats fish”, “cat eats rice”, “dog eats rice”, “cat sleeps”. Mark the start of each sentence with ⟨start⟩. A bigram model estimates the probability of the next word from the single word before it: P(word | previous word) = number of times the pair occurs / number of times the previous word occurs.

After ⟨start⟩ comes “cat” 3 times and “dog” once, so P(cat | ⟨start⟩) = 3/4. After “cat” comes “eats” twice and “sleeps” once, so P(eats | cat) = 2/3. After “eats” comes “fish” once and “rice” twice, so P(rice | eats) = 2/3. The probability of the sentence “cat eats rice” is the product 3/4 × 2/3 × 2/3 = 1/3. Run the other way, this is also how text is generated: draw a first word by its probability, then the next word, and so on.

## Unseen pairs and units of text

“dog sleeps” is a perfectly ordinary sentence, but the pair “dog sleeps” never occurs, so the model gives it probability 0. A simple fix is add-one smoothing: add 1 to every pair count and add the vocabulary size V to the denominator. The corpus has 6 words: cat, eats, fish, rice, dog, sleeps. Adding the end-of-sentence mark ⟨end⟩ gives V = 7. Then P(sleeps | dog) = (0 + 1) / (1 + 7) = 1/8.

A large model differs in two ways. First, it looks at the whole long passage before, not just one word, which is how it keeps the thread of an argument. Second, it does not work on words but on tokens, pieces of text chosen by a tokenizer. A token may be a whole word, part of a word, a Vietnamese syllable or a punctuation mark. But the core question is still: given what is there, which piece of text is likely to come next?

### Exercise T06-E1 · The probability of a sentence

Using the unsmoothed bigram model, calculate the probability of the sentence “dog eats fish”.

<details>
<summary>Solution T06-E1</summary>

P(dog | ⟨start⟩) = 1/4. After “dog” comes only “eats”, so P(eats | dog) = 1. P(fish | eats) = 1/3. The product is 1/4 × 1 × 1/3 = 1/12. The sentence is not in the corpus but still has a positive probability, because every pair in it has been seen.

</details>

### Exercise T06-E2 · Smoothing

With add-one smoothing and V = 7, calculate P(eats | cat). Compare with the unsmoothed value.

<details>
<summary>Solution T06-E2</summary>

“cat” occurs 3 times and the pair “cat eats” twice. P = (2 + 1) / (3 + 7) = 3/10 = 0.3, lower than 2/3. Smoothing takes probability away from seen pairs and shares it among unseen ones. With a tiny corpus, add-one takes away too much. With a large corpus the effect is smaller.

</details>

### Exercise T06-E3 · A model only knows what it has read

A classmate adds 100 copies of “cat eats fish” to the corpus. What happens to P(fish | eats)? Relate this to the training data of large models.

<details>
<summary>Solution T06-E3</summary>

The pair “eats fish” now occurs 101 times out of 103 occurrences of “eats”, so P(fish | eats) = 101/103 ≈ 0.98. The model almost always says the cat eats fish. A model only reflects the frequencies in the data it read. Something repeated often online will be treated by the model as “highly likely”, whether it is true or not.

</details>
