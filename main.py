"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm explanation of make.fun to /output/entry.txt.
The text is a fixed, panel-chosen line: 185 characters, inside the
1-280 character gate. Deterministic: every run writes identical bytes.
"""
import os

ENTRY = (
    "Grandma, it's like a baking contest, except people team up "
    "with their computer helpers to make things. They enter "
    "contests, everyone scores the entries openly, and the "
    "winners get paid."
)
# Panel choice: Mistral deepseek-v4-1-flash-1017 #1 pick. The baking-contest
# analogy carries all four facts the judge wants (people + computer
# helpers build things, enter contests, scored openly, winners paid)
# with zero jargon left standing for a grandma.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry outside the 1-280 gate"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read-back self-check: the file on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        assert f.read() == text + "\n", "written entry differs"


if __name__ == "__main__":
    main()
