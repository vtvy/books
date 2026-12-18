"""Assemble the book's 15-second vertical teaser with local FFmpeg."""

import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

SECONDS = 15
WIDTH, HEIGHT, FPS = 1080, 1920, 24


def probe(path: Path) -> dict:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        check=True, capture_output=True, text=True, encoding="utf-8",
    )
    return json.loads(result.stdout)


def require_media(path: Path, stream: str, minimum: float = 0) -> dict:
    info = probe(path)
    tracks = [track for track in info["streams"] if track["codec_type"] == stream]
    if not tracks:
        raise ValueError(f"{path.name} has no {stream} stream")
    if minimum and float(info["format"].get("duration", 0)) < minimum:
        raise ValueError(f"{path.name} must be at least {minimum} seconds long")
    return info


def build(args: argparse.Namespace) -> None:
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            raise ValueError(f"Install {tool} and put it on PATH")
    if not math.isfinite(args.music_db) or not -40 <= args.music_db <= 0:
        raise ValueError("--music-db must be between -40 and 0")
    cover, voice, music = (path.resolve(strict=True) for path in (args.cover, args.voice, args.music))
    motion = args.motion.resolve(strict=True) if args.motion else None
    output = args.output.resolve()
    if output.suffix.lower() != ".mp4" or output.exists():
        raise ValueError("Choose a new output path with the .mp4 suffix")
    if output in (cover, voice, music, motion):
        raise ValueError("Output path must differ from all inputs")

    require_media(cover, "video")
    voice_info = require_media(voice, "audio")
    voice_length = float(voice_info["format"]["duration"])
    if not 0 < voice_length <= 12:
        raise ValueError("Choose a voice take of at most 12 seconds")
    require_media(music, "audio", minimum=15)

    # Motion runs from 4 to 6 seconds, then holds the final used frame.
    inputs = ["-loop", "1", "-framerate", str(FPS), "-i", str(cover)]
    frame = (
        f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
        f"crop={WIDTH}:{HEIGHT},setsar=1,format=yuv420p"
    )
    if motion:
        require_media(motion, "video", minimum=2)
        inputs += ["-i", str(motion)]
        video = [
            f"[0:v]{frame},trim=duration=4,setpts=PTS-STARTPTS[intro]",
            (
                f"[1:v]fps={FPS},{frame},trim=duration=2,setpts=PTS-STARTPTS,"
                "tpad=stop_mode=clone:stop_duration=9[motion]"
            ),
            "[intro][motion]concat=n=2:v=1:a=0[v]",
        ]
        voice_index = 2
    else:
        video = [f"[0:v]{frame},trim=duration={SECONDS},setpts=PTS-STARTPTS[v]"]
        voice_index = 1

    inputs += ["-i", str(voice), "-i", str(music)]
    audio = [
        (
            f"[{voice_index}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"adelay=1000:all=1,apad,atrim=duration={SECONDS}[voice]"
        ),
        (
            f"[{voice_index + 1}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"atrim=duration={SECONDS},asetpts=PTS-STARTPTS,volume={args.music_db}dB,"
            "afade=t=in:st=0:d=0.5,afade=t=out:st=13.5:d=1.5[music]"
        ),
        (
            "[voice][music]amix=inputs=2:duration=first:normalize=0,"
            "alimiter=limit=0.84:level=false:latency=true[a]"
        ),
    ]
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="teaser-", dir=output.parent) as staging:
        temporary = Path(staging) / "draft.mp4"
        subprocess.run([
            "ffmpeg", "-nostdin", "-n", "-hide_banner", "-loglevel", "error", *inputs,
            "-filter_complex", ";".join(video + audio), "-map", "[v]", "-map", "[a]",
            "-t", str(SECONDS), "-r", str(FPS), "-c:v", "libx264", "-preset", "fast",
            "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(temporary),
        ], check=True)
        proof = require_media(temporary, "audio")
        picture = next(track for track in proof["streams"] if track["codec_type"] == "video")
        duration = float(proof["format"]["duration"])
        if abs(duration - SECONDS) > 0.10 or (picture["width"], picture["height"]) != (WIDTH, HEIGHT):
            raise ValueError("The rendered file failed the duration or resolution check")
        temporary.rename(output)
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cover", "voice", "music", "output"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    parser.add_argument("--motion", type=Path)
    parser.add_argument("--music-db", type=float, default=-14)
    try:
        build(parser.parse_args())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Error: {error}\n")
