## Preface

A video editor can spend a whole session deciding which lines are worth keeping, tracking down timestamps, fixing subtitles and finding an image good enough for a thumbnail. AI helps at many points in that session. Whisper turns speech into text. A vision model describes representative frames. An LLM suggests an order for the cuts. ComfyUI generates images or motion. FFmpeg turns approved timestamps into a file you can watch. An agent can coordinate these tools and present the results so the editor can decide.

This book is for content creators, editors and people who build workflows for small teams. You need to know how to open PowerShell, change file paths and read JSON at a basic level. Python code appears from the MCP part onward, where a sample client runs without an LLM. If you mainly need to edit video, do Chapters 2, 6 and 7 first. If you need to build a system, run the CPU smoke test and then connect MCP in Chapters 9–10.

The running project is *An Afternoon by the Pond* (*Một buổi chiều bên ao*), a 15-second vertical teaser in Vietnamese. The final exercise uses a key image, a short motion clip, one voice-over line, background music and subtitles. A second practice track uses pre-recorded video to practise transcript-based editing. Each track ends with files you can open, check and hand over.

The book uses `P:\videos` as its concrete environment. Presets, models, frame counts and ports are recorded for this workspace. Public sources are used to check concepts and APIs. Actual run results are recorded separately in the verification appendix.

You can download the lab files from the links in the chapters. The AIVE examples need the Windows workspace described in the book. References to builds, assets and internal configuration note their location in the original workspace.
