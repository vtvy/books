MCP standardizes how a host connects to data sources and tools. The host is the application that manages the session and decides which data goes into the model's context. A client inside the host talks to a server. The server advertises its capabilities through the protocol. In this lab, the server reads metadata and transcripts from disk. AIVE and ComfyUI still do the rendering and generation. [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)

~~~text
Agent host / client thử nghiệm
        │  MCP qua stdio
        ▼
Server aive-book ── đọc metadata, scenes, transcript, plan
                              ▲
                        Run.cmd tạo job
                              │
                      AIVE / FFmpeg / AI local
~~~

(The diagram reads: agent host / test client, connected over MCP via stdio to the aive-book server, which reads metadata, scenes, transcript and plan; `Run.cmd` creates the jobs using AIVE, FFmpeg and local AI.)

- **Tools** suit operations with parameters, such as fetching eight transcript lines for a job. The host can call a tool within the conversation context. The schema helps check parameter names, types and ranges.
- **Resources** provide context by URI. The lab has `aive://book/guide` to describe timestamp units and formats.
- **Prompts** package reusable interaction templates. The lab publishes `review_opening`, which takes a job ID and suggests a procedure for checking the opening. A host that supports prompts can let the user choose this template explicitly. [MCP Prompts](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts)

Support for each capability depends on the client. The lab uses a compatible path that has run with Python SDK 1.30.0 and protocol version 2025-11-25. The upstream documentation also describes the SDK 2.x branch and protocol 2026-07-28. When you switch versions, follow the matching guide and rerun the connection test, the tool list and the schema checks. [MCP Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) · [MCP Resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources) · [Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/) · [SDK releases](https://github.com/modelcontextprotocol/python-sdk/releases)

### Choose the transport for the environment

Use `stdio` when the host and the server are on the same machine. The client launches the process and exchanges messages over stdin/stdout. Write logs to stderr so that stdout carries only the protocol stream. When one server serves several clients over the network, Streamable HTTP is a different route that needs its own authentication, access control and session recovery setup. This exercise keeps every job on the local disk. [MCP Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)

Check where the model runs. A local MCP server can still feed a transcript into a host that sends context to a remote service. The workspace procedure requires a local test client, or a host with a local model and local data processing. Keep returned text short, serve it in pages and return only the job ID when that is enough. Frames and large audio files go through internal paths or are viewed directly in a file browser, depending on the integration.
