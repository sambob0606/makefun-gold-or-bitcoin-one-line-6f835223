import os
from pathlib import Path

ENTRY = "Gold: in one year, central-bank demand and smaller drawdowns beat Bitcoin's fixed supply; no yield hurts, but a crypto slide hurts more."


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > 140:
        raise ValueError("entry must fit in 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
