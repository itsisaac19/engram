#!/usr/bin/env python3
"""
CSC 3449 notes writer: transcript -> scribe notes in the class LaTeX template.

Called automatically by transcriber/transcribe.py when you finish
recording, or by hand to (re)generate a day's notes:

    python3 notes_writer.py transcripts/2026-09-29.txt [--model haiku]

Writes notes/<same date>.tex. If that file exists (earlier pass, or your own
edits), a headless Claude Code run merges the transcript into it instead of
starting over, keeping anything you typed by hand.
"""

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = HERE / "notes"
TEMPLATE = NOTES / "template.tex"
SCRIBE = "Isaac Tsai"
INSTRUCTOR = "Rodrigo Canaan"

# Filled with str.replace (not .format), so LaTeX braces are literal.
PROMPT = r"""These are CSC 349 scribe notes and MUST follow the class template at
<TEMPLATE> (read it first). Specifically:
- Use the template's preamble and \homework header macro verbatim, except:
  the term is "Fall 2026", the title line is "<Lecture topic>: <DATE>", and
  the Instructor and Scribe are "<INSTRUCTOR>" and "<SCRIBE>". If <TEX> does
  not use the template yet, convert it into the template keeping its content.
- Everything after "\homework" in the template is an EXAMPLE of style, not
  content: never copy the binary-search material into the notes.
- The body starts with \section{Announcements} (logistics, reminders, due
  dates, anything the instructor asks the class to do), then one \section per
  topic with \subsection's as needed.
- Problem definitions go in a \noindent\fbox{\parbox{\textwidth}{...}} box with
  {\bf Input:} and {\bf Goal:} lines, like the template's Search problem.
- Algorithms go in algorithm + algorithmic[1] environments using \INPUT,
  \OUTPUT, \If/\ElsIf/\Else/\For/\While/\Return; algorithm names in {\sc ...}.
- Formal statements use the theorem/lemma/claim/definition environments and
  \begin{proof}...\end{proof}; induction proofs use the template's
  {\bf Base Case:} / {\bf Inductive Hypothesis:} / {\bf Inductive Step:} style.
- Questions the instructor poses to the class go in {\em ...}.

Task: read <TEX>, then edit it so it contains well-organized notes covering
the full lecture transcript below.
- Organize by topic, not in transcript order if a different order is clearer.
  Use lists, tables, and math where they help.
- Write clean notes, not a transcript: drop filler, tangents, repetition, and
  false starts; fix obvious mis-hearings using context. The transcript may
  include a break or pauses; treat it as one lecture.
- <TEX> may already contain notes from an earlier pass plus figures, images,
  or notes typed in by hand. Keep all of that and fit the transcript around
  it; merge rather than duplicate.
- Keep the document compilable: balanced environments, valid preamble; add
  packages to the preamble if you need them.
- Edit ONLY <TEX>. Do not create other files. Reply with one short line
  summarizing what you wrote.

Full transcript:
<<<
<TRANSCRIPT>
>>>
"""


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%H:%M:%S}] {msg}", flush=True)


def long_date(d: dt.date) -> str:
    suffix = "th" if 11 <= d.day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
    return f"{d:%B} {d.day}{suffix}, {d.year}"


def new_notes() -> str:
    head = TEMPLATE.read_text().partition("\\homework\n")[0]
    head = (head.replace("Summer 2024", "Fall 2026")
                .replace("Theresa Migler", INSTRUCTOR)
                .replace("(your name)", SCRIBE))
    return head + "\\homework\n\n\\section{Announcements}\n\n\\end{document}\n"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("transcript", type=Path)
    p.add_argument("--model", default="sonnet", help="Claude model (default sonnet)")
    args = p.parse_args()

    transcript = args.transcript.resolve()
    date = dt.date.fromisoformat(transcript.stem)
    tex = NOTES / f"{transcript.stem}.tex"
    if not tex.exists():
        tex.write_text(new_notes())
        log(f"created {tex.relative_to(HERE)}")

    text = transcript.read_text()
    prompt = (PROMPT.replace("<TEMPLATE>", TEMPLATE.name)
                    .replace("<DATE>", long_date(date))
                    .replace("<INSTRUCTOR>", INSTRUCTOR)
                    .replace("<SCRIBE>", SCRIBE)
                    .replace("<TEX>", tex.name)
                    .replace("<TRANSCRIPT>", text))
    log(f"writing notes from {len(text.split())} words of transcript -> {tex.relative_to(HERE)}")
    proc = subprocess.run(
        ["claude", "-p", prompt,
         "--allowedTools", "Read", "Edit", "Write",
         "--permission-mode", "acceptEdits",
         "--model", args.model],
        cwd=NOTES, capture_output=True, text=True,
    )
    if proc.returncode != 0:
        sys.exit(f"claude failed: {proc.stderr.strip()[:500]}")
    log(proc.stdout.strip()[:400])


if __name__ == "__main__":
    main()
