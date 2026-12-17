"""Write the one-line excuse this entry is judged on."""

import os

LINE = (
    "I deleted the setup guide after a fresh clone proved it wasn't "
    "the code running on my machine \u2014 it was my uncommitted edits, "
    "a mystery env var, and one heroic cache \u2014 so \"works on my "
    "machine\" was the only line I could sign."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1-280 characters, not only whitespace.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 280
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
