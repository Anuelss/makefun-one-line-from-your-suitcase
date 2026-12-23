"""Write one line spoken by a suitcase right after the trip."""

import os
from pathlib import Path

LINE = (
    "You sat on me to zip me shut, and a week later I am still by the door, "
    "holding your dirty socks and souvenirs you forgot you bought."
)


def main() -> None:
    # Keep the entry inside the published 1 to 160 character limit.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back so a bad write fails here instead of at grading.
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", repr(written)


if __name__ == "__main__":
    main()
