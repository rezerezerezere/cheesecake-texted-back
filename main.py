"""The smart fridge reports to the family group chat at 2 AM."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 180


def run() -> None:
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line
    assert len(line) <= MAX_CHARS, f"line over {MAX_CHARS} chars"
    assert "2 AM" in line and "four times" in line and "cheesecake" in line
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    run()
