"""Entry program: a wallet's Yelp review of its owner, for make.fun."""
from pathlib import Path

LINE = (
    "★★☆☆☆ At 2 a.m. he emptied me for a third dog coat — "
    "1.75 kg Lailaizi already wears Mili's old one — "
    "then asked why I never save."
)


def get_line():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("line must be 1-199 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
