import os
from pathlib import Path

LINE = "I renamed every variable to data2 because data was already taken, and one proven name is more maintainable than hundreds of untested ones."


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
