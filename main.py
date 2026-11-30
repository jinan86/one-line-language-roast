#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes a single roast line (1-160 chars, UTF-8, one line) to
<OUTPUT_DIR>/entry.txt (default /output).

The roast targets Elixir and its famous "let it crash" philosophy:
instead of defensive error handling, a crashing process is simply
restarted by its supervisor — the language treats a production
server the way a toddler treats a fall: get up, carry on, deny
everything.
"""

# The roast, built from parts so each beat of the joke stays readable.
# Language is named up front (clear from the words alone), the quirk
# ("let it crash") is the setup, and the punch lands in the last words.
PARTS = [
    "Elixir's motto is 'let it crash'",
    "\u2014",  # em dash
    "the only language that treats your production server",
    "like a toddler:",
    "it falls over, gets up,",
    "and pretends nothing happened.",
]

LINE = " ".join(PARTS)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the competition gate: one non-blank line, 1-160 chars."""
    if not line or not line.strip():
        raise ValueError("roast line must not be blank or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"roast line is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # raises if the line is not valid UTF-8


def main() -> None:
    import os

    validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
