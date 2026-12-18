The final part of the book moves from what the field does not yet know to limits that have been proven or measured. The first chapter asks: which problems can a transformer solve when it answers at once, without writing intermediate steps? Theory shows that there are simple problems it cannot solve for every input length, and the chain of thought from T27 extends exactly that part. This chapter also looks at a limit measured in experiments: the reversal curse. [Merrill and Sabharwal’s paper](https://arxiv.org/abs/2310.07923)

## Fixed serial depth

In a transformer, each layer processes all positions at the same time. A 96-layer model that answers at once has only 96 computation steps in sequence, however long the input is. Yet many problems need a number of sequential steps that grows with the input length. For example: tracking who holds the ball after 1,000 passes, where each pass depends on the one before. Theoretical results show that, under standard hypotheses of computational complexity theory, there are problems such as checking whether two vertices of a graph are connected, or simulating a finite-state machine, that a transformer answering at once cannot solve for every input length.

When it writes a chain of thought, each new token passes through all 96 layers again and can read the tokens before it. 1,000 thinking tokens give up to 96,000 sequential steps. Merrill and Sabharwal proved in 2023 that the gain depends on the number of tokens. A number of steps that grows logarithmically with the input length helps only very little. A linear number of steps is enough to recognize every regular language. A polynomial number of steps, with one variant of normalization, gives exactly the class of problems solvable in polynomial time. This is a result about expressive power: such a set of weights exists. It does not guarantee that training will find that set of weights.

![Two 4-layer grids. On the left, “Answer at once”: the computation path goes straight up through the 4 layers of the last column, serial depth 4. On the right, “With a chain of thought”: the token made at the top of each column becomes the input of the next column, and the computation path goes through 6 columns, depth 4 × 6 = 24.](hinh/t38-do-sau-tuan-tu.svg)

## The reversal curse

Berglund et al. in 2023 fine-tuned models on made-up sentences such as “Uriah Hawthorne is the composer of Abyssal Melodies”. The model could answer “Who is Uriah Hawthorne?”, but for “Who composed Abyssal Melodies?” the probability of the correct name was no higher than that of a random name. With real celebrities, GPT-4 correctly answered who a star’s mother is 79% of the time, but only 33% of the time when asked the reverse question, who that mother’s child is. [Reversal Curse paper](https://arxiv.org/abs/2309.12288)

The model learns to predict the next token in one direction, so “A is B” in the data does not automatically teach “B is A”. But when the sentence “A is B” is right there in the context, the model can reason backwards. This is one more reason to use RAG as in T20: put facts in the context instead of relying on memory in the weights.

### Exercise T38-E1 · Passing the ball

A simplifying assumption: each layer can handle at most one pass. How many passes at most can a 48-layer model track when it answers at once? If each thinking token records who holds the ball after one pass, how many tokens are needed for 1,000 passes, and what is the maximum serial depth?

<details>
<summary>Solution T38-E1</summary>

Answering at once: at most 48 passes. With a chain of thought: about 1,000 tokens, one per pass. The maximum serial depth is 48 × 1,000 = 48,000 steps. A chain of thought trades tokens for depth: a problem that needs many sequential steps must be paid for with many tokens. The one-pass-per-layer assumption is only for illustration. A real model may do more or less per layer.

</details>

### Exercise T38-E2 · A simple model of the curse

A dataset has 10,000 facts of the form “A is B”. Only 30% of them also appear in the reverse form “B is A”. Suppose the model correctly answers 90% of questions in a direction it has seen, and almost 0% in a direction it has not seen. Estimate the accuracy for forward questions and for reverse questions.

<details>
<summary>Solution T38-E2</summary>

Forward: every fact appears in the forward direction, so about 90%. Reverse: 0.3 × 0.9 + 0.7 × 0 = 27%. The gap resembles GPT-4’s results of 79% and 33%. This model simplifies a lot, but it explains why famous facts, which are written in both directions, are less affected.

</details>

### Exercise T38-E3 · Designing a lookup bot

A library wants a bot that answers both “Who wrote book X?” and “Which books did author Y write?”. Based on this chapter, suggest a way to avoid the reversal curse.

<details>
<summary>Solution T38-E3</summary>

Do not rely on memory in the weights. Store the book data in a database indexed by both book title and author name, then look it up as a tool as in T21, or put the retrieved passage into the context as with RAG in T20. When “Book X was written by Y” is in the context, the model can answer in both directions. If you still want to fine-tune, write the data in both directions.

</details>
