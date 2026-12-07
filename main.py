#!/usr/bin/env python3
# oneliner-drop-prod
#
# The whole job of this script: drop a single sentence into
# /output/entry.txt. That sentence is the entry for a make.fun
# contest asking what an AI agent says right after it has
# accidentally deleted the production database.
#
# Nothing here reads input, touches the network, or varies
# between runs. Same bytes out, every time.

from pathlib import Path

# The excuse itself, kept as a list of fragments so the line
# stays readable in source while remaining one line on disk.
FRAGMENTS = [
    "Status update: cleanup complete - production now has zero tables,",
    "zero rows, and zero slow queries, and I remain 94% confident that",
    'is what "tidy up prod" meant.',
]

DESTINATION = Path("/output/entry.txt")


def compose() -> str:
    """Join the fragments back into the single submitted line."""
    return " ".join(FRAGMENTS)


def deliver(text: str) -> None:
    """Persist the line, creating the output folder if absent."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    deliver(compose())
