"""Late Again: The One-Line Excuse Contest entry.

Writes exactly one excuse (at most 160 characters) to /output/entry.txt,
which is the file the competition gate and judge read.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my lift stopped at all nine floors for one neighbour, "
    "his soup, and a full knee update; by the lobby, I'd been promoted to staff."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 160


def write_excuse() -> Path:
    """Validate the line, then write it as the sole entry text."""
    if not 1 <= len(EXCUSE) <= MAX_CHARACTERS:
        raise ValueError(f"excuse must be 1-{MAX_CHARACTERS} characters")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("excuse must be one non-empty line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    path = write_excuse()
    print(path.read_text(encoding="utf-8"))
    print(f"characters: {len(EXCUSE)}")


if __name__ == "__main__":
    main()
