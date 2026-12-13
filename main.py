"""Fridge light at 3 a.m., 160 chars max. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "I saw you eat your sister's labelled tiramisu 'to check it hadn't "
    "gone off' — breakfast will blame the dog, and I'll keep your secret."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
