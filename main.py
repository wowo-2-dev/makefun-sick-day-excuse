"""The Funniest Sick-Day Excuse — make.fun bounty
Slug: u-zeroxfive-the-funniest-sick-day-excuse-37423a36
Prize: $2, winner takes all, deadline Sat 28 Nov 2026 00:10 WIB
Limit (live, verified 27 Nov 2026): one line, under 200 characters.
Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters.
Entry is 58 characters, one line.

Prints the entry text to stdout (and writes it to /output/entry.txt,
override with ENTRY_OUTPUT for local testing). Deterministic, no
network, no randomness, stdlib only, Python 3.12-compatible.
"""

import os
from pathlib import Path

TEXT = "My Wi-Fi caught a virus and now my bed won't let me leave."
# Winner pattern: short, concrete object (the Wi-Fi) + one absurd twist
# (it caught a virus, and the bed won't let me leave) + a deadpan
# sick-day voice. One line, no setup, the joke lands on the last
# word — "leave" — which is the refusal itself, not an explanation.
# Entry: 58 chars, 13 words, 1 line — fits the 1–200 gate with room.


def main() -> None:
    print(TEXT)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
