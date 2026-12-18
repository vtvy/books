In this exercise, a video model works best when each shot has only one action. The still image has already locked the colours, the cat and the composition. The motion prompt describes what should change, by how much, and what the camera does. "Reeds sway gently, the cat turns its head slowly, locked camera" lets you check each detail. When you ask for running, camera rotation, a lighting change and a scene cut all at once, it is hard to trace the cause when the image drifts.

~~~powershell
$project = 'buoi-chieu-ben-ao'
$base = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\cover-base.png'
.\Run.cmd video --project $project --input $base --prompt 'Locked camera. Reeds sway gently and the cat turns its head slowly. Keep the cat markings and framing.' --width 432 --height 768 --frames 33 --steps 20 --seed 7
~~~

With `--input`, the CLI selects the workspace's Wan Fun Inpaint 1.3B preset. Leave out the image to use the Wan2.1 T2V 1.3B preset. The upstream Wan documentation describes the model family, while the CLI and the local deployment determine the available sizes, checkpoints and parameters. The preset runs at 16 FPS with `4n+1` frames in the range 5–81. By the usual frame-counting convention for video at 16 FPS, 33 frames are about 2.0625 seconds and 81 frames are about 5.0625 seconds. Use FFprobe to check the container duration when you place the clip on the timeline. [Wan2.1 upstream](https://github.com/Wan-Video/Wan2.1) · [FFprobe](https://ffmpeg.org/ffprobe.html)

If a trial at 432×768 runs into problems, make a lighter sample at 288×512 and keep 33 frames. Track the model load time, the sampling time and the post-sampling processing. In the sample run, the 432×768 job took about 5 minutes 26 seconds, even though the 20-step sampling bar finished after about 63 seconds. Wait until the queue confirms completion and the file exists. Detail drops when you reduce the size and scale up, so you can use 288×512 to review the motion first. Check the first, middle and last frames and watch at normal speed. If the fur patch drifts during the shot, reduce the amount of motion and reuse the first image. If the motion still fails after two attempts, replace the shot with a still image and a pan/zoom from the editor.

### ComfyUI in a larger system

When you integrate ComfyUI yourself, prepare the workflow in API format and choose in advance which nodes may be changed, such as the text prompt, seed and file name. `POST /prompt` takes the graph, validates it and returns a `prompt_id` when it enters the queue. You can track it over WebSocket or query `/history/{prompt_id}`. Treat an output file as complete only after the history has a matching result and the file exists. On a timeout, check `/queue` and `/history` before you resubmit. In this workspace, call `Run.cmd video` so the job goes through the existing presets, GPU lock and output routing. Use your knowledge of the API to understand state, read logs and design adapters later. [ComfyUI Server API](https://docs.comfy.org/development/comfyui-server/comms_routes)

### Choose the method per shot

Use real footage when you must show a place, a product, a person or an exact action. Use T2V when the illustration is new and does not need to match a source image. Use I2V when you need to keep the structure of an approved image. Use a still-image animatic for storyboards, or when AI motion breaks consistency. For 15 seconds, one generated shot of about 2 seconds next to two still segments is enough to learn the workflow and reduces the number of generation runs.
