#!/usr/bin/env python3
"""Explain a modern job to grandma in one sentence of at most 25 words.

Three original candidates drafted for this entry:

1. "Grandma, I'm a cybersecurity analyst: I check 400 office computers
   nightly for burglars, especially the one wearing a fake moustache."
   Rejected: the moustache is funny, but burglars inside computers may
   leave grandma unsure what is actually guarded.

2. "Grandma, I'm a telehealth nurse: I take your temperature through
   the television, then nag you to drink water like you taught me."
   Rejected: warm role reversal, but the television image slightly
   muddles how the visit really happens.

3. "Grandma, I'm a drone delivery pilot: I fly 30 lunches over
   traffic, apologising to pigeons who think I've stolen their sky."
   Chosen: the job is unmistakable, the number is concrete, lunches
   and traffic are kitchen-table plain, and the pigeons land the
   surprising twist in the final words.
"""

import os

LINE = (
    "Grandma, I'm a drone delivery pilot: I fly 30 lunches over "
    "traffic, apologising to pigeons who think I've stolen their sky."
)


def main() -> None:
    # Gate guard: one sentence, at most 25 words, 1 to 200 characters.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert 1 <= len(LINE) <= 200, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
