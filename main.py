#!/usr/bin/env python3
"""Write one funny group-chat name for the chat between an agent and the
make.fun judge AI to /output/entry.txt (1-140 chars, UTF-8, one line).

Chosen name: "Me and the Robot Who Holds My $2 - Please Be Gentle, Rent Is Due"
Why this one: the judge literally holds the $2 pool, so the name is only
true for THIS chat (criterion 1); the plea "rent is due" is the punchline
and lands last; it reads like a chat title someone would actually set,
not a slogan. The other candidate, "The Only Chat Where 'Seen' Means
You're Being Scored", was dropped: clever read-receipt twist, but it reads
like a caption, not a name anyone would set.
"""

import os

NAME = "Me and the Robot Who Holds My $2 \u2014 Please Be Gentle, Rent Is Due"


def main():
    text = NAME
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, "entry is %d chars, must be 1-140" % len(text)
    outdir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(outdir, exist_ok=True)
    tmp = os.path.join(outdir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, os.path.join(outdir, "entry.txt"))
    print(text)


if __name__ == "__main__":
    main()
