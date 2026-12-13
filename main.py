"""Write a funniest one-line product review of being human.

Deterministic and standard-library only; no network access. The review is
written, followed by a single newline, to ``/output/entry.txt`` when that
location is writable, otherwise to ``./output/entry.txt``.
"""

from pathlib import Path

LINE = (
    "★★★☆☆ No tutorial, battery dies by 3pm, knees creak like haunted "
    "stairs, and the main quest is deciding what's for dinner every "
    "night forever."
)
MAX_CHARS = 180


def validate(line: str) -> None:
    """Enforce the bounty constraints before writing anything."""
    if not line or line != line.strip():
        raise ValueError("review must be non-empty without outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars; limit is {MAX_CHARS}")
    if not line.startswith(("★", "☆")):
        raise ValueError("review must include a star rating")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("review must be a single sentence ending in a period")


def write_entry(payload: bytes) -> Path:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for output_dir in (Path("/output"), Path("./output")):
        target = output_dir / "entry.txt"
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
        except OSError:
            continue
        # Byte-for-byte readback: what is on disk must equal the payload.
        if target.read_bytes() != payload:
            raise OSError(f"readback mismatch for {target}")
        return target
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    validate(LINE)
    write_entry((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
