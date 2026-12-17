"""Write a one-line out-of-office reply from the cat in charge."""

from pathlib import Path

ENTRY = (
    "Auto-reply: my human's away until Monday and I am acting manager; "
    "urgent mail gets read after my 3 p.m. sunbeam and 17-hour nap, "
    "and the rest will be knocked off the desk in order of importance."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
