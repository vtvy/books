### From one video to a series

Keep a preset folder per format. For example, a 15-second vertical needs a 9:16 frame, the voice starting at second 1 and a music fade at the end. An interview reply video plans two possible openings and requires names and figures to be verified. Update a preset when three real jobs show that a rule saves time. Keep a few representative jobs as regression tests for when you change a model or workflow.

An example handover folder might contain:

~~~text
prompt/
  brief.md
  image-brief.txt
review/
  review-v1.md
output/
  teaser-v1.mp4
  teaser-vi.srt
  cover-v1.png
  manifest.json
~~~

With many videos, a workflow can check the input files first, run ASR as one batch, then batch the LLM planning or group the ComfyUI generation. Order GPU modes by batch. Record the load time, the run time and the number of versions selected. When one area of work is slow, separate the cost of switching models, the cost of inference and the time the editor spends waiting, so you measure the right thing.

### Troubleshoot by symptom

- **A relative path reports a missing file even though the file exists.** Print the absolute path and call `Run.cmd` from the root. The launcher changes the directory internally.
- **The model is present but fails to load.** Verify the size, SHA-256 and workflow requirements. Run a small task to isolate the problem. A D: path may point to P: through a junction.
- **ComfyUI does not release a job, or the GPU is full.** Open the queue and wait for the current jobs. For video generation, try reducing the size before increasing the FPS or frame count. Keep vision review out of the generation batch.
- **The LLM picks a segment out of bounds or misquotes the speech.** Check the transcript and `plan-requests`. Rely on verified timestamps and fix by hand before rendering.
- **The SRT drifts after cutting.** Check that the subtitle file matches the right revision of the draft. Recalculate from the source-to-timeline mapping, then listen to the cues near the cut points.
- **An MCP tool appears but calls fail.** Look at `available`, check that the job is in `lab/jobs` and that the files are named correctly. Run `mcp_check.py` to isolate the transport connection.
- **An artifact is too large to read.** Split the source into short videos during preparation, or replace the server that reads whole JSON files with an indexed database for long-term deployment.
- **Kdenlive/Resolve does not take the timeline as expected.** Use the clean MP4, the separate SRT and `plan.json` to rebuild. Test timeline exchange on a small sample before you rely on it for delivery.

### A four-session roadmap

1. **Session 1 · CPU edit.** Run smoke, read the SHA and the plan, and change the cut ranges on your exercise job. The output is a 3-second draft you can explain using source timestamps.
2. **Session 2 · Asset creation.** Choose two images, one motion clip and two mixes. The output is a shot list and an approved asset set with source information.
3. **Session 3 · From transcript to subtitles.** Edit a segment from a clip you recorded yourself. The output is a draft, an SRT you have listened through and a plan that keeps sentences whole.
4. **Session 4 · Connection and handover.** Run MCP, let the agent read the job context, make one approved change and deliver the teaser with all its files.

When you finish, try handing the whole folder to someone else. If they can find the sources, rerun smoke, read the shot order and fix a timestamp without asking you, the workflow is documented well enough to reuse.
