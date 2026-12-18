This exercise brings the parts together into one file. Use the master image from Chapter 3 and the I2V shot from Chapter 4. Use the voice take and the 20-second music from Chapter 5. Reread the brief, then choose assets in order of priority: the cat's identity, the voice-over, the rhythm of motion. If you need to finish in one session, pick the first image that passes and try I2V once before you consider a second attempt. Watch the 15-second sample *(in the original workspace)*

### Shot list and timeline

1. **00:00–00:04.** Key image. Start the voice at 00:01 and hold the first second so the viewer has time to read the picture.
2. **00:04–00:06.** The gentle motion segment. Take the first two seconds if they fit the in and out points. The editor can move the shot to a calmer section after watching the whole clip.
3. **00:06–00:15.** Hold the last frame of the motion segment as the closing image. Finish the voice-over line according to the actual take. The music fades out over the last 1.5 seconds. Give the viewer a moment to breathe after the narration.

Hold the last frame so the cut to the still image follows the cat's state. In the sample shot, the cat's head lowers and tilts to the left at the end. If you cut back to the first image, the viewer will see the cat's head snap up at once. You can add a crossfade in the editor if you want to return to the first image on purpose. If the start of the I2V clip clearly changes the composition, use the still throughout and try a gentle pan/zoom in Kdenlive.

### Choose an editing route

**Edit by hand in Kdenlive.** Create a 1080×1920, 24 FPS project. Import the image, clip, voice and music. Place the picture segments on the video track according to the shot list, the voice on one audio track and the music on a second, and mute the motion clip's original audio if it has any. Place the voice line at second 1 and pull the music gain down until the speech is clear from start to end. Add fades and mark the end at second 15. Import the SRT, then fix the timestamps to match the actual take. Export H.264/AAC and reopen the file from the output folder to check it.

**Assemble with the FFmpeg template.** [assemble_teaser.py](lab/assemble_teaser.py) builds 15 seconds at 1080×1920 and 24 FPS, from a still image and an optional motion clip. The script centre-crops to fit vertical, brings the image and clip to the same size and FPS, holds the last frame with `tpad`, starts the voice at second 1, lowers the music by `--music-db` and adds fades. Make a new version when you change parameters. The mix has a limiter to control PCM peaks; measure the true peak again after AAC encoding. [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html)

Put the right files in the project's `source`, or change the paths below to match your actual output. The example assumes you chose one PNG, one motion MP4 of at least 2 seconds, one voice WAV of at most 12 seconds and one music WAV of at least 15 seconds. After choosing the assets, copy the valid versions under the example names. The voice or music file can use another extension if FFprobe can read it. Only change the paths so they point to files that exist.

~~~powershell
$projectFolder = Join-Path $PWD 'projects\buoi-chieu-ben-ao'
$assets = Join-Path $projectFolder 'source'
$deliver = Join-Path $projectFolder 'output'
$assemble = @{
    cover = Join-Path $assets 'cover-base.png'
    motion = Join-Path $assets 'motion-v1.mp4'
    voice = Join-Path $assets 'voice-v1.wav'
    music = Join-Path $assets 'music-normalized.wav'
    output = Join-Path $deliver 'teaser-v1.mp4'
}
python .\ai-media-agents-book\lab\assemble_teaser.py --cover $assemble.cover --motion $assemble.motion --voice $assemble.voice --music $assemble.music --output $assemble.output
~~~

Drop the `--motion $assemble.motion` pair to build a still-image version. Add `--music-db -18` to lower the music 4 dB more than the default. The script creates a clean MP4. Because the sample already has `teaser-v1.mp4`, choose the name `teaser-v2.mp4` if you rebuild in the same project. When you need burned-in subtitles, import the clean MP4 and the SRT into Kdenlive to adjust the font and position before exporting.

OmniVoice in the workspace comes with `p0.words.json`, produced by the alignment step. In this take, the first sentence starts at 0.28 seconds in the voice file. Placing the voice at second 1 gives a subtitle timestamp of 1.28 seconds. Whisper, run separately on the full export, recognized the sentence correctly but merged it into one segment from 0.00 to 4.98 seconds. The SRT uses the timestamps from the take and leaves a short reading gap after the last word. This is an example of why you check which source has timestamps that suit the purpose. The sample SRT *(in the original workspace)* · Word timestamps of the take *(in the original workspace)*

### Watch and check the real export

~~~powershell
$teaser = Join-Path $deliver 'teaser-v1.mp4'
ffprobe -v error -show_entries 'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate' -of json $teaser
ffmpeg -hide_banner -i $teaser -vn -af 'loudnorm=I=-18:TP=-1.5:LRA=7:print_format=json' -f null NUL
~~~

The script's output should have one H.264 1080×1920 video stream at 24 FPS, one AAC audio stream and a measured duration of around 15 seconds. Watch at 00:00, 00:04, 00:06 and just before the end. If the cat's colour changes when you cut to the still, choose a different timestamp or fix the shot. Listen to the phrase "nghe gió qua bờ cỏ" ("listening to the wind across the grassy bank") on a phone speaker to check that the final syllable is clear. If listeners have to read the SRT to understand it, lower the music under the line and try again. The −18 LUFS target here is an internal reference point. Reread the delivery specs when you work for a specific channel.

### Asset records and handover

The minimum package is `teaser-v1.mp4`, `teaser-vi.srt`, `cover-v1.png` and `manifest.json`. When the project must be reproducible, add the source files or a link to the internal catalogue for each asset, with a hash. Here is an example entry for the master image, so it can be cross-checked:

~~~json
{
  "id": "cover-v1",
  "kind": "generated_still",
  "file": "cover-v1.png",
  "model_key": "flux-klein",
  "seed": 7,
  "width": 576,
  "height": 1024,
  "prompt_ref": "image-brief.txt",
  "workflow_ref": "assets/images/JOB-ID/workflow.json",
  "review_notes": "Kiểm màu lông, bố cục dọc và dấu chữ phủ"
}
~~~

(The `review_notes` value means "Check fur colour, vertical composition and diacritics in the overlaid text".)

The workflow names in the template are illustrative. Use the exact names that AIVE writes out. When you use recorded footage, external music, reference images or a voice preset, record the source and the basis for using each component. For publication, read the terms of the specific weights and assets you use. Being able to run a model on your machine and having the right to use its output are two separate questions to check for each source. The sample's manifest *(in the original workspace)*
