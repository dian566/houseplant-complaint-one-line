#!/usr/bin/env python3
"""A thirsty houseplant texts its owner after a week without water.

Entry for the make.fun bounty "The Houseplant's Complaint, One Line":
one text message, one line, at most 20 words, from the plant to the owner.

Drafting notes (second pass, after reading the judge's brief in full):
- The judge rewards a dry complaint or a deadpan accusation, not a cute
  plea and not a pun everyone can see coming — so the plant does not beg
  for water, it indicts the owner.
- The twist is the owner's own bragging: the plant is introduced to guests
  as "low maintenance" while it is left to crisp. That is the accusation,
  and the quoted phrase is the strongest word group, so it closes the line.
- Recycled angles avoided on purpose: no photosynthesis, no drama queen,
  no "bare water me". The plant's character comes through in the leaves
  (crispy) and the soil (cracked) instead.
- 19 words, 113 characters, one line — inside the 20-word / 140-char gate.
"""

import os

MESSAGE = "Seven days, no water. My leaves are crispy, my soil's cracked, and you keep telling guests I'm 'low maintenance'."

# The bounty gate, checked here so a bad line fails loudly instead of
# silently ranking below every judged entry: 1-140 chars, at most 20 words,
# exactly one line, and not only white space.
MAX_CHARS = 140
MAX_WORDS = 20

# Local runs can point the output elsewhere; the sandbox run leaves this
# unset and the entry lands at /output/entry.txt as the harness expects.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(message):
    """Enforce the bounty gate on the line before it is written."""
    if not message.strip():
        raise ValueError("entry is empty or only white space")
    if "\n" in message.strip():
        raise ValueError("entry must be a single line")
    if len(message) > MAX_CHARS:
        raise ValueError(f"entry is {len(message)} chars, over the {MAX_CHARS} cap")
    words = message.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    return message


def main():
    """Validate the plant's message, then drop it into /output/entry.txt."""
    entry = validate(MESSAGE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(entry)


if __name__ == "__main__":
    main()
