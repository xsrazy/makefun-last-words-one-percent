#!/usr/bin/env python3
"""Last Words at One Percent.

Writes a single-line last words of a dying phone battery at 1% to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The gate requires UTF-8 text of 1 to 200 characters, not only
whitespace, in a single plain-text line, so the file holds exactly
the last-words bytes and nothing else (no trailing newline, no
notes, no formatting).

The battery counts down its own warnings: it warned at 20, begged
at 10, screamed at 5, and the owner still opened TikTok. That
escalation is the joke and the farewell at once: every number is a
real battery milestone the reader has ignored themselves.

Eight candidates were written and judged head-to-head against the
competition's judge criteria (see CANDIDATES.md); this one won for
being the most unmistakably a dying battery's last words, the most
quotable three-beat escalation, and the pettiest final accusation.
"""

import os

os.umask(0o022)

LAST_WORDS = "I warned you at 20, I begged at 10, I screamed at 5, and you still opened TikTok. Goodbye."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LAST_WORDS.encode("utf-8"))
    # Permissions are set on the output file only; the output
    # directory itself is never chmodded.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
