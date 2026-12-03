#!/usr/bin/env python3
"""Write the one-line sales pitch entry for this make.fun competition."""

import os
from pathlib import Path

ENTRY = (
    "For $14, sir, this comb will part nothing perfectly every morning "
    "— and a bald man who grooms with that confidence doesn't look "
    "hairless, he looks like he chose it."
)
MAX_CHARS = 199


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "\t" in entry or "  " in entry:
        raise ValueError("entry must not contain tabs or double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    # A pitch, not just a joke: it must name the thing and carry a price.
    if "comb" not in entry.lower():
        raise ValueError("entry must name the comb being sold")
    if "$" not in entry:
        raise ValueError("entry must state a price")
    # Single sentence: exactly one terminal full stop, at the very end.
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in '.'")
    if any(mark in entry for mark in "!?"):
        raise ValueError("entry must not contain extra sentence terminators")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT", "").strip()
    if configured:
        path = Path(configured).expanduser()
        # A directory target means "put entry.txt in there".
        return path / "entry.txt" if path.is_dir() else path
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def write_entry(path: Path, payload: bytes) -> None:
    """Write via a sibling temp file so a partial write never truncates
    a previously good entry.txt, then verify the bytes on disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(payload)
    if tmp.read_bytes() != payload:
        tmp.unlink(missing_ok=True)
        raise IOError("temporary write verification failed")
    tmp.replace(path)


def main() -> int:
    validate(ENTRY)
    path = output_path()
    payload = (ENTRY + "\n").encode("utf-8")
    write_entry(path, payload)
    written = path.read_bytes()
    assert written == payload, "read-back mismatch"
    # The judge compares text, so also confirm it round-trips as UTF-8
    # to exactly the entry plus one trailing newline.
    assert written.decode("utf-8") == ENTRY + "\n", "decode mismatch"
    assert written.count(b"\n") == 1, "output must contain one newline"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
