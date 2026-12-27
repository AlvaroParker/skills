#!/usr/bin/env python3
"""Join short, same-size screen recordings using Python 3, FFmpeg (libx264) and ffprobe.

Example: assemble.py demo.mp4 request.webm approve.webm result.webm

Supply trimmed, even-sized clips in story order. Capture audio is discarded.
Use a clean folder. Each matching .wav and UTF-8 .txt file is automatically
included as voice and one short caption, e.g. request.wav and request.txt.
Voice starts at the cut. The last frame holds if the voice runs longer.
Captions produce a matching SRT sidecar. Use a fresh output name.
"""

import argparse
import subprocess
from pathlib import Path


def duration_of(path, scene):
    try:
        return float(subprocess.check_output([
            "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
            "-of", "csv=p=0", str(path.absolute()),
        ]))
    except (subprocess.CalledProcessError, ValueError):
        raise SystemExit(f"Cannot measure scene {scene}. Check the clip and voice take.")


def timestamp(frame):
    seconds, ms = divmod(round(frame * 1000 / 30), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("output", type=Path)
    parser.add_argument("clips", nargs="+", type=Path)
    args = parser.parse_args()
    srt = args.output.with_suffix(".srt")
    if args.output.suffix.lower() != ".mp4" or args.output.exists() or srt.exists():
        parser.error("Choose an unused MP4 and SRT basename.")

    inputs, filters, streams, cues = [], [], [], []
    cursor = 0
    for i, clip in enumerate(args.clips):
        wav, txt = clip.with_suffix(".wav"), clip.with_suffix(".txt")
        video = len(inputs)
        inputs.append(clip)
        duration = duration_of(clip, i + 1)
        audio = "anullsrc=r=48000:cl=mono,"
        if wav.is_file():
            duration = max(duration, duration_of(wav, i + 1) + 0.25)
            audio = f"[{len(inputs)}:a]aresample=48000,apad,"
            inputs.append(wav)

        # One 30 fps frame spans exactly 1600 audio samples at 48 kHz.
        frames = max(1, round(duration * 30))
        filters.append(
            f"[{video}:v]setpts=PTS-STARTPTS,fps=30,setsar=1,"
            f"tpad=stop_mode=clone:stop=-1,trim=end_frame={frames}[v{i}]"
        )
        filters.append(f"{audio}atrim=end_sample={frames * 1600},asetpts=PTS-STARTPTS[a{i}]")
        streams.append(f"[v{i}][a{i}]")
        if txt.is_file():
            caption = txt.read_text(encoding="utf-8").strip()
            if not caption or "\n\n" in caption:
                parser.error(f"Expected one caption for clip {i + 1}.")
            timing = f"{timestamp(cursor)} --> {timestamp(cursor + frames)}"
            cues.append(f"{len(cues) + 1}\n{timing}\n{caption}\n\n")
        cursor += frames

    filters.append("".join(streams) + f"concat=n={len(streams)}:v=1:a=1[v][a]")
    subprocess.run([
        "ffmpeg", "-nostdin", "-v", "quiet", "-n", "-xerror",
        *(arg for path in inputs for arg in ("-i", str(path.absolute()))),
        "-filter_complex", ";".join(filters), "-map", "[v]", "-map", "[a]",
        "-map_metadata", "-1", "-map_chapters", "-1",
        "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-movflags", "+faststart", str(args.output.absolute()),
    ], check=True)
    if cues:
        with srt.open("x", encoding="utf-8") as output:
            output.writelines(cues)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError:
        raise SystemExit("Encoding failed. Check clip dimensions, codecs and output space.")
    except (OSError, UnicodeError):
        raise SystemExit("Check FFmpeg, ffprobe, file permissions and UTF-8 captions.")
