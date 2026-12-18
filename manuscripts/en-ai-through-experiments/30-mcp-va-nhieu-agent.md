T21 was about one agent with a few tools. At real scale, dozens of AI applications want to connect to hundreds of data sources and tools, and many tasks are so large that one agent cannot handle them. This chapter looks at two answers now in use: a common protocol for connecting agents to tools, and multi-agent systems that divide the work among themselves. [Model Context Protocol](https://modelcontextprotocol.io/introduction)

## A common protocol for tools

Model Context Protocol (MCP) is an open standard released by Anthropic at the end of 2024. Its introduction page compares MCP to a USB-C port for AI applications: an MCP server describes tools, data and prompt templates in a common format, and every application that supports MCP can use it. For example, an MCP server for a company's database can be used from Claude, from a coding assistant, or from an agent you write yourself.

The benefit is easy to calculate. With M applications and N tools, if each pair needs its own connector, then M × N connectors must be written. With a common protocol, each application implements one client and each tool writes one server, M + N in total. With 5 applications and 20 tools, that is 25 pieces instead of 100. The downside is that each extra MCP server you install adds one more source of text entering the agent's context, which means one more path for the prompt injection of T22. Install servers only from trusted sources and grant them the minimum permissions.

## Multi-agent systems

In a multi-agent system, a lead agent splits a large task into small parts and hands them to subagents that run in parallel. Each subagent has its own context, does its own searching and reading, then sends back a summary. Anthropic reported in 2025 that a research system with Claude Opus 4 as the lead agent and Claude Sonnet 4 subagents did 90.2% better than a single Claude Opus 4 agent on their internal research evaluation. According to the same report, agents use about 4 times as many tokens as ordinary chat, and multi-agent systems about 15 times as many. Token usage alone explained 80% of the difference in results on a web browsing benchmark. [Anthropic's post on multi-agent systems](https://www.anthropic.com/engineering/multi-agent-research-system)

![Diagram of a lead agent handing work to three subagents. Each subagent uses one MCP server: search, files and database.](hinh/t30-da-agent.svg)

Running in parallel does not make everything correspondingly faster. By Amdahl's law, if only a fraction f of the work can be split, then with k agents the maximum speedup is 1 / ((1 − f) + f / k). The planning and merging done by the lead agent still run one after another. Multi-agent systems suit tasks that can be split into many independent directions, such as broad searching. They suit tasks whose parts depend closely on each other less well, such as editing the same code file.

```mermaid
%% alt: One shared protocol. Three AI applications, Claude, a coding assistant and a home-made agent, all talk through MCP. On the other side, three MCP servers provide a database, files and search. Each side implements MCP only once.
flowchart LR
  A[Claude] --> M{{MCP}}
  B[Coding assistant] --> M
  C[Home-made agent] --> M
  M --> X[Server:<br>database]
  M --> Y[Server: files]
  M --> Z[Server: search]
```

### Exercise T30-E1 · Amdahl's law

70% of the work can be split among 5 subagents. Calculate the maximum speedup. What about with 50 subagents? What is the limit when the number of agents is very large?

<details>
<summary>Solution T30-E1</summary>

5 agents: 1 / (0.3 + 0.7 / 5) = 1 / 0.44 ≈ 2.27 times. 50 agents: 1 / (0.3 + 0.014) ≈ 3.18 times. When the number of agents is very large: 1 / 0.3 ≈ 3.33 times. The sequential 30% sets a ceiling on the speedup, no matter how many agents are added.

</details>

### Exercise T30-E2 · The cost of many agents

A question through ordinary chat costs 5,000 tokens. Using the ratios in the chapter, about how much do a single agent and a multi-agent system cost? At an assumed average price of $6 per million tokens, how much does each question cost? When is a multi-agent system worth using?

<details>
<summary>Solution T30-E2</summary>

Single agent: 20,000 tokens, about $0.12. Multi-agent: 75,000 tokens, about $0.45. Ordinary chat: $0.03. A multi-agent system is worth using only when the value of a better answer is much greater than a few dozen cents, for example a research report that replaces many hours of human work. For simple questions, it is wasteful.

</details>

### Exercise T30-E3 · Installing an MCP server

An employee wants to install an unknown MCP server found online, which promises to “read every email and reply automatically”. Give three questions that need answers before installing it.

<details>
<summary>Solution T30-E3</summary>

One: who wrote this server, and is its source code public and reviewed? The server runs with the user's permissions, so malicious code could read or send data. Two: what permissions does it need, and can it be limited to read-only? “Replying automatically” needs permission to send, which, according to T22, should be confirmed by a person. Three: the content of emails sent by strangers will go into the agent's context, so what stops prompt injection? If all three cannot be answered, do not install it.

</details>
