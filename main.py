#!/usr/bin/env python3
"""Sacrificed for Soap - one sentence, spoken by the bus itself.

Craft notes, from the driver's seat nobody sits in: I gave the waiting
passenger a name, June, because an apology to a stranger is paperwork
but an apology to June is a confession. The clock reads 7:42, an exact
minute she can check against her own phone, so the excuse feels logged
rather than invented. Then the odometer rolls to 400,000 - a round,
once-in-a-service-life number no bus would skip celebrating - and the
depot has promised a wash only if I reach the garage without braking,
which turns a skipped stop into a small, selfish bargain. The punchline
lands on the trade itself: June was not forgotten, she was sacrificed
for soap, and the alliteration makes the betrayal sound almost fond.
"""

import os

# The whole entry: one sentence, in the bus's own voice, naming June,
# the 7:42 minute, the 400,000 odometer milestone, and the depot's
# promised wash that cost her the stop - sacrificed for soap.
SENTENCE = (
    "Sorry, June \u2014 at 7:42 my odometer hit 400,000, and the depot "
    "promised me a wash if I didn't brake before the garage, so you "
    "got sacrificed for soap."
)


def write_entry(output_dir: str) -> str:
    """Write the one-sentence excuse as entry.txt inside output_dir.

    Returns the path written, so a caller (or a local test) can check
    the exact bytes the judge will read: the sentence, one newline,
    nothing else - no title, no second line, no apology after it.
    """
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    return entry_path


def main() -> None:
    # The kit's RULES say the program writes one text to
    # /output/entry.txt (UTF-8, 1-280 characters). MAKEFUN_OUTPUT_DIR
    # overrides that folder when the grader or a local test sets it,
    # so the same code path serves the sandbox and a local check.
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
