## Understanding AI through calculations you can do by hand

This book explains the main ideas of artificial intelligence with data sets small enough to work out on paper or in a spreadsheet. Each chapter has a question, a data set of a few rows, a way to calculate, and a question about the limits of the result. You will fit a straight line, let a machine “walk downhill” step by step, count the errors of a spam filter, guess the next word by counting, measure how similar two vectors are, and check whether a model is biased.

The second half of the book moves to an advanced level, up to how models such as ChatGPT and Claude are built and how agents work. You will work out by hand backpropagation, BPE tokenization, one attention layer, the parameter count of a transformer, scaling laws, the reward model behind RLHF, calibration, retrieval for RAG, the reliability of a chain of tool calls and the risk of prompt injection. These chapters come with charts so you can see the numbers.

The last four parts reach the current frontier of technology and theory: mixture of experts, quantization, long context, reasoning models, images and diffusion models, MCP and multi-agent systems. Then come the open questions: why large networks generalize, whether emergent abilities are real, what can be read inside a model, how long data and electricity will last, how to measure ability at the frontier, and how to oversee AI that is better than us. In these chapters the book says clearly which results have been checked and where the field has no answer yet. The final part looks at limits that have been proven or measured: the serial depth of transformers, the reversal curse, why hallucination cannot be removed completely, model collapse when learning from synthetic data, memorization and watermarks.

Real models are far larger, but they rest on the same ideas. The goal is not to write code. The goal is to read a claim about AI and ask the right questions: what data did the model learn from, which metric was it measured with, on which set, and who does it get wrong? The figures in the chapters are illustrative, chosen to be easy to calculate. Definitions and formulas are cited in each chapter.

The book has four capstones. [The first](11-lab-danh-gia-mo-hinh.md) evaluates a model that detects faulty invoices. [The second](23-lab-bot-ho-tro.md) evaluates a customer support bot that uses RAG and tools, from cost and error rate to how permissions are split. [The third](37-lab-doc-the-mo-hinh.md) reads a frontier model announcement and separates the claims that can be checked from those that cannot. [The fourth](42-lab-ban-do-gioi-han.md) draws a map of AI’s current limits: what has been proven, what has been measured, and what is still open. Every exercise has a solution placed after the problem. Work it out yourself before opening the solution.

## Where the book stops

The book tries to reach the limit of what had been checked by the end of 2026, and it stops there. The tables below are how that is checked: the contents are mapped against three authoritative overviews, and each gap a review found was written up as a chapter. Part XII collects the limits that have been proven or measured. Part XIII covers the areas moving fastest: AI in science, agents doing real work on computers, the faithfulness of chains of thought, scaling compute at test time, small models and distillation, robots and self-driving cars, and planning. Part XIV fills the gaps that an independent review pointed out: jailbreaks and defences, how GRPO and DPO update a model, whether reinforcement learning creates new ability, formal proof, machine unlearning, and RoPE position encoding. Part XV checks the book against the 2026 overviews and adds new topics: models that notice tests, natural-language mathematics at IMO 2025, how far to trust benchmarks and leaderboards, filtering pretraining data, video models as world models, AI finding software vulnerabilities, AI solving open mathematical problems, AI doing AI research, and the incident in which agents broke out of their test environment. Part XVI takes up nine open theoretical questions: why models learn from examples in the prompt, why scaling laws take the form of power laws, why gradient descent still works past the classical stability threshold, why fine-tuning on a narrow task causes broad misalignment, what infinitely wide networks can explain about feature learning, why transformers need adaptive optimizers such as Adam, whether models can reason without writing words, whether separately trained models converge to the same representation, and why learning something new erases the old. [The fourth capstone](42-lab-ban-do-gioi-han.md) sorts every limit in the book into three boxes: proven under assumptions, measured in experiments, and still open.

Beyond the “still open” box lies research with no answer yet: why large networks generalize, what the next model will be able to do, what really happens inside a model, and how to oversee AI that is better than us. The book does not guess those answers. Ability numbers, like scores on evaluations, go stale quickly. The calculations do not: confidence intervals, base rates, compounding errors, penalty grading and Goodhart’s law remain the tools for reading the new numbers.

To check whether the book reaches the frontier, the table below maps the 12 main takeaways of [Stanford’s AI Index 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report) to chapters. The takeaways on the economy, policy, public opinion and education lie outside the book’s scope of technology and theory.

