Two models are trained separately, with different architectures and different data; one may even look at images while the other reads text. Do they learn the same way of representing the world? Huh et al. in 2024 argue that they do, and that the larger they get, the more alike they become. They call the point of convergence the Platonic representation, after Plato’s idea of an ideal reality. In what sense this is true is still an open theoretical question. [The Platonic Representation Hypothesis paper](https://arxiv.org/abs/2405.07987)

## Measuring how alike two representations are

Two models do not share a coordinate system, so their vectors cannot be compared directly. But we can compare, for each data point, which points lie near it. The authors use a mutual-neighbour measure: for each point, take the k nearest points by the cosine similarity of T08 in model A and in model B, count the points that appear in both sets, and divide by k. Averaging over all points gives a number between 0 and 1. For vision models, they used k = 10 on 1,000 images from the Places-365 set, comparing 78 models. Models that solve more tasks in the VTAB benchmark tend to be more alike.

![Two panels, model A and model B, each placing six words: cat, dog, tiger, car, train, plane. The positions differ, but in both panels the three animals sit in one corner and the three vehicles in another.](hinh/t72-bieu-dien-chung.svg)

## Images and words meet too

For image–caption pairs in the WIT set, the authors took 1,024 samples, fed the images to vision models and the captions to language models, then measured mutual neighbours with k = 10. The two models never saw each other’s data, unlike CLIP in T28, which is trained to match images with text. Yet the better the language model, measured as 1 minus bits per byte of text, the more alike it is to the vision model, along a nearly straight line. The authors also note the limits: much is still left to explain, and models specialized for one narrow task may not converge.

```mermaid
%% alt: The Platonic representation hypothesis. One world produces both images and text. A vision model learns from images, a language model from text. As both grow larger and better, the distances between data points in the two models become more alike, heading towards a shared representation.
flowchart TD
  W[One and the same world] --> I[Images]
  W --> T[Text]
  I --> V[Vision model]
  T --> L[Language model]
  V ==> P[Larger and better:<br>distances between points grow more alike]
  L ==> P
```

### Exercise T72-E1 · Nearest neighbours

Coordinates in the two models. Model A: cat (1, 1), dog (1.6, 1.3), tiger (1.3, 2.2), car (4, 1), train (4.6, 1.6), plane (5, 3). Model B: cat (1.5, 4), dog (1, 4.6), tiger (2.2, 4.3), car (4.2, 1.2), train (4, 2), plane (5.2, 1.6). Using straight-line distance, find each word’s nearest neighbour in each model. Compute the mutual-neighbour score with k = 1.

<details>
<summary>Solution T72-E1</summary>

Model A: cat → dog, dog → cat, tiger → dog, car → train, train → car, plane → train. Model B: cat → tiger, dog → cat, tiger → cat, car → train, train → car, plane → car. They agree on dog, car and train: 3 of 6 words. The score is 3 / 6 = 0.5. For example: in A, cat is √(0.36 + 0.09) ≈ 0.67 from dog and √(0.09 + 1.44) ≈ 1.24 from tiger, so its nearest neighbour is dog.

</details>

### Exercise T72-E2 · Changing k

Recompute the mutual-neighbour score with k = 2 for the same two models. Why does the score change? With 1,000 points and k = 10, if two models ranked neighbours at random, what would the expected score be?

<details>
<summary>Solution T72-E2</summary>

With k = 2, each animal’s two neighbours are the other two animals, and each vehicle’s two neighbours are the other two vehicles, in both models. The score is 6 / 6 = 1. The two models agree on the groups but not on the order within a group, so a small k looks at fine detail while a larger k looks at broader structure. At random: each of A’s neighbours has a probability of about k / (n − 1) = 10 / 999 ≈ 1% of being in B’s set, so the expected score is about 0.01. Any score clearly above that shows the two models really are alike.

</details>

### Exercise T72-E3 · How many pairs to compare

With 78 vision models, how many pairs of models are there to compare? Why is it more surprising that language models and vision models are alike than that CLIP matches images with text in T28? Relate this to T33.

<details>
<summary>Solution T72-E3</summary>

78 × 77 / 2 = 3,003 pairs. CLIP is trained precisely to place an image and its caption close together, so their closeness is the goal. The language and vision models here are trained separately and never see each other’s data, so if they still measure distances alike, both are probably learning the same structure of the world. If so, the features T33 finds in one model may also be present in another. In what sense, and to what degree, they are alike is still not fully answered.

</details>
