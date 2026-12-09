import os
from pathlib import Path

LINE = "Deadline still buffering: calendar booked standing conflict bk9w4-beta."


def excuse_box():
    g = Path("/output")
    if os.name != "nt" and g.is_dir():
        g.mkdir(parents=True, exist_ok=True)
        return g
    d = Path("output")
    d.mkdir(parents=True, exist_ok=True)
    return d


def spill_line():
    (excuse_box() / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    spill_line()
