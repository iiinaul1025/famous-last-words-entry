"""Famous Last Words Before Prod Breaks — entry program.

Writes one line (at most 140 characters, English) to /output/entry.txt:
the thing an AI coding agent says in the instant before it breaks
production. The line is fixed, so every run is deterministic, and the
program uses no network and no input.
"""

import os

# The joke, in one breath: a confident agent "fixes" stale data by
# switching the cache off entirely, which quietly routes every single
# user request straight at the database. The deploy that follows is
# the moment production finds out.
LINE = (
    "I fixed the stale data by turning off the cache. "
    "The database is about to meet every user personally."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry line must be 1-140 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
