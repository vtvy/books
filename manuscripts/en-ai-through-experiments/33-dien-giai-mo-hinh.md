We know every calculation inside a language model, but we do not clearly understand what the model is doing. The field of mechanistic interpretability tries to read the vectors inside a model as concepts that people can understand. This chapter works out superposition by hand, the reason one neuron often does not match exactly one concept, then looks at how sparse autoencoders pull the concepts apart. [Toy Models of Superposition paper](https://arxiv.org/abs/2209.10652)

## Superposition

If each concept has its own dimension, a d-dimensional model can represent only d concepts. Elhage et al. in 2022 showed that a model can pack in more concepts than it has dimensions, by giving them directions that are nearly, but not quite, perpendicular. They called this superposition. The smallest example: three concepts in a two-dimensional space, as three unit vectors 120° apart. The dot product of any two of them is cos 120° = −0.5.

When only the “cat” concept is on, projecting onto the “weather” direction gives −0.5. Through ReLU, the negative value becomes 0, so the reading is right: no weather. When “cat” and “weather” are on together, projecting onto the “cat” direction gives 1 − 0.5 = 0.5 instead of 1, and projecting onto the “Python code” direction gives −1, which ReLU filters out. The model misreads how strongly “cat” is present. Superposition only pays off when concepts are sparse, that is, rarely on at the same time. If each concept is on with probability 5%, independently, two particular concepts are on together with probability only 0.25%.

![Three vectors in a plane, 120° apart, labelled cat, weather and Python code. Note: the dot product of any two directions is −0.5. When only one feature is on, ReLU turns the overlap into 0. When two features are on at once, there is an error.](hinh/t33-chong-chap.svg)

## Sparse autoencoders

If concepts lie on top of each other, looking at single neurons shows a mixture. A sparse autoencoder is trained to rewrite each vector inside the model as a combination of very few directions, taken from a dictionary much larger than the number of dimensions. In 2024, Anthropic trained sparse autoencoders with up to about 34 million features on Claude 3 Sonnet. Many features are easy to read, such as a feature that fires on every mention of the Golden Gate Bridge, in many languages and even in images. When that feature was amplified, the model talked about the bridge in every answer. [Scaling Monosemanticity, Anthropic](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)

This is only a first step. The autoencoder does not fully rebuild the original vector, and the remaining error is not yet explained. Not every feature is easy to name. Understanding one feature is also not the same as understanding how many features work together to form a chain of reasoning. In 2025, Anthropic began tracing such chains in Claude 3.5 Haiku, with graphs showing which features push which. For the prompt “the capital of the state containing Dallas is”, they found an intermediate step inside, a “Texas” feature, before the model answers Austin. When writing poetry, the model picks a rhyming word first and then writes the line. But the authors themselves say the method gives a satisfying explanation for only about a quarter of the prompts they tried. [On the Biology of a Large Language Model article](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) The field hopes one day to check a model from the inside, for example to see whether it is lying, instead of only looking at its output.

### Exercise T33-E1 · All three concepts on

All three concepts are on with strength 1. Calculate the sum vector and the projection onto each direction. What does the model read?

<details>
<summary>Solution T33-E1</summary>

Three unit vectors 120° apart add up to the zero vector. The projection onto every direction is 1 − 0.5 − 0.5 = 0. The model reads it as if no concept were present. This is the worst case of superposition, and the reason it only works when concepts rarely appear together.

</details>

### Exercise T33-E2 · How many colliding pairs

A model packs in 1,000 concepts, each on with probability 1% per token, independently. On average, how many concepts are on per token? About how many pairs of concepts are on together?

<details>
<summary>Solution T33-E2</summary>

On average 1,000 × 0.01 = 10 concepts are on. The number of pairs among 1,000 concepts is 1,000 × 999 / 2 = 499,500. Each pair is on together with probability 0.0001, so on average about 50 pairs per token. Each pair causes a little noise if the two directions are not perpendicular. The model has to trade off packing in more concepts against putting up with more noise.

</details>

### Exercise T33-E3 · Reading a claim

A news article says: “Researchers have read the thoughts of an AI.” Based on this chapter, rewrite the sentence to be more accurate.

<details>
<summary>Solution T33-E3</summary>

“Researchers have extracted millions of features inside a model. Many features match concepts that are easy to understand, and amplifying them changes the model’s behaviour. The method does not yet explain everything that happens inside, and cannot yet read the whole reasoning process.” The new version states both the result and its limits.

</details>
