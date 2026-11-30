#!/usr/bin/env python3
"""
STAT 3210 notes writer: transcript -> Markdown lecture notes with LaTeX math.

Called automatically by transcriber/transcribe.py when you finish
recording, or by hand to (re)generate a day's notes:

    python3 notes_writer.py transcripts/2026-09-30.txt [--model haiku]

Writes one file per lecture to notes/<date>-<lecture-slug>.md,
matching the existing notes there. A file already written for that date (an
earlier pass, or your own edits) is updated in place instead of duplicated.
"""

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = HERE / "notes"
STYLE_EXAMPLE = NOTES / "2026-09-23-hypothesis-testing-for-mu.md"
EM_DASH = "—"

# Filled with str.replace (not .format), so LaTeX braces are literal.
PROMPT = r"""You are writing STAT 3210 lecture notes in Markdown from a spoken lecture
transcript. Work in the current directory (notes/).

Style: match <STYLE_EXAMPLE> (read it first). Specifically:
- Exactly ONE file for the whole lecture, even if it covers several topics,
  named <DATE>-<lecture-slug>.md (lowercase, hyphens, e.g.
  <DATE>-hypothesis-tests-z-and-t.md). The slug summarizes the whole lecture.
- The file starts with "# <Lecture title>" then "**Date:** <DATE>", then "## "
  sections in a sensible order. For a lecture with several distinct topics,
  group them under clear headings (e.g. "# Part 1: ..." separated by "---")
  rather than splitting into separate files.
- All math in LaTeX: inline $...$ and display $$ ... $$ blocks on their own
  lines. Use proper notation ($\bar{x}$, $\mu$, $\sigma_{\bar{x}}$, $H_0$, $p$-value,
  \frac, \sqrt, etc.). Show worked computations step by step with the numbers
  the instructor used.
- When the instructor is clearly drawing or pointing at a graph or picture,
  add a placeholder line like:
  > *[Sketch: normal curve for $\bar{x}$ with the area right of 35.38 shaded.]*
- Bold key terms and final answers. End the file with one combined
  "## Summary of Notation" or "## Key Takeaways" section when it helps.
- Put class logistics (due dates, exams, labs, reminders) in an
  "## Announcements" section at the top of the file.

Writing rules:
- NEVER use em dashes (the character "<EM_DASH>"), and do not fake them with
  "--" or " - " either. Use a comma, colon, parentheses, or a new sentence.
- Write clean notes, not a transcript: drop filler, side conversations,
  jokes, tangents, and false starts; fix obvious mis-hearings using context
  (statistics terms are often misheard). The transcript may contain junk
  lines from background noise; ignore them.
- Organize by topic, not transcript order, if that is clearer.

Existing files for <DATE> (update instead of duplicating; keep anything typed
in by hand, and merge rather than repeat; if there is more than one, merge them
all into the first one listed): <EXISTING>

Only create or edit <DATE>-*.md files in this directory. Reply with one short
line naming the file you wrote.

Full transcript:
<<<
<TRANSCRIPT>
>>>
"""

FIX_PROMPT = f"""These files contain em dashes ("{EM_DASH}"), which are not allowed: <FILES>
Rewrite each sentence that has one so it uses a comma, colon, parentheses, or
a new sentence instead (not "--" or " - "). Change nothing else. Reply with
one short line."""


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%H:%M:%S}] {msg}", flush=True)


def claude(prompt: str, model: str) -> None:
    proc = subprocess.run(
        ["claude", "-p", prompt,
         "--allowedTools", "Read", "Edit", "Write",
         "--permission-mode", "acceptEdits",
         "--model", model],
        cwd=NOTES, capture_output=True, text=True,
    )
    if proc.returncode != 0:
        sys.exit(f"claude failed: {proc.stderr.strip()[:500]}")
    log(proc.stdout.strip()[:400])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("transcript", type=Path)
    p.add_argument("--model", default="sonnet", help="Claude model (default sonnet)")
    args = p.parse_args()

    transcript = args.transcript.resolve()
    date = transcript.stem
    dt.date.fromisoformat(date)  # transcript must be named YYYY-MM-DD.txt
    NOTES.mkdir(exist_ok=True)

    existing = sorted(f.name for f in NOTES.glob(f"{date}-*.md"))
    text = transcript.read_text()
    prompt = (PROMPT.replace("<STYLE_EXAMPLE>", STYLE_EXAMPLE.name)
                    .replace("<EM_DASH>", EM_DASH)
                    .replace("<DATE>", date)
                    .replace("<EXISTING>", ", ".join(existing) or "(none yet)")
                    .replace("<TRANSCRIPT>", text))
    log(f"writing notes from {len(text.split())} words of transcript -> {NOTES.name}/{date}-*.md")
    claude(prompt, args.model)

    # Models slip em dashes in despite instructions; check and do one targeted fix pass.
    dashed = [f.name for f in NOTES.glob(f"{date}-*.md") if EM_DASH in f.read_text()]
    if dashed:
        log(f"em dashes found in {', '.join(dashed)}; fixing...")
        claude(FIX_PROMPT.replace("<FILES>", ", ".join(dashed)), args.model)
        still = [f.name for f in NOTES.glob(f"{date}-*.md") if EM_DASH in f.read_text()]
        if still:
            log(f"WARNING: em dashes remain in {', '.join(still)}")

    written = sorted(f.name for f in NOTES.glob(f"{date}-*.md"))
    if len(written) > 1:
        log(f"NOTE: {len(written)} files for {date} ({', '.join(written)}); "
            "merge or delete the extras so there is one per lecture")


if __name__ == "__main__":
    main()
