"""A sleepy plea to the alarm clock, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Five more minutes; my dreams are still buffering."
# - "Please, alarm, I was just promoted to CEO of my pillow."
# - "Snooze me gently - reality and I are on a break."
LINE = "Five more minutes, alarm - I just got promoted in my dream, and dream-me hasn't signed the paperwork yet."


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
