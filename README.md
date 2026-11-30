# engram

My college lecture notes, plus the tool I use to take them.

## Layout

```
engram/
├── transcriber/              # live lecture transcription (Apple Silicon Mac only)
└── 2026-fall/
    └── <COURSE>/
        ├── notes/            # lecture notes (Markdown / LaTeX / HTML)
        └── notes_writer.py   # optional: turns a transcript into notes
```

Only lecture notes are published here. Raw transcripts, assignments, and course materials stay local (see [`.gitignore`](.gitignore), which is an allowlist).

## Transcribe a lecture

```sh
transcriber/transcribe.py STAT-3210
```

Live transcript goes to `<course>/transcripts/YYYY-MM-DD.txt`. If the course has a `notes_writer.py`, it turns the transcript into notes when you stop. Full docs: [`transcriber/README.md`](transcriber/README.md).
