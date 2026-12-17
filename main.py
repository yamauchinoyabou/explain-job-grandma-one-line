"""One-line entry: explain your job to grandma."""

from pathlib import Path

LINE = (
    "Grandma, I'm a data analyst: I read millions of receipts so stores "
    "know you'll buy prune juice before you do."
)


def write_entry() -> None:
    for candidate in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
