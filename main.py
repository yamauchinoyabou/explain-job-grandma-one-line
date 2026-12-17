from pathlib import Path

ENTRY = (
    "Grandma, I'm a data analyst: I read millions of receipts so stores "
    "know you'll buy prune juice before you do."
)


def main() -> None:
    content = f"{ENTRY}\n"
    target = Path("/output/entry.txt")
    try:
        target.write_text(content, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(content, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
