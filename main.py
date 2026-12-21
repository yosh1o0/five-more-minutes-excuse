import os
from pathlib import Path

# Draft candidates considered, then revised once for timing and punch:
#   - Five more minutes, please, I was mid-dream saving the world and the villain wins if I wake up now.
#   - Five more minutes: my dreams are loading and the progress bar is at ninety-nine percent.
ENTRY = 'Five more minutes, please: I was mid-dream defusing a bomb with a spoon, and waking up now makes you legally responsible for the explosion.'


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
