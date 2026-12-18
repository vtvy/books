### Run the sample client first

Work from `P:\videos`. Use a separate Python for the lab to keep the AIVE libraries stable. The library install step can read from a prepared wheelhouse. If you use the offline version, put the SDK wheels and their dependencies in `wheelhouse`, then use `--no-index --find-links .\wheelhouse` when you install. The initialize and job-reading steps below run locally.

~~~powershell
python -m venv .\ai-media-agents-book\lab\.venv
$labPython = Join-Path $PWD 'ai-media-agents-book\lab\.venv\Scripts\python.exe'
& $labPython -m pip install -r .\ai-media-agents-book\lab\requirements.txt

.\ai-media-agents-book\lab\smoke.ps1 -JobId smoke-cua-minh
& $labPython .\ai-media-agents-book\lab\mcp_check.py smoke-cua-minh
~~~

If you already ran `smoke-cua-minh` in Chapter 2, reuse that ID and skip the job creation line. The expected output shows `MCP 2025-11-25` with a 6-second, 640×360, `24/1` source that has audio. The script checks initialize, tools, the resource, the prompt, reading one page of scenes and the error for the ID `..`. The file [mcp_check.py](lab/mcp_check.py) launches the server over stdin/stdout so you can see the whole call flow.

### Read the server structure

[mcp_server.py](lab/mcp_server.py) registers two tools. `media_job_overview` reads the basic specs and reports which kinds of data you can ask for. `media_job_rows` fetches scenes, transcript or plan in pages, with `offset` starting at 0, `limit` at most 20, and `next_offset` to fetch the next part. The results have Pydantic types and a `time_base` field. Declaring the output type explicitly lets the SDK publish a schema and return `structuredContent`.

~~~json
{"job_id": "phong-van-01", "artifact": "transcript", "offset": 0, "limit": 8}
~~~

Create the `phong-van-01` job as in Chapter 6 so the tool has a real transcript. Read the overview first to learn which data is available. The server restricts the allowed ID and file names, checks the resolved path, limits each input file to 2 MB and truncates each returned text field at 600 characters. If a large file exceeds the limit, make a shorter job for the lab or design an indexed store for long transcripts. The text in a transcript is source data. When you build an agent, state clearly which parts are the user's instructions and which parts are recognized speech.

### Run the editing agent with a local LLM

[edit_agent.py](lab/edit_agent.py) is a minimal host that comes with the book. Its client reads the specs and the first page of the transcript over MCP. If the job has scenes but no speech, the script uses the scenes page. The host takes up to eight candidates, keeps speech cues whole and passes them to `Run.cmd chat` so the LLM can choose an ID and give a reason. The host then looks up the timestamps by ID in the original list itself. This is an opening editing pass with limited data, suited to short clips.

Wait for GPU jobs to finish before you run it. You can start with the smoke job to see the connection, then try the `phong-van-01` job with a real transcript.

~~~powershell
.\Run.cmd start --model moe
& $labPython .\ai-media-agents-book\lab\edit_agent.py smoke-cua-minh --max-seconds 3
~~~

For smoke, a valid result has `artifact` set to `scenes`, a range of `0–3` seconds and `status` set to `needs_review`. In this exercise the agent only knows the scene boundaries. For an interview, open the source at the returned timestamp and listen to the whole sentence before you add the segment to the plan. The decision about which tools to read is written as rules in the host. The model makes the candidate choice. The code stops after the proposal so you can edit or discard it before rendering.

### Connect a host that supports stdio

In the MCP configuration of your local host, create an entry named `aive-book`. Set command and args as shown below. How this object is wrapped depends on the host.

~~~json
{
  "command": "P:/videos/ai-media-agents-book/lab/.venv/Scripts/python.exe",
  "args": ["P:/videos/ai-media-agents-book/lab/mcp_server.py"]
}
~~~

Reload the configuration as the host's guide describes. Call `media_job_overview` with `smoke-cua-minh`, then ask it to read `plan`. The result should state the times clearly, based on the 6-second source and two clips totalling 3 seconds. If the host runs in a container or WSL, replace the `P:/...` paths with the location the host process actually sees. If the tools do not appear, try the sample client first, check that the interpreter has the `mcp` package and read the server's stderr. A host session may publish only tools and have no interface for resources.

### Move from reading to orchestration

The lab provides a read-only MCP for jobs. To extend it, add task-specific tools such as `prepare_edit_proposal` or `render_approved_plan`. Build an adapter with bounded parameters and validate the schema before calling any command. One contract style for render takes a `job_id`, the hash of the approved plan and an encoder from the list `cpu`, `amd`. The adapter maps these to paths and a versioned output itself, calls `Run.cmd` with a fixed command, and returns the ID and status. Avoid free-form command parameters. For a long-running process, use separate submit and status steps. When you try the extension, check that resubmitting the same ID does not create a duplicate render.

**Exercise.** Add an interview job and read its overview and the first transcript page. Ask the agent to propose two openings and cite its evidence. Fix one timestamp by hand. Run the corrected plan through `Run.cmd`, then look at the difference in `draft.mp4`.
