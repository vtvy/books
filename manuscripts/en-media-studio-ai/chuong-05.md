Put voice, music and ambient sound on separate tracks. Each track does one job. The voice carries the message. The music sets the pace. A little ambient sound can make the picture more convincing. For the teaser, start with voice and music, and add a third layer only if it helps tell the story.

~~~powershell
$project = 'buoi-chieu-ben-ao'
.\Run.cmd music --project $project --prompt 'Quiet acoustic instrumental, sparse bamboo flute, soft plucked strings, slow evening mood, no vocals, gentle ending' --seconds 20 --seed 7
.\Run.cmd speech --project $project --text 'Chiều xuống bên ao. Chú mèo đứng yên nghe gió qua bờ cỏ.' --voice thai-son
~~~

(The voice-over line means "Evening falls by the pond. The cat stands still, listening to the wind across the grassy bank.")

ACE-Step 1.5 is the music model in the existing preset and uses the Turbo AIO checkpoint. `--lyrics` takes input lyrics, but this exercise uses an instrumental to leave room for the voice-over. Listen from start to end to catch sustained tones that sound like singing, harsh endings and passages where the music blurs consonants. OmniVoice is a TTS system, and `thai-son` is a workspace preset. When you use a real person's reference voice, add it to the project only if you have the appropriate rights, and keep the consent record with the asset records. If a Vietnamese sentence stumbles, try writing numbers as words, adding punctuation for pauses or splitting the sentence, then listen to each version again. [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5) · [ACE-Step in ComfyUI](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5) · [OmniVoice](https://github.com/k2-fsa/OmniVoice)

### Bring the audio to a common starting point

~~~powershell
$sourceMusic = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\music-base.flac'
$cleanMusic = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\music-normalized.wav'
.\Run.cmd enhance-audio --input $sourceMusic --output $cleanMusic
~~~

Copy the chosen music file to `music-base.flac` only if the output really is FLAC. If the source is WAV or MP3, use the real file name and extension. The workspace enhancement preset uses CPU DSP and two-pass loudness normalization targeting −18 LUFS and −1.5 dBTP, adds short fades and exports 48 kHz 24-bit PCM WAV. A per-track target is only a starting point. After mixing, measure the full export. LUFS measures perceived loudness by a standardized method, and dBTP is the estimated true peak. Very short integration windows, silence or a wide dynamic range can mean the readings need to be checked against your ears.

~~~powershell
ffmpeg -hide_banner -i $cleanMusic -af 'loudnorm=I=-18:TP=-1.5:LRA=7:print_format=json' -f null NUL
~~~

Read `input_i` and `input_tp` to see the input levels of the measurement. `loudnorm` can run a single pass as a probe. For deliberate two-pass normalization, take the measured values from the first pass to set up the second pass, or use the AIVE preset. If the voice gets lost in the music, lower the music track gain during speech. Bring the music back up gradually after the line. Start by trying a 10–15 dB reduction from the level at which the music sounds comfortable on its own, then adjust by ear. Check the true peak and clipping after export. [FFmpeg Filters · loudnorm](https://ffmpeg.org/ffmpeg-filters.html#loudnorm)

**Exercise.** Export two 15-second versions with the music at two levels. Have someone listen on a phone speaker and ask which lines they could hear. Choose the version by the clarity of the Vietnamese and the sense of pace, and record the settings you used.
