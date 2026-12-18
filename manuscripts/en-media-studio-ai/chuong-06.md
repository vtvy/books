### Choose your material and do a short run-through

Use a 30–90-second clip that you own, with Vietnamese speech. If you record a new one, say three sentences: an opening, one detail and a closing line. Leave a short pause between sentences so the cut points are easy to see. Copy the clip to the project as `source\quay-thu.mp4`. Choose a new job ID and build it step by step.

~~~powershell
$source = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\quay-thu.mp4'
$job = Join-Path $PWD 'ai-media-agents-book\lab\jobs\phong-van-01'
.\Run.cmd analyze $source --output $job
.\Run.cmd transcribe $job --language vi
~~~

Stop at any step that fails and read the log before you run the next one. `metadata.json` holds the specs and the SHA-256, `scenes.json` stores scene boundaries, `frames.json` points to the representative images, and `audio.wav` is 16 kHz mono audio when the source has sound. The scene detector may treat a flash or a fast pan as a scene change. Check important positions by opening the video and the two frames around the timestamp. The current analysis flow keeps at most 24 representative frames. An action that happens between frames can still be missing from the visual summary.

`transcribe` creates `transcript.json`, usually with an ASR file or log depending on the backend. Pick three phrases that must be right, such as place names, people's names and figures. Listen again around each timestamp. If background noise drowns the speech, use a cleaner recording or fix the transcript in the edited version. For clips with quiet speech, listen carefully to silent stretches to catch passages that the ASR filled in on its own. Whisper is a multilingual speech recognition system. How well its models handle Vietnamese must be tested on the specific voice, background music and microphone. [Whisper upstream](https://github.com/openai/whisper)

### Add visual context and make a plan

ROCm ASR switches the GPU service, so start the LLM after the transcript step. This exercise uses `moe` because it already has a projector in the workspace configuration. `describe` needs the server to be running. If the target is an interview with little visual change, you can skip `describe` and use the transcript. `plan` uses both when they are available.

~~~powershell
.\Run.cmd start --model moe
.\Run.cmd describe $job
.\Run.cmd plan $job --brief 'Chọn một đoạn kể chuyện trọn ý bằng tiếng Việt, giữ câu hoàn chỉnh, mở sớm bằng chi tiết đáng nhớ, tối đa 20 giây' --max-seconds 20
Get-Content -Raw (Join-Path $job 'plan.json')
~~~

(The Vietnamese brief asks the model to "choose one complete storytelling passage in Vietnamese, keep sentences whole, open early with a memorable detail, at most 20 seconds".)

The LLM receives timestamped text and frame descriptions split into small groups. For long passages, AIVE collects proposals per group and then checks them again against the set of valid ranges. `plan-requests` keeps the responses, and `plan-provenance.json` records the model, the brief and the sources used. If `plan` cannot find a reasonable long segment when it only has sparse frame timestamps, set the in/out points by hand from the video or add a source with a transcript. A picture-only source needs the editor to confirm both the action and the cutting rhythm.

Below is an example of the real AIVE schema, in source seconds. Copy these numbers only if they fall inside your video.

~~~json
{
  "title": "Đường xuống bờ ao",
  "clips": [
    {"start": 2.4, "end": 6.9, "reason": "Mở đề trọn câu"},
    {"start": 12.1, "end": 19.3, "reason": "Chi tiết và câu kết"}
  ]
}
~~~

(The title means "The path down to the pond bank"; the reasons are "Opening, complete sentence" and "Detail and closing line".)

The two segments total 11.7 seconds. The second segment starts at second 4.5 of the edit and takes its picture from second 12.1 of the source. Cutting tight against a consonant makes a sentence hard to understand even when the schema is valid. Add a short handle if the sentence and the total duration allow it. After editing by hand, add up the durations again. The `--max-seconds` limit is checked when the plan is made, while render checks the schema and the source bounds. When you work in a team, save the approved `plan.json` along with the reviewer and the date.

When testing the pipeline on the book's teaser, the model chose 0.00–4.98 seconds from the ASR segment. The word-aligned timestamps of the take showed that the last word ran to about 5.08 seconds after assembly. The out point was moved to 5.35 seconds before rendering. The exported file measured 5.375 seconds once the picture was quantized to frames at 24 FPS. Check the audio and subtitles again after changing a cut point. [Model-generated plan](lab/jobs/teaser-book-20261202/plan-model.json) · [Corrected plan](lab/jobs/teaser-book-20261202/plan.json) · The cut *(in the original workspace)*

### Render and hand over to the editor

~~~powershell
.\Run.cmd render $job
.\Run.cmd export $job
$draft = Join-Path $job 'draft.mp4'
ffprobe -v error -show_entries 'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate' -of json $draft
~~~

Render uses CPU x264 by default. To try AMF, output to a new name with `--encoder amd --output (Join-Path $job 'draft-amd-v1.mp4')`. Compare the quality of small text and hair detail, not just the speed. AMF speeds up H.264 encoding, but the speed of the whole pipeline depends on decoding, filters and the disk. When you render the same job again with a new MP4 name, `draft.srt` and the timeline in the job may be regenerated. Copy each version's package before you edit the plan, so each video stays paired with the right subtitles.

Use `draft.mp4` for immediate playback. According to the workspace documentation, `timeline.mlt` can be used as a library clip in Kdenlive. To adjust each cut point, open the source and rebuild from `plan.json`, or try the timeline exchange route on a short test. `timeline-fcp7.xml` is created in the CPU smoke test. Importing that file into Resolve still needs to be verified on this machine, especially relinking, frame rate and cut points.

**Exercise.** Compare two versions with the same total duration. One follows the model's selection. The other is your own rearrangement. Ask a viewer to sum up the message in one sentence, then note which segment helped them understand it better.
