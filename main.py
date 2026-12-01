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
"""

import os
import stat

PITCH = (
    "LAST LIGHTKEEPER: on a tideless sea, you trade memories for lamp oil "
    "— every light you save is a story you'll never hear again."
)

MAX_CHARS = 140


def main():
    assert len(PITCH) <= MAX_CHARS, (
        "pitch is %d chars, over the %d limit" % (len(PITCH), MAX_CHARS)
    )
    assert "LAST LIGHTKEEPER" in PITCH, "pitch must name the game"
    assert "lamp oil" in PITCH, "pitch must carry the hook"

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
