## Understanding AI through calculations you can do by hand

This book explains the main ideas of artificial intelligence with data sets small enough to work out on paper or in a spreadsheet. Each chapter has a question, a data set of a few rows, a way to calculate, and a question about the limits of the result. You will fit a straight line, let a machine “walk downhill” step by step, count the errors of a spam filter, guess the next word by counting, measure how similar two vectors are, and check whether a model is biased.

The second half of the book moves to an advanced level, up to how models such as ChatGPT and Claude are built and how agents work. You will work out by hand backpropagation, BPE tokenization, one attention layer, the parameter count of a transformer, scaling laws, the reward model behind RLHF, calibration, retrieval for RAG, the reliability of a chain of tool calls and the risk of prompt injection. These chapters come with charts so you can see the numbers.

Real models are far larger, but they rest on the same ideas. The goal is not to write code. The goal is to read a claim about AI and ask the right questions: what data did the model learn from, which metric was it measured with, on which set, and who does it get wrong? The figures in the chapters are illustrative, chosen to be easy to calculate. Definitions and formulas are cited in each chapter.

The book has two capstones. [The first](11-lab-danh-gia-mo-hinh.md) evaluates a model that detects faulty invoices. [The second](23-lab-bot-ho-tro.md) evaluates a customer support bot that uses RAG and tools, from cost and error rate to how permissions are split. Every exercise has a solution placed after the problem. Work it out yourself before opening the solution.
