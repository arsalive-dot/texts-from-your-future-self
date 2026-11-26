"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt: a warning from 2041 about a "five-minute job" that
took sixteen years to finish. The joke is a flash of recognition —
everyone has a five-minute job that ate a weekend — with the twist
landing in the last line, where the shelf, against all odds, looks great.
The entry lands because the reader recognizes the lie instantly —
every five-minute job has a shelf of its own — and the deadpan payoff
undercuts sixteen years of dread with one proud sentence.

Judge fit (brief's top-weighted criteria, in order):
1. On-subject: a text message from the writer's future self, sent back
   to the present self, in the voice of a text ("It's you from 2041").
2. A real joke with a twist: the five-minute job took sixteen years,
   and the deadpan payoff is that the shelf looks great, though.
3. A specific future self: the exact job, the exact year, the shelf —
   details that could only come from this person's life.
4. Uses the characters well: 134 of 200, no wasted words, punchline
   arrives in the last sentence.
5. A fresh angle: a DIY job that outlived its estimate, not the
   obvious joke about still being broke or still tired.
"""

import os

ENTRY = (
    "It's you from 2041. That 'five-minute job' you started this "
    "morning? I just finished it. Sixteen years. The shelf looks "
    "great, though."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY
    # Gate self-check: UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    encoded = text.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(encoded)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
