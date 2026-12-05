#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes ONE original English poem about the last message never sent
to /output/entry.txt. Pure standard library, deterministic output,
no network, no randomness, no time access. The poem is a fixed string.
"""

import os

POEM = (
    "The cursor blinks where I stopped typing.\n"
    "2 a.m., and the room is only the blue\n"
    "of the screen, the words I wrote and unwrote:\n"
    "I'm sorry. I miss you. I never meant\u2014\n"
    "\n"
    "Delete, delete. The sentence folds back\n"
    "into itself, a letter with no address,\n"
    "a small boat I built and never launched,\n"
    "still sitting in the harbour of my thumb.\n"
    "\n"
    "You are asleep somewhere, or awake\n"
    "and wondering why the three dots vanished,\n"
    "why the silence arrived like a held breath\n"
    "and stayed, and stayed, and never broke.\n"
    "\n"
    "If I had pressed send, the night would have changed:\n"
    "one small light crossing the dark to you.\n"
    "Instead the words stay here, unsent, unspent,\n"
    "keeping their warmth in the pocket of the draft\u2014\n"
    "\n"
    "a message that lives because it never left,\n"
    "a door I open every night, and close."
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
