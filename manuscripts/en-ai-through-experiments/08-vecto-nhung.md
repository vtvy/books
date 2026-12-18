To let a machine compare the meaning of two words or two sentences, each one is represented by a list of numbers called an embedding vector. Two close meanings have vectors pointing in nearly the same direction. Cosine similarity measures that. This chapter uses made-up three-dimensional vectors to calculate by hand, then explains how real vectors differ. [Cosine similarity, English Wikipedia](https://en.wikipedia.org/wiki/Cosine_similarity)

## Cosine similarity

For two vectors a and b, cos(a, b) = (a · b) / (|a| × |b|), where a · b is the sum of the products of the components and |a| is the length of the vector. The result lies between −1 and 1. A value of 1 means the same direction and 0 means perpendicular.

Suppose three words have these vectors: cat = (0.8, 0.6, 0.1), dog = (0.7, 0.7, 0.2), car = (0.1, 0.2, 0.9). The product cat · dog = 0.56 + 0.42 + 0.02 = 1.00. The lengths are |cat| = √(0.64 + 0.36 + 0.01) ≈ 1.005 and |dog| = √(0.49 + 0.49 + 0.04) ≈ 1.010. So cos(cat, dog) ≈ 1.00 / (1.005 × 1.010) ≈ 0.985. In the same way, cos(cat, car) ≈ 0.311. Cat is much closer to dog than to car.

## Adding and subtracting meaning, and the limits

In the familiar example, the vector for “king” minus “man” plus “woman” lands near “queen”. Try it with made-up three-dimensional vectors: king = (0.9, 0.9, 0.1), man = (0.1, 0.9, 0.1), woman = (0.1, 0.1, 0.9), queen = (0.9, 0.1, 0.9). The calculation king − man + woman = (0.9, 0.1, 0.9) matches queen exactly. The example fits perfectly because the numbers were chosen to fit.

Real vectors have hundreds to thousands of dimensions, learned from how words appear next to each other in text. No dimension comes with a meaning as easy to name as “royal” or “female”. Because they learn from real text, vectors also learn the prejudices in that text. For example, a job title may sit closer to “man” than to “woman” simply because newspapers tend to write that way. Semantic search, document recommendations and assistants that answer from documents all rely on this cosine comparison.

### Exercise T08-E1 · Dog and car

Calculate cos(dog, car) with the vectors above.

<details>
<summary>Solution T08-E1</summary>

The product dog · car = 0.07 + 0.14 + 0.18 = 0.39. |car| = √(0.01 + 0.04 + 0.81) ≈ 0.927. cos ≈ 0.39 / (1.010 × 0.927) ≈ 0.416. Dog is a little closer to car than cat is, because dog’s third component is larger.

</details>

### Exercise T08-E2 · Who is the king closest to?

With the made-up vectors, calculate cos(king, queen) and cos(king, man). Is the result surprising?

<details>
<summary>Solution T08-E2</summary>

king · queen = 0.81 + 0.09 + 0.09 = 0.99. |king| = |queen| = √1.63 ≈ 1.277, so cos ≈ 0.99 / 1.63 ≈ 0.607. king · man = 0.09 + 0.81 + 0.01 = 0.91. |man| = √0.83 ≈ 0.911, so cos ≈ 0.91 / (1.277 × 0.911) ≈ 0.782. By these vectors, king is closer to man than to queen. “Close in meaning” depends on which dimensions count, and a single cosine does not say which aspect it measures.

</details>

### Exercise T08-E3 · Length does not matter

Multiply the cat vector by 2 to get (1.6, 1.2, 0.2). How does its cosine with dog change? Why is this useful?

<details>
<summary>Solution T08-E3</summary>

The product and the length of cat both double, so the cosine stays ≈ 0.985. Cosine measures only direction, not length. Thanks to this, a long passage and a short one on the same topic are still treated as close, even if their vectors differ in length.

</details>
