import os

LINE = (
    "Needs improvement: waters me with leftover ice cubes, exiled me behind "
    "the curtain for 'focus time,' and called my three yellow leaves a Q3 "
    "rebrand — recommend a PIP, ideally with actual water."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
