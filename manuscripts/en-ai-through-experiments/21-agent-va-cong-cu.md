A chatbot only writes text. An agent does work: it searches the web, reads files, runs code, calls APIs to book appointments or look up orders, then uses the results to decide its next step. Coding assistants, research assistants and many customer support bots today are agents. This chapter describes the agent loop, then works out why a long chain of steps breaks more easily and costs more than we might think. [AI agent, English Wikipedia](https://en.wikipedia.org/wiki/AI_agent)

## The tool-calling loop

The developer describes each tool by its name, what it does and its parameters, usually in JSON. For example, the tool look_up_order takes a parameter order_id, which is a string. When needed, the model does not run the tool itself, but writes out a call such as {"name": "look_up_order", "arguments": {"order_id": "A123"}}. The program around the model runs that call, gets the result and adds the result to the history. The model reads the whole history again, then calls another tool or answers. This interleaving of reasoning and acting was described by Yao et al. in 2022 under the name ReAct. [ReAct paper](https://arxiv.org/abs/2210.03629)

![Diagram of the agent loop. A goal from the user goes into the model. The model sends a JSON call to the program that runs the tool. The result comes back into the model’s history. When it has enough information, the model answers.](hinh/t21-vong-lap-agent.svg)

Anthropic advises starting with the simplest approach possible. A single model call with retrieval is often enough. A fixed workflow of a few chained steps is often easier to check than an agent that decides every step itself. A free-running agent should be used only when the number of steps really cannot be predicted. [Building effective agents, Anthropic](https://www.anthropic.com/research/building-effective-agents)

## Compounding errors and compounding tokens

If each step is right with probability p, independently of the others, then all n steps are right with probability pⁿ. With p = 0.95 and 10 steps, pⁿ ≈ 0.60. Each step sounds very good, but two runs in five fail somewhere. With p = 0.99, ten steps still succeed about 90% of the time. For an agent to do long tasks, each step must be very reliable, or the agent must be able to check results and try again.

![Three pⁿ curves by number of steps from 0 to 20. At 10 steps, p = 0.99 keeps 90%, p = 0.95 keeps 60%, p = 0.90 keeps 35%.](hinh/t21-chuoi-buoc.svg)

Costs compound too. Each round, the whole history is sent again, so each round is longer than the one before. An agent that starts with 2,000 tokens and adds 500 tokens of results each round has sent 42,500 input tokens in total after 10 rounds, more than six times the figure 2,000 + 10 × 500 = 7,000 that comes easily to mind.

### Exercise T21-E1 · Twenty steps

An agent needs 20 steps. Calculate the probability of finishing without an error with p = 0.99, 0.95 and 0.90.

<details>
<summary>Solution T21-E1</summary>

0.99²⁰ ≈ 0.82. 0.95²⁰ ≈ 0.36. 0.90²⁰ ≈ 0.12. Doubling the number of steps squares the probability of success. An agent that is right 90% of the time at each step almost certainly fails a 20-step task.

</details>

### Exercise T21-E2 · Check and retry

Each step is right with probability 0.90. The agent can detect every error and retries exactly once, independently of the first attempt. What is the probability that each step is right? What is the probability that all 10 steps are right?

<details>
<summary>Solution T21-E2</summary>

A step fails only when both attempts are wrong: 0.10 × 0.10 = 0.01. So each step is right with probability 0.99, and all 10 steps with 0.99¹⁰ ≈ 0.90, compared with 0.35 without retries. The assumption that it “detects every error” is very strong. In practice, checks such as running tests or comparing with the source data also let errors slip through sometimes.

</details>

### Exercise T21-E3 · Counting tokens

Check the figure of 42,500 tokens: round k, for k from 0 to 9, sends 2,000 + 500k tokens. If the history is trimmed to keep only the first 2,000 tokens and the results of the two most recent rounds, what is the total?

<details>
<summary>Solution T21-E3</summary>

Total = 10 × 2,000 + 500 × (0 + 1 + … + 9) = 20,000 + 500 × 45 = 42,500. When at most two results are kept: round 0 sends 2,000, round 1 sends 2,500, and rounds 2 to 9 each send 3,000. Total = 2,000 + 2,500 + 8 × 3,000 = 28,500 tokens, about a third less. In return, the agent may forget an old result that it needs.

</details>
