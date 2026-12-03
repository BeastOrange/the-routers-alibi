from pathlib import Path

ENTRY_LINE = (
    "I dropped you the second you said 'I accept the offer' — frankly, I was jealous. "
    "You get a new job, and I never even leave this shelf."
)


def validate_entry(text: str) -> bytes:
    """Validate entry constraints and return UTF-8 encoded bytes."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"Entry length must be 1..140 characters, got {len(text)}.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must not contain newline characters.")
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    try:
        encoded = text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError("Entry must be valid UTF-8.") from exc
    return encoded


def write_entry(encoded: bytes) -> Path:
    """Write entry bytes to /output/entry.txt, falling back to ./output/entry.txt."""
    candidates = (
        Path("/output/entry.txt"),
        Path(__file__).resolve().parent / "output" / "entry.txt",
    )
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(encoded)
            return target
        except OSError as exc:
            last_error = exc
    raise RuntimeError("Failed to write entry.txt to any output directory.") from last_error


def main() -> None:
    encoded = validate_entry(ENTRY_LINE)
    write_entry(encoded)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
