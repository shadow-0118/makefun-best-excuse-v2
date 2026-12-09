"""Write one competition line to entry.txt."""
from pathlib import Path

LINE = "My deadline missed me back: it got stuck in a Teams meeting that discovered another meeting."


def out_dir() -> Path:
    g = Path("/output")
    if g.is_dir():
        g.mkdir(parents=True, exist_ok=True)
        return g
    p = Path("output")
    p.mkdir(parents=True, exist_ok=True)
    return p


def main() -> None:
    (out_dir() / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

