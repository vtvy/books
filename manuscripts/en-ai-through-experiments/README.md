## Understanding AI through calculations you can do by hand

This book explains the main ideas of artificial intelligence with data sets small enough to work out on paper or in a spreadsheet. Each chapter has a question, a data set of a few rows, a way to calculate, and a question about the limits of the result. You will fit a straight line, let a machine “walk downhill” step by step, count the errors of a spam filter, guess the next word by counting, measure how similar two vectors are, and check whether a model is biased.

The second half of the book moves to an advanced level, up to how models such as ChatGPT and Claude are built and how agents work. You will work out by hand backpropagation, BPE tokenization, one attention layer, the parameter count of a transformer, scaling laws, the reward model behind RLHF, calibration, retrieval for RAG, the reliability of a chain of tool calls and the risk of prompt injection. These chapters come with charts so you can see the numbers.

The last four parts reach the current frontier of technology and theory: mixture of experts, quantization, long context, reasoning models, images and diffusion models, MCP and multi-agent systems. Then come the open questions: why large networks generalize, whether emergent abilities are real, what can be read inside a model, how long data and electricity will last, how to measure ability at the frontier, and how to oversee AI that is better than us. In these chapters the book says clearly which results have been checked and where the field has no answer yet. The final part looks at limits that have been proven or measured: the serial depth of transformers, the reversal curse, why hallucination cannot be removed completely, model collapse when learning from synthetic data, memorization and watermarks.

Real models are far larger, but they rest on the same ideas. The goal is not to write code. The goal is to read a claim about AI and ask the right questions: what data did the model learn from, which metric was it measured with, on which set, and who does it get wrong? The figures in the chapters are illustrative, chosen to be easy to calculate. Definitions and formulas are cited in each chapter.

The book has four capstones. [The first](11-lab-danh-gia-mo-hinh.md) evaluates a model that detects faulty invoices. [The second](23-lab-bot-ho-tro.md) evaluates a customer support bot that uses RAG and tools, from cost and error rate to how permissions are split. [The third](37-lab-doc-the-mo-hinh.md) reads a frontier model announcement and separates the claims that can be checked from those that cannot. [The fourth](42-lab-ban-do-gioi-han.md) draws a map of AI’s current limits: what has been proven, what has been measured, and what is still open. Every exercise has a solution placed after the problem. Work it out yourself before opening the solution.

## Where the book stops

The book tries to reach the limit of what had been checked by the end of 2026, and it stops there. Part XII collects the limits that have been proven or measured. Part XIII covers the areas moving fastest: AI in science, agents doing real work on computers, the faithfulness of chains of thought, scaling compute at test time, small models and distillation, robots and self-driving cars, and planning. [The fourth capstone](42-lab-ban-do-gioi-han.md) sorts every limit in the book into three boxes: proven under assumptions, measured in experiments, and still open.

Beyond the “still open” box lies research with no answer yet: why large networks generalize, what the next model will be able to do, what really happens inside a model, and how to oversee AI that is better than us. The book does not guess those answers. Ability numbers, like scores on evaluations, go stale quickly. The calculations do not: confidence intervals, base rates, compounding errors, penalty grading and Goodhart’s law remain the tools for reading the new numbers.

To check whether the book reaches the frontier, the table below maps the 12 main takeaways of [Stanford’s AI Index 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report) to chapters. The takeaways on the economy, policy, public opinion and education lie outside the book’s scope of technology and theory.

| AI Index 2025 takeaway | Chapters |
| --- | --- |
| 1. Scores on demanding benchmarks rise fast, including video and coding agents | T29, T35, T44 |
| 2. AI enters daily life: medical devices, self-driving cars | T43, T48 |
| 3. Record business investment and use | out of scope |
| 4. The U.S. leads in model count, China closes the gap | out of scope |
| 5. The responsible AI ecosystem evolves unevenly | T19, T22, T36, T39 |
| 6. Optimism about AI differs between countries | out of scope |
| 7. AI becomes more efficient and affordable, open models catch up | T25, T47 |
| 8. Governments step up regulation and investment | out of scope |
| 9. Computer science education expands | out of scope |
| 10. Training compute doubles every five months, the frontier tightens | T17, T34 |
| 11. AI earns Nobel Prizes and the Turing Award | T12, T13, T18, T43 |
| 12. Complex reasoning remains a challenge | T38, T49 |
