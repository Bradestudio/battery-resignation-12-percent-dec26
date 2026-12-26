"""Battery excuse: one funny line, written to /output/entry.txt.

Genre inversion: the battery is not dying at 12 percent, it is
resigning. One specific scene (the owner stalking an ex's wedding
photos), second person, escalation from 88 percent burned to the
refused sequel, and the punchline word lands last.
"""

import os

LINE = (
    "I'm not dying at 12%, I'm resigning: you burned my first 88% "
    "stalking your ex's wedding photos, and I won't die for the sequel."
)


def main() -> None:
    # Gate self-check: 127 characters, one line, inside the 140 cap.
    assert len(LINE) == 127 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
