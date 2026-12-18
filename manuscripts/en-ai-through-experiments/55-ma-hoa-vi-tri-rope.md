The attention score in T15 is the dot product of a query and a key, and it does not know which token comes before which. Without added position information, “dog bites man” and “man bites dog” look the same. GPT-2 in T16 learns a table of vectors, one for each position. Most large language models today use a different method: position encoding by rotation, called RoPE. This chapter works out that rotation by hand. [RoFormer paper, which introduced RoPE](https://arxiv.org/abs/2104.09864)

## Position as an angle of rotation

Su et al. in 2021 split the query and the key into pairs of numbers, and treated each pair as a vector in the plane. For a token at position m, each pair is rotated by an angle m × θ. When the dot product is taken between a query at position m and a key at position n, the two angles of rotation are subtracted, so the score depends only on the distance m − n, not on the absolute positions. So the model understands “3 tokens apart” in the same way at the start or at the end of a text.

Each pair uses a different frequency θ, with θᵢ = 10,000^(−2i/d), where d is the number of dimensions. High-frequency pairs rotate fast and tell nearby tokens apart well. Low-frequency pairs rotate slowly and encode long distances. When averaged over all pairs, the score tends to fall as the distance grows, a property the authors call long-term decay.

![A line of the average RoPE score against the distance m − n from 1 to 10,000 on a log scale, with d = 128. The score is about 0.97 at distance 1, 0.67 at 10, 0.48 at 100 and 0.16 at 1,000, then fluctuates around 0.](hinh/t55-rope.svg)

## The link with long context

With d = 128, the slowest pair makes one full turn after about 54,000 tokens. If a model is trained only on short texts, it has never seen the angles that go with very long distances. Many methods for extending the context today work by shrinking these angles, so that new positions still fall in the range of angles the model is used to. This is part of the reason why the long context in T26 needs both changes to the architecture and further training on long texts.

### Exercise T55-E1 · Rotating a vector

The query of one pair is q = (1, 0), and θ = 0.5 radians. Calculate q after rotation at position m = 3.

<details>
<summary>Solution T55-E1</summary>

The angle of rotation is 3 × 0.5 = 1.5 radians. q after rotation = (cos 1.5, sin 1.5) ≈ (0.071, 0.997). The length of the vector is still 1. A rotation changes only the direction, not the size, so it does not distort the information in the query.

</details>

### Exercise T55-E2 · Only the distance matters

Let q = k = (1, 0) and θ = 0.5. Calculate the attention score when the query is at position 3 and the key is at position 1, then when the query is at position 10 and the key is at position 8. Compare the two results.

<details>
<summary>Solution T55-E2</summary>

After rotation, the dot product of two unit vectors equals the cosine of the difference between their angles. Case 1: cos(3 × 0.5 − 1 × 0.5) = cos 1 ≈ 0.540. Case 2: cos(10 × 0.5 − 8 × 0.5) = cos 1 ≈ 0.540. The two results are equal because the distance is 2 in both cases. This is the relative position property of RoPE.

</details>

### Exercise T55-E3 · The fastest and slowest wavelengths

With d = 128 and base 10,000, calculate θ for the fastest pair (i = 0) and the slowest pair (i = 63), then calculate how many tokens it takes for each pair to rotate one full turn of 2π.

<details>
<summary>Solution T55-E3</summary>

Fastest pair: θ₀ = 10,000⁰ = 1, one full turn after 2π ≈ 6.3 tokens. Slowest pair: θ₆₃ = 10,000^(−126/128) ≈ 1.15 × 10⁻⁴, one full turn after 2π / θ₆₃ ≈ 54,400 tokens. The fast pair tells apart tokens that sit next to each other, and the slow pair shows whether two tokens are a few thousand or a few tens of thousands of tokens apart.

</details>
