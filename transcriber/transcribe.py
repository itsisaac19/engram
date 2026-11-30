#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = [
#     "mlx-whisper",
#     "sounddevice",
#     "numpy",
# ]
# ///
"""
Lecture transcriber: mic -> local Whisper -> <class>/transcripts/YYYY-MM-DD.txt

Requires an Apple Silicon Mac (mlx-whisper). Works for any class folder in
this repo (<term>/<class>/), or under $ENGRAM_ROOT if set.

Ctrl+C pauses (e.g. for a break); Enter resumes, and a second Ctrl+C (or q + Enter) finishes. Pausing and
restarting on the same day appends to the same transcript.

When you finish, if the class folder has a notes_writer.py, it is run with the
transcript path so the class can turn it into notes however it likes.

Usage:
    transcribe.py                 # class = current directory
    transcribe.py CSC-3449        # class folder name (searched under <repo>/*/)
    transcribe.py --no-notes      # transcribe only; skip notes_writer.py
"""

import argparse
import os
import datetime as dt
import queue
import subprocess
import sys
import threading
import time
from pathlib import Path

import numpy as np
import sounddevice as sd

SAMPLE_RATE = 16_000  # Whisper expects 16 kHz mono
# Repo root = the folder containing transcriber/. Override with ENGRAM_ROOT.
ROOT = Path(os.environ.get("ENGRAM_ROOT", Path(__file__).resolve().parent.parent))


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%H:%M:%S}] {msg}", flush=True)


class Transcriber(threading.Thread):
    """Records mic audio, cuts it at pauses, and transcribes each chunk.

    The mic stream is opened once and never closed: closing and reopening a
    CoreAudio stream mid-process can deadlock, so pausing just drops audio.
    """

    def __init__(self, args, on_text):
        super().__init__(daemon=True)
        self.args = args
        self.on_text = on_text
        self.audio_q: queue.Queue[np.ndarray] = queue.Queue()
        self.paused = threading.Event()
        self.idle = threading.Event()  # set once a pause has flushed buffered audio

    def _callback(self, indata, frames, time_info, status):
        if status:
            log(f"audio: {status}")
        if not self.paused.is_set():
            self.audio_q.put(indata[:, 0].copy())

    def _transcribe(self, audio: np.ndarray) -> None:
        import mlx_whisper

        if np.sqrt(np.mean(audio**2)) < self.args.silence_rms:
            return  # silence; Whisper hallucinates "Thank you." on it
        result = mlx_whisper.transcribe(
            audio,
            path_or_hf_repo=self.args.whisper_model,
            language=self.args.language,
            condition_on_previous_text=False,
        )
        text = result["text"].strip()
        if text:
            self.on_text(text)

    def pause(self, timeout: float = 60) -> None:
        self.idle.clear()
        self.paused.set()
        self.idle.wait(timeout)

    def resume(self) -> None:
        self.paused.clear()

    def run(self):
        min_len = int(self.args.min_chunk * SAMPLE_RATE)
        max_len = int(self.args.max_chunk * SAMPLE_RATE)
        tail_len = int(0.4 * SAMPLE_RATE)
        buf = np.zeros(0, dtype=np.float32)

        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32",
            device=self.args.device,
            callback=self._callback,
        ):
            while True:
                try:
                    buf = np.concatenate([buf, self.audio_q.get(timeout=0.2)])
                except queue.Empty:
                    pass
                if self.paused.is_set():
                    # Flush what was said right before the pause, then idle.
                    while not self.audio_q.empty():
                        buf = np.concatenate([buf, self.audio_q.get()])
                    if len(buf) > SAMPLE_RATE // 2:
                        self._transcribe(buf)
                    buf = np.zeros(0, dtype=np.float32)
                    self.idle.set()
                    continue
                # Cut at a pause once we have enough audio, or force a cut at max length,
                # so words are rarely split across chunks.
                tail_quiet = (
                    len(buf) >= tail_len
                    and np.sqrt(np.mean(buf[-tail_len:] ** 2)) < self.args.silence_rms
                )
                if (len(buf) >= min_len and tail_quiet) or len(buf) >= max_len:
                    chunk, buf = buf, np.zeros(0, dtype=np.float32)
                    self._transcribe(chunk)


def find_class_dir(name: str | None) -> Path:
    if name is None:
        return Path.cwd()
    if Path(name).is_dir():
        return Path(name).resolve()
    matches = sorted(p for p in ROOT.glob(f"*/{name}") if p.is_dir())
    if len(matches) != 1:
        found = ", ".join(str(m) for m in matches) or "none"
        sys.exit(f"class folder '{name}' must match exactly one {ROOT}/*/{name} (found: {found})")
    return matches[0]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("course", nargs="?", help="class folder name or path (default: current directory)")
    p.add_argument("--no-notes", action="store_true", help="don't run the class's notes_writer.py at the end")
    p.add_argument("--whisper-model", default="mlx-community/whisper-large-v3-turbo")
    p.add_argument("--language", default="en")
    p.add_argument("--device", default=None, help="input device name/index (see --list-devices)")
    p.add_argument("--list-devices", action="store_true")
    p.add_argument("--min-chunk", type=float, default=4, help="min seconds of audio before cutting at a pause")
    p.add_argument("--max-chunk", type=float, default=15, help="force a cut after this many seconds")
    p.add_argument("--silence-rms", type=float, default=0.007, help="RMS below this counts as silence (raise if noise gets transcribed)")
    args = p.parse_args()

    if args.list_devices:
        print(sd.query_devices())
        return

    course = find_class_dir(args.course)
    transcript = course / "transcripts" / f"{dt.date.today():%Y-%m-%d}.txt"
    transcript.parent.mkdir(exist_ok=True)

    def on_text(text: str):
        log(f"heard: {text}")
        with transcript.open("a") as f:
            f.write(f"[{dt.datetime.now():%H:%M:%S}] {text}\n")

    log("loading whisper model...")
    import mlx_whisper  # noqa: F401  (warm import before the mic starts)

    transcriber = Transcriber(args, on_text)
    transcriber.start()
    while True:
        log(f"recording {course.name} -> {transcript.relative_to(course)}. Ctrl+C to pause.")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
        transcriber.pause()
        try:
            answer = input("\n⏸  paused. Enter = resume, q + Enter or Ctrl+C = finish: ")
        except (KeyboardInterrupt, EOFError):
            answer = "q"
        if answer.strip().lower().startswith("q"):
            break
        transcriber.resume()

    print()
    log(f"transcript saved: {transcript}")
    writer = course / "notes_writer.py"
    if writer.exists() and not args.no_notes and transcript.exists():
        log(f"running {writer.name}...")
        subprocess.run([sys.executable, str(writer), str(transcript)], cwd=course)
    log("done.")
    os._exit(0)  # skip interpreter teardown of the open mic stream (can hang in CoreAudio)


if __name__ == "__main__":
    main()
