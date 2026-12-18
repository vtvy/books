These checks were run on 2 December 2026 at `P:\videos`, on an AMD Radeon RX 9060 XT 16 GB. The times below are a single run on this machine, taken from each job's records.

## Studio and CPU pipeline

- `Run.cmd --help`, `doctor` and `projects` ran successfully. `doctor` found FFmpeg/FFprobe, Kdenlive and the runtime/model files named in the book.
- The [CPU smoke test](lab/smoke.ps1) generated a 6-second, 640×360, 24 FPS source. AIVE cut two segments from a manual plan. The 3-second edit has both video and audio. Two timeline files were exported. The 3-second edit *(in the original workspace)* · [Manual plan](lab/jobs/smoke-book-20261202/plan.json)

## Generated assets and teaser

- FLUX.2 Klein 4B, 576×1024, seed 7, 4 steps. About 34 seconds according to the job record. The result has one orange cat, a watercolour scene and a light paper border. The border was kept for the sample. Image record *(in the original workspace)*
- Wan Fun Inpaint 1.3B, 432×768, seed 7, 33 frames, 20 steps. About 5 minutes 26 seconds according to the job record. FFprobe confirmed an H.264 MP4, 16 FPS, 2.0625 seconds. Inspecting three frames showed the cat's head lowering and tilting. The edit holds the last frame of the segment used, to avoid a jump in pose. Motion record *(in the original workspace)*
- ACE-Step 1.5 Turbo AIO generated a 20-second FLAC with seed 7 and 8 steps. About 20 seconds according to the job record. The enhance step exported a 48 kHz stereo WAV, 20 seconds long. Music record *(in the original workspace)*
- OmniVoice produced a Vietnamese WAV of about 4.24 seconds. The worker recorded 13 word timestamps with Whisper turbo ROCm. `Run.cmd transcribe --language vi` on the teaser recognized the correct words with different punctuation and merged them into one segment. Word timestamps *(in the original workspace)* · Teaser transcript *(in the original workspace)*
- The [assembly script](lab/assemble_teaser.py) ran the still-image branch, the motion branch and the teaser build with the exercise's real media. The deliverable is exactly 15 seconds, H.264 1080×1920 at 24 FPS, AAC 48 kHz stereo. FFmpeg decoded the whole file successfully. Loudness measured on the AAC version was −20.28 LUFS and −4.10 dBTP. These are the measurements of the sample mix. Teaser *(in the original workspace)* · SRT *(in the original workspace)* · Manifest *(in the original workspace)*

## MCP and agent

- The [test client](lab/mcp_check.py) connected to the [server](lab/mcp_server.py) over stdio with SDK 1.30.0. Checked protocol version 2025-11-25, two tools, the resource, the prompt, reading data with a schema and rejection of the ID `..`.
- The [local agent](lab/edit_agent.py) read the teaser transcript over MCP and used `Run.cmd chat` with `moe`. The agent proposed a 0–4.98-second candidate with the status `needs_review`. Based on the word timestamps in the take, the last word may run to about 5.08 seconds in the teaser. Extend the out point and listen again if you use this proposal. [Agent proposal](lab/jobs/teaser-book-20261202/agent-proposal.json)
- The branch without a transcript also ran. With the smoke source, the agent fetched the scenes over MCP and proposed 0–3 seconds within the input limit.
- The AIVE pipeline ran through `analyze → transcribe → describe → plan → render → export` on the teaser. The original 0–4.98-second plan was kept. The plan used for rendering sets the out point at 5.35 seconds to leave a handle after the speech. FFprobe read the cut as 5.375 seconds with H.264 and AAC. The auto-generated `draft.srt` keeps the ASR cue timestamps, while the delivered teaser SRT uses word-aligned timestamps. Vision *(in the original workspace)* · [Original plan](lab/jobs/teaser-book-20261202/plan-model.json) · [Corrected plan](lab/jobs/teaser-book-20261202/plan.json) · The cut *(in the original workspace)*

## Verification scope

- The deliverables were checked by probing, decoding and word timestamps. Music level on device speakers, voice quality for listeners and the rights to use the reference voice must be reviewed before publication.
- The FCP7 XML file was created. Importing it into DaVinci Resolve and relinking on this machine is still pending.
- Additional branches such as SDXL, RealVisXL, per-platform delivery and other MCP hosts are guidance based on the code and documentation cited in the book. This verification run focused on the branches needed for the teaser and the transcript-based cut.
