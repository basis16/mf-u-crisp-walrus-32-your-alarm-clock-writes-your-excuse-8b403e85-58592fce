"""Your Alarm Clock Writes Your Excuse Note: writes the line to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Dear boss, please excuse him: I rang at seven, he hit snooze nine "
    "times, and by then I'd been demoted from alarm clock to recurring suggestion."
)


def main(output_path: Path = Path("/output/entry.txt")) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
