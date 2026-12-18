## A. Source trail by layer

- **Local commands and configuration.** Checked against the workspace README *(in the original workspace)*, the AIVE README *(in the original workspace)*, the media-services README *(in the original workspace)*, the course notes *(in the original workspace)*, the Run.cmd launcher *(in the original workspace)*, the CLI *(in the original workspace)*, the pipeline logic *(in the original workspace)* and workspace.toml *(in the original workspace)*. Where an older README example differs from the running code, the book uses the parameters from the current CLI and absolute paths through the launcher.
- **MCP.** The latest specification for direction, the lab's protocol version of the specification to understand the test results, and SDK v1 for the code. [Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) · [Specification 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25) · [SDK v1](https://py.sdk.modelcontextprotocol.io/v1/) · [Release history](https://github.com/modelcontextprotocol/python-sdk/releases).
- **Media generation.** API routes to understand the queue, and the model projects to define the supported scope. Sizes, FPS and presets on the machine come from AIVE. [ComfyUI Server API](https://docs.comfy.org/development/comfyui-server/comms_routes) · [FLUX.2 Klein](https://docs.comfy.org/tutorials/flux/flux-2-klein) · [Wan2.1](https://github.com/Wan-Video/Wan2.1) · [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5) · [OmniVoice](https://github.com/k2-fsa/OmniVoice).
- **ASR, processing and handover.** Official repositories or tool documentation for ASR, filters, probing and subtitles. [Whisper](https://github.com/openai/whisper) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html) · [FFprobe](https://ffmpeg.org/ffprobe.html) · [Kdenlive Subtitles](https://docs.kdenlive.org/en/effects_and_filters/subtitles.html) · [WebVTT](https://www.w3.org/TR/webvtt1/).

## B. Verification on P:\videos

- Ran `Run.cmd --help`, `doctor` and `projects` and checked the parameters against the source code. Old commands in the READMEs were changed to use the root launcher.
- Ran smoke with the ID `smoke-book-20261202`. The source clip is 6 seconds; the 3-second draft has audio and video. The files `timeline.mlt` and `timeline-fcp7.xml` were created.
- The MCP client ran with SDK 1.30.0. Checked the 2025-11-25 handshake, two tools, the resource, the prompt, the overview, scene paging and rejection of a malformed ID.
- The status of the media generation exercises and the teaser is recorded in the [sample run log](kiem-chung.md). Importing FCP7 XML into Resolve has not been tested.

## C. Quick glossary

- **ASR** recognizes speech and produces a timed transcript.
- **TTS** synthesizes a voice from text.
- **LLM** processes text for planning and explanation. A **VLM** also takes images or other visual data, depending on the model.
- **I2V and T2V** create motion from a reference image or from text.
- **FPS** is the number of frames per second. A 33-frame clip at 16 FPS lasts about 2.06 seconds.
- **Timebase** describes the unit system for time. The AIVE `start` and `end` fields in this book use source seconds, while an FFprobe stream time base can be a fraction measured in ticks.
- **Codec and container** are, respectively, how a track is encoded and the packaging format. An MP4 file can contain H.264 and AAC.
- **Provenance** is the record of an asset's origin and how it was made, from the model version or original video to the parameters and edits.
