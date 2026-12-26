#!/usr/bin/env python3
"""One Percent, One Last Line.

Writes a single dramatic final line from a smartphone clinging to
1 percent battery, as required by the bounty gate: UTF-8 text of
1 to 159 characters in /output/entry.txt.
"""

import os

# The line: a dimming phone, betrayed by its owner opening the
# camera at the worst possible moment, keeps its dignity with
# one last deadpan instruction. Punch word lands at the end.
LINE = (
    "I'm dimming at 1% and you opened the camera. "
    "Fine \u2014 smile. This is my funeral portrait."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"line length {len(text)} outside gate"
    assert text.isprintable()
    assert "\n" not in text, "exactly one line, no trailing newline"
    text.encode("utf-8")  # gate reads UTF-8; fail here, not there

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local run outside the sandbox: fall back beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
