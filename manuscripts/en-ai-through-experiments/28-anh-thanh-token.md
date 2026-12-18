ChatGPT, Claude and Gemini can all read images. The common approach is to turn an image into a sequence of tokens that a transformer processes like text, and to teach the model to link images with words. This chapter counts the tokens of an image the way Vision Transformer does, then works out by hand the contrastive loss of CLIP, a model that learns to match images with captions. [Vision Transformer paper](https://arxiv.org/abs/2010.11929)

## Images into patches

Vision Transformer cuts an image into square patches of 16 × 16 pixels, as in the title of the original paper, “an image is worth 16 × 16 words”. A 224 × 224 image has 224 / 16 = 14 patches along each side, or 14 × 14 = 196 patches. Each patch has 16 × 16 × 3 = 768 numbers, for the three color channels. Each patch is multiplied by a matrix to become an embedding vector, a position vector is added, and it then goes into the transformer as a token.

High-resolution images cost more tokens. A 448 × 448 image has 28 × 28 = 784 patches, 4 times as many. The attention part, as in T16, costs 16 times as much. So assistants often shrink large images, or cut an image into a few tiles. A screenshot dense with text can cost more tokens than a passage of text with the same content.

## Learning to match images with words

OpenAI's CLIP learned from 400 million pairs of images and captions taken from the internet. An image encoder and a text encoder turn each side into a vector. In a batch of N pairs, the model computes the cosine between every image and every caption, which gives an N × N table. Training pushes the cells on the diagonal, the correct pairs, up, and the other cells down. [CLIP paper](https://arxiv.org/abs/2103.00020)

In a batch of three pairs, suppose the cosines of the cat photo with the three captions are 0.9, 0.1 and 0.2. Multiply them by a factor of 5 and pass them through softmax along the row: e^4.5 ≈ 90.0, e^0.5 ≈ 1.65, e^1 ≈ 2.72. The probability of the correct match is 90.0 / 94.4 ≈ 0.954, and the loss of the row is −ln 0.954 ≈ 0.047. Once trained, CLIP can classify images without further training: compare the image with the sentences “a photo of a cat”, “a photo of a dog” and pick the closest sentence. This is called zero-shot.

![Three-by-three heat map. The cat photo matches “a cat” with 0.954. The dog photo matches “a dog” with 0.899. The car photo matches “a car” with 0.766, and “a dog” with 0.171.](hinh/t28-clip.svg)

### Exercise T28-E1 · The car photo row

The cosines of the car photo with the three captions are 0.2, 0.4 and 0.7. With a factor of 5, calculate the probability of the correct match and the loss of the row. Why does this row have the largest loss?

<details>
<summary>Solution T28-E1</summary>

Multiplying by 5 gives 1, 2, 3.5. e¹ ≈ 2.72, e² ≈ 7.39, e^3.5 ≈ 33.1. The probability of the correct match is 33.1 / 43.2 ≈ 0.766, and the loss is −ln 0.766 ≈ 0.27. The gap between the correct cosine 0.7 and the largest wrong cosine 0.4 is only 0.3, smaller than in the other two rows. Training will push hardest on this row.

</details>

### Exercise T28-E2 · Counting image tokens

An assistant splits a screenshot of 1,344 × 896 pixels into 14 × 14 patches. How many patches are there? If each patch is one token, how many 500-token pages of text is this image equal to?

<details>
<summary>Solution T28-E2</summary>

1,344 / 14 = 96 and 896 / 14 = 64, so there are 96 × 64 = 6,144 patches. That is about 12 pages of text. In practice, systems often merge neighboring patches or shrink the image to reduce the number of tokens, so the exact figure depends on the model.

</details>

### Exercise T28-E3 · Zero-shot and text in images

Someone sticks a paper label with the word “iPod” on an apple, takes a photo and asks a CLIP-style model to classify it as either “an apple” or “a music player”. The model picks “a music player”. Explain why this can happen.

<details>
<summary>Solution T28-E3</summary>

CLIP learned from captioned images on the internet, where the text in an image often matches the caption. So readable text in an image is a very strong signal, and it can be stronger than the shape of the object. This weakness is called a typographic attack. The general lesson: a model learns correlations in the data, and attackers can exploit those correlations, as in T22.

</details>
