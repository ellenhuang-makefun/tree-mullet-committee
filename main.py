"""Christmas tree complaint entry.

Writes one line to entry.txt in the output directory.
"""

import os
from pathlib import Path

# The scene is set first: the tree speaks on Christmas morning.
OPENING = "Christmas morning: "
# Then the decorations it has been holding up all night.
STAR = "star on my head, "
LIGHTS = "lights down my front, "
# A counted number of ornaments keeps the grievance specific.
ORNAMENTS = "47 ornaments facing the room "
# Everything faces the room, so the back gets nothing.
BACK = "and my back completely bare, "
# The last words carry the twist.
TWIST = "a mullet by committee."


def build_entry() -> str:
    """Assemble the single complaint line in speaking order."""
    parts = [OPENING, STAR, LIGHTS, ORNAMENTS, BACK, TWIST]
    return "".join(parts)


def check_entry(entry: str) -> None:
    """Hold the line to the gate: 1 to 200 characters, one line."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def output_dir() -> Path:
    """Use the harness output directory, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def write_entry(entry: str, directory: Path) -> Path:
    """Write the entry as UTF-8 bytes with no trailing newline."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    return target


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    write_entry(entry, output_dir())
    print(entry)


if __name__ == "__main__":
    main()
