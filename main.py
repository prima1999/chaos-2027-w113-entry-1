from pathlib import Path

PARTS = [
    "By March 2027, ",
    "rent jumps 40%, ",
    "my boss pays ",
    "wages in gift cards, ",
    "and the ATM just smiles: ",
    "'Try again tomorrow.'",
]


def main() -> None:
    text = "".join(PARTS)
    root = Path("/output")
    folder = root if root.exists() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
