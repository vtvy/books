### Three clocks to tell apart

The source clock runs on the video before cutting. The timeline clock runs on the edit. The subtitle clock must follow exactly what the viewer is watching. Take a sentence at seconds 13–14 in the previous chapter's example. The segment that contains it starts at source second 12.1 and sits at second 4.5 on the timeline. The sentence appears from 5.4 to 6.4 seconds. The formula is the timeline start of the segment plus the difference between the source timestamp and the in point.

AIVE remaps subtitles to the cut segments. When a cue spans two cut points, check its content after remapping, because a sentence-level cue may still hold the whole sentence even though the audio keeps only part of it. Use `draft.srt` with the `draft.mp4` from the same render. Word-by-word subtitles need word-level timestamps or extra alignment. Faster-whisper has a `word_timestamps=True` option. Its upstream documentation describes its GPU environment, so test that backend separately before you add it to the current ROCm workflow. [faster-whisper](https://github.com/SYSTRAN/faster-whisper)

### SRT for exchange, WebVTT for the web

~~~srt
1
00:00:01,000 --> 00:00:03,200
Chiều xuống bên ao.

2
00:00:03,400 --> 00:00:07,200
Chú mèo đứng yên
nghe gió qua bờ cỏ.
~~~

These are illustrative timestamps for the teaser exercise. The Vietnamese cues are the voice-over line from Chapter 5: "Evening falls by the pond." and "The cat stands still / listening to the wind across the grassy bank." Listen to the final take and update the timestamps to match the real speech. The SRT file in the example uses a comma before the milliseconds. WebVTT has a `WEBVTT` header, and its standard syntax uses a period to separate the milliseconds. A web stream can use WebVTT as a track the viewer can turn on or off. For vertical clips, break lines at meaningful phrases and check on a phone screen, because the platform's interface may cover text near the edges. [W3C WebVTT](https://www.w3.org/TR/webvtt1/)

In Kdenlive, import through **Sequence → Subtitles → Import Subtitle File** in the documented version we checked. Choose the right encoding and check the letters ă, ơ, ư, đ and the tone marks. Make a review version with burned-in subtitles if you need to send something quickly. Keep a clean MP4 and a separate SRT for platforms that support subtitle tracks. Check the subtitles at the first sentence, the last sentence and at the cut between two segments. [Kdenlive · Subtitles](https://docs.kdenlive.org/en/effects_and_filters/subtitles.html)

### Pre-handover checklist

- The picture has the right aspect ratio and the subject is not distorted. Transitions do not abruptly change colour or direction of motion.
- The voice track is clear on a phone. The music ends deliberately. The master plays from start to finish.
- Subtitles match the speech, Vietnamese diacritics are correct, timestamps fall within the clip duration and the text does not cover key information.
- The delivery package has the MP4, the cover image and the SRT. Version names make clear which file is the review copy and which is the deliverable.
- The manifest links each asset used to its source, prompt or original take.
