Open PowerShell in `P:\videos`. Every AIVE command in this book runs through `Run.cmd`. The launcher switches the internal working directory to `ai-video-editor`, so pass absolute paths for files and jobs. `Join-Path $PWD ...` builds a path from the root when you are in the right folder. Put each experiment in its own folder to keep the sources and make it easy to go back.

~~~powershell
Set-Location P:\videos
.\Run.cmd --help
.\Run.cmd doctor
.\Run.cmd projects
~~~

On 2 December 2026, `doctor` found FFmpeg, FFprobe, Kdenlive 26.08.3 and an AMD RX 9060 XT device with about 16 GB of VRAM. The probe found files for `9b`, `27b`, `moe`, Whisper ROCm, FLUX Klein, Wan, ACE-Step and other image models. At the time of the check, ComfyUI on 8189 was off. For a newly downloaded model, compare its size and SHA-256 with a trusted release before you try to load it. `doctor` checks that the files are present.

The root configuration is `workspace.toml`. The local ComfyUI port is 8189 and the LLM port is 8766. The stories workspace uses 8188 and 8765. To find out whether ComfyUI is ready to take jobs, check `.\Run.cmd comfy status`. If the service is running, open `http://127.0.0.1:8189/queue` to see the jobs before you use a command that may switch services. Keep stories in the GPU usage schedule as well. ComfyUI custom nodes are disabled in this workspace, so check the nodes and models of any workflow downloaded from the web before you use it.

`9b` is the starting point for trials. `moe` has a projector for image input and has its own measurements in the workspace notes. `27b` also has a projector file, but older measurements show that it loads and generates more slowly on this machine. Measure again for the specific task. For transcripts, the criterion can be keeping timestamps and the number of complete sentences. For vision, use three frames with details you already know. Quantization, context, VRAM and load time all affect the result. On a different machine, start with a small sample. [llama.cpp](https://github.com/ggml-org/llama.cpp)

### The built-in CPU smoke test

The smoke test generates a 640×360, 24 FPS, 6-second clip with a test tone. Two segments, `0.5–2.0` and `3.0–4.5`, make a 3-second edit. The script runs analyze, writes a manual plan, renders, exports and checks the two streams and the two timeline files. Use a new ID when you run it again.

~~~powershell
.\ai-media-agents-book\lab\smoke.ps1 -JobId smoke-cua-minh
~~~

Open `ai-media-agents-book\lab\jobs\smoke-cua-minh\draft.mp4` and look at the two cut points. This test isolates path, FFmpeg and schema errors before you bring in ASR, an LLM or an image generation model. In PowerShell 7, `Set-Content -Encoding utf8` writes UTF-8 that suits the AIVE loader. In Windows PowerShell 5.1, when you create JSON by hand, save it as UTF-8 without BOM in a text editor. The lab script uses a UTF-8 writer without BOM on its own.

### File layout for the running project

~~~powershell
.\Run.cmd projects
# Run the line below when the ID is not in the list yet.
.\Run.cmd project-new buoi-chieu-ben-ao --name 'Một buổi chiều bên ao'
~~~

A project has `source`, `assets`, `cache` and `output`. Keep the original videos, reference images and usage-rights notes in `source`. AIVE stores variants and per-job generation details in `assets`. Copy approved assets under easy-to-recognize names into a separate working folder. Put versioned deliverables in `output`. If you change the input/output overrides in `workspace.toml`, reread the manifest and logs before you apply the sample paths.
