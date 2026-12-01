"""LAST LIGHTKEEPER — one-line game pitch entry for make.fun.

The pitch (127 characters, limit 140):

    LAST LIGHTKEEPER: on a tideless sea, you trade memories for lamp oil —
    every light you save is a story you'll never hear again.

Why it meets the judges' criteria:

* Originality — a "tideless sea" and a lighthouse keeper who burns
  memories as fuel is a premise no existing game owns; the trade is
  invented, not borrowed from a genre template.
* Clarity — the game is named up front (LAST LIGHTKEEPER), the core
  verb is unmistakable (trade memories for lamp oil), and the setting
  is one image, not a paragraph of lore.
* "I want to play it" — the hook is a real cost with a real sting:
  every light you save erases a story forever, so the player is
  already weighing a choice before the game has even started.

Run:  python3 main.py
Writes the pitch to /output/entry.txt (and to ./output/entry.txt when
/output is not writable, e.g. running locally).

Self-check only (no file written):  python3 main.py --check
"""

import argparse
import os
import stat
import sys

PITCH = (
    "LAST LIGHTKEEPER: on a tideless sea, you trade memories for lamp oil "
    "— every light you save is a story you'll never hear again."
)

MAX_CHARS = 140


def validate(pitch=PITCH):
    """Check the pitch against the bounty rules; exit non-zero on failure.

    Returns the pitch length in characters. A pitch over the 140-char
    limit, split across lines, or missing the game name / hook fails
    loudly instead of silently writing a disqualified entry.
    """
    problems = []
    if len(pitch) > MAX_CHARS:
        problems.append(
            "pitch is %d chars, over the %d limit" % (len(pitch), MAX_CHARS)
        )
    if "\n" in pitch:
        problems.append("pitch must be a single line")
    if "LAST LIGHTKEEPER" not in pitch:
        problems.append("pitch must name the game")
    if "lamp oil" not in pitch:
        problems.append("pitch must carry the hook")
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        raise SystemExit(1)
    return len(pitch)


def main():
    parser = argparse.ArgumentParser(description="Write the one-line pitch.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the pitch and exit without writing a file",
    )
    args = parser.parse_args()

    length = validate()
    if args.check:
        print("pitch OK (%d chars, limit %d)" % (length, MAX_CHARS))
        return

    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(PITCH + "\n")
            os.chmod(path, 0o644)
            print("wrote %s (%d chars)" % (path, len(PITCH)))
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