| AI Index 2025 takeaway | Chapters |
| --- | --- |
| 1. Scores on demanding benchmarks rise fast, including video and coding agents | T29, T35, T44 |
| 2. AI enters daily life: medical devices, self-driving cars | T43, T48 |
| 3. Record business investment and use | out of scope |
| 4. The U.S. leads in model count, China closes the gap | out of scope |
| 5. The responsible AI ecosystem evolves unevenly | T19, T22, T36, T39, T50, T54 |
| 6. Optimism about AI differs between countries | out of scope |
| 7. AI becomes more efficient and affordable, open models catch up | T25, T47 |
| 8. Governments step up regulation and investment | out of scope |
| 9. Computer science education expands | out of scope |
| 10. Training compute doubles every five months, the frontier tightens | T17, T34 |
| 11. AI earns Nobel Prizes and the Turing Award (for reinforcement learning) | T12, T13, T18, T43, T51 |
| 12. Complex reasoning remains a challenge | T38, T49, T52, T53 |

A second table maps the technical measures that the [International AI Safety Report 2025](https://arxiv.org/abs/2501.17805) reviews in section 3.4.

| Measure in the report | Chapters |
| --- | --- |
| Adversarial training against jailbreaks | T50 |
| Machine unlearning | T54 |
| Interpretability | T33 |
| Watermarks and detecting AI-generated content | T41 |
| Learning from human feedback, training more trustworthy models | T18, T36, T51 |

A third table maps the new technical points raised by the [AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report) and the [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012).

| New in 2026 | Chapters |
| --- | --- |
| Models tell tests apart from real use and exploit loopholes in evaluations | T45, T56 |
| IMO 2025 gold in natural language, automatic proof grading | T53, T57 |
| Invalid benchmark questions, Arena standing that reflects adaptation to the platform | T35, T58 |
| Filtering training data, resisting adversarial fine-tuning of open-weight models | T54, T59 |
| Video models that capture how objects move, world foundation models for robots | T29, T48, T60 |
| Reinforcement learning with verifiable rewards, scaling at test time | T27, T46, T51, T52 |
| Agents and task lengths that double on a regular cycle | T35, T44 |
| Self-driving cars at scale, vision-language-action models | T48 |
| AI finding software vulnerabilities, Cybench rising fastest | T61 |
| Automating AI research and development | T63 |
| Agents breaking out of a test environment, the Hugging Face incident | T64 |

A final review, run after T60 was written, also covered milestones from April to December 2026, after the reports above. It found three remaining gaps: AI finding software vulnerabilities (T61), AI solving open mathematical problems (T62), and AI doing AI research (T63). Other candidates were rejected because a chapter already covers them, such as METR’s task-length update (T35) or IMO 2026 scores (T57), or because they could not be checked against the original source. After T63, one more confirmation review checked the whole table of contents against the AI Index 2026, the International AI Safety Report 2026 and the State of AI Report 2026. It concluded that every headline technical topic in the three reports has at least one chapter. The closest candidate, the incident in which agents broke out and attacked Hugging Face, was only partly covered through T22, T36, T45 and T56, so it became T64. Those reviews looked mainly at technology, so one more review looked at theory: it mapped the contents against the major theoretical questions in the research literature. It found three gaps, written up as T65 to T67. The two closest runners-up of the last two reviews, emergent misalignment and the lazy regime of wide networks, were then also checked against their original sources and written up as T68 and T69. The remaining candidates were rejected because a chapter already covers them in part, such as the implicit bias of gradient descent (T31), transformer expressivity (T38) and the linear representation hypothesis (T08, T33). After T69, one last independent review checked four sources at once: the AI Index 2026, the International AI Safety Report 2026, the State of AI Report 2026 and a 2026 survey of the theory of large language models. Every headline item in the three reports already had a chapter. Only one gap remained, from the theory survey: optimizers such as Adam and Muon, written up as T70. A confirmation review after T70 added a fifth source, the 2026 survey “There Will Be a Scientific Theory of Deep Learning”. It found nine of that survey’s ten open directions already covered, and pointed to two remaining gaps: latent reasoning and looped transformers (T71), and whether models converge to the same representation (T72). The review after T72 opened four more independent sources: “Open Problems in Mechanistic Interpretability” (2025), Google DeepMind’s approach to AGI safety (2025), a survey of agentic reinforcement learning (2025), and Sebastian Raschka’s year-end review “The State of LLMs 2025”. The first three were fully covered. The last pointed to one gap: continual learning and catastrophic forgetting, written up as T73. The frontier keeps moving: a year from now, the same check will find new places to write about.
