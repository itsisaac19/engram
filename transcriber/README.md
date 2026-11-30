# transcriber

Live, fully local lecture transcription: microphone → Whisper → a dated transcript in the course folder. Audio never leaves your machine.

## Requirements

- **macOS on Apple Silicon (M1 or newer).** It uses [`mlx-whisper`](https://github.com/ml-explore/mlx-examples/tree/main/whisper), which runs only on Apple's MLX framework. It will **not** work on Intel Macs, Linux, or Windows.
- [`uv`](https://docs.astral.sh/uv/) (`brew install uv`). The script declares its own dependencies inline, so there's no venv or `pip install` to manage.
- Microphone permission for your terminal app (System Settings → Privacy & Security → Microphone).
- *Optional, for auto-generated notes:* the [Claude Code](https://claude.com/claude-code) CLI (`claude`) on your `PATH`.

The first run downloads the Whisper model (`whisper-large-v3-turbo`, ~1.5 GB) to the Hugging Face cache.

## Usage

```sh
./transcribe.py STAT-3210          # by course folder name, from anywhere in the repo
./transcribe.py                    # use the current directory as the course
./transcribe.py CSC-3449 --no-notes
./transcribe.py --list-devices     # pick a mic, then pass --device <index|name>
```

| Key | Action |
| --- | --- |
| `Ctrl+C` | Pause (e.g. for a break) |
| `Enter` | Resume |
| `q` + `Enter`, or `Ctrl+C` again | Finish |

Restarting on the same day appends to the same file.

### Output

```
<term>/<COURSE>/transcripts/2026-11-30.txt
[10:02:14] Okay, so last time we talked about the Poisson distribution...
```

When you finish, if `<COURSE>/notes_writer.py` exists it runs with the transcript path. Each course decides how to turn a transcript into notes. For example, `2026-fall/STAT-3210/notes_writer.py` writes Markdown with LaTeX, and `2026-fall/CSC-3449/notes_writer.py` writes `.tex` from a template.

### Tuning

| Flag | Default | Notes |
| --- | --- | --- |
| `--silence-rms` | `0.007` | Lower picks up quieter speakers. Raise it if room noise turns into junk text. |
| `--min-chunk` / `--max-chunk` | `4` / `15` s | Audio is cut at pauses between these lengths. |
| `--whisper-model` | `mlx-community/whisper-large-v3-turbo` | Any MLX Whisper repo on Hugging Face. |
| `--language` | `en` | |

### Finding courses

`transcribe.py <NAME>` looks for exactly one `<repo>/*/<NAME>` folder. Set `ENGRAM_ROOT` to search somewhere else.

## Etiquette

Ask before recording a class, and follow your school's recording policy. Transcripts are git-ignored so they never get published.
