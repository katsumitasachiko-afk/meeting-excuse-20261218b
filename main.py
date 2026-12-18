"""Write the validated meeting excuse to entry.txt."""

import os
import re
from pathlib import Path

ENTRY = (
    "The meeting was already underway when I noticed, but I spent twelve versions "
    "writing this excuse instead of walking in.\n"
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).expanduser()
    output_path = output_dir / "entry.txt"
    output_dir.mkdir(parents=True, exist_ok=True)

    words = ENTRY.split()
    assert 16 <= len(words) <= 20
    assert 113 <= len(ENTRY) <= 147
    assert len(ENTRY) - len(ENTRY.rstrip("\n")) == 1

    sentences = re.findall(r"[.!?](?=\s|$)", ENTRY.strip())
    assert len(sentences) == 1

    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
