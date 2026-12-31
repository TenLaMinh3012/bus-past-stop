"""Build one sentence in the voice of a bus that skipped its stop."""

from pathlib import Path

# A bell draft was cut: trams and trains ring bells too. Only a bus
# wears its destination on its forehead, so the excuse turns on the
# bus obeying the sign written across its own face.
ADMISSION = "In my defence, I saw you waving at your stop"
EXCUSE = (
    'but my destination blind said "Not in service", and I have never '
    "once disobeyed my own forehead"
)


def build_entry() -> str:
    """Join the beats into a single sentence."""
    return f"{ADMISSION}, {EXCUSE}."


def main() -> None:
    entry = build_entry()
    assert entry, "entry must not be empty"
    assert len(entry) <= 280, f"entry is {len(entry)} chars, limit is 280"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end as a sentence"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
