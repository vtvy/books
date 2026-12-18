A model only knows what was in its training data, and does not know a shop’s own policies or a document published last week. A common way to make up for this is RAG, retrieval-augmented generation: before answering, the system finds relevant passages of documents and puts them into the prompt. This chapter uses the cosine similarity from T08 to retrieve by hand, then measures the quality of the retrieval. The figures in this chapter are simulated. [Lewis et al.’s RAG paper](https://arxiv.org/abs/2005.11401)

## Retrieval with embedding vectors

Documents are split into chunks of a few hundred tokens each. Each chunk is turned into an embedding vector and stored. When a question arrives, the system embeds the question, calculates the cosine with every chunk, takes the k highest, then sends them to the model with the instruction “answer only from the chunks below and say which chunk you used”. [Retrieval-augmented generation, English Wikipedia](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)

The question “How long do I have to return an item after buying it?” has the made-up vector q = (0.9, 0.1, 0.3). Four chunks have vectors: A “General returns policy: 30 days” (0.8, 0.2, 0.4), B “Shipping fees” (0.2, 0.9, 0.1), C “Exchanging faulty items: 7 days, free of charge” (0.7, 0.1, 0.6) and D “Opening hours” (0.1, 0.3, 0.9). |q| ≈ 0.954. q · A = 0.72 + 0.02 + 0.12 = 0.86 and |A| ≈ 0.917, so cos ≈ 0.984. In the same way, the cosine with C ≈ 0.927, with D ≈ 0.429 and with B ≈ 0.339. With k = 2, the system takes A and C. The two chunks give two different time limits, so the model has to read carefully to see which case the question falls under, and should ask back if it is not clear.

```mermaid
%% alt: The RAG flow. Documents are split into chunks and embedded as vectors for storage. The question is embedded too, the system computes cosine with every chunk and takes the top k. Those chunks go into the prompt, and the model writes an answer that cites its sources.
flowchart TD
  T[Documents] --> C[Split into chunks<br>and embed] --> V[(Vector store)]
  Q[Question] --> E[Embed the<br>question] --> K[Take top k<br>by cosine]
  V --> K
  K ==> P[Put into the prompt] --> A([Answer that<br>cites sources])
```

## Measuring the retriever

An answer cannot be better than the documents retrieved. To measure this, build a set of test questions for which we know the right chunk. Recall@k is the share of questions whose right chunk is among the k chunks retrieved. On 20 simulated test questions, the right chunk comes first for 11 questions, is in the top 2 for 14, the top 3 for 16, the top 4 for 17 and the top 5 for 18. Recall@1 = 55%, recall@3 = 80%, recall@5 = 90%.

![The recall@k line rises from 55% at k = 1 to 70%, 80%, 85% and 90% at k = 5, flattening as it goes.](hinh/t20-recall-at-k.svg)

Taking more chunks makes a hit more likely, but the prompt gets longer and costs more, and the model may miss information in the middle of a long context. Besides cosine, many systems combine keyword search and a reranking model. Even so, RAG cannot fix documents that are wrong or out of date.

### Exercise T20-E1 · The cosine with chunk C

Calculate cos(q, C) and explain why C ranks below A.

<details>
<summary>Solution T20-E1</summary>

q · C = 0.63 + 0.01 + 0.18 = 0.82. |C| = √(0.49 + 0.01 + 0.36) ≈ 0.927. cos ≈ 0.82 / (0.954 × 0.927) ≈ 0.927. The third component of C is larger, so C points further away from q than A does. In real vectors, this might correspond to C being about “faulty items”, an idea the question does not mention.

</details>

### Exercise T20-E2 · Top 3 or top 5

Each chunk is 300 tokens long. The system receives 10,000 questions a day. The assumed input price is $3 per million tokens. Calculate the cost of the retrieved chunks alone with k = 3 and k = 5. In return, how much does recall rise?

<details>
<summary>Solution T20-E2</summary>

k = 5: 1,500 tokens per question, 15 million tokens a day, $45. k = 3: 900 tokens per question, 9 million tokens, $27. An extra $18 a day buys a rise in recall from 80% to 90%, or about 1,000 more questions a day with the right document in the prompt. Whether it is worth it depends on the cost of a wrong answer.

</details>

### Exercise T20-E3 · Cited correctly, still wrong

The bot answers “You can return the item within 15 days” and correctly cites a chunk of a document. But the policy changed to 30 days last month. Where is the error, and how should it be fixed?

<details>
<summary>Solution T20-E3</summary>

The retriever and the model both did their jobs correctly. The error is in the document store: the old version is still there, possibly next to the new one. The fix is to delete old versions or mark them as no longer in force, tag each chunk with its effective date, and include that date in the answer. Evaluating RAG means checking the document store too, not just the model.

</details>
