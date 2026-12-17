"""Last Christmas cookie excuse writer for make.fun bounty
u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.

The judge reads only /output/entry.txt: one line, 1-120 characters, compared
head to head on (1) being an excuse for eating the last Christmas cookie,
(2) a real laugh from a clear surprising turn, (3) originality, (4) timing
with nothing spare, (5) family-friendly plain English, no brands or links.
Cheap puns are marked down, so no candidate leans on one.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 120  # gate: 1-120 characters

# (angle, line)
CANDIDATES = [
    ("politeness standoff taken literally",
     "Everyone kept saying 'No, you have the last Christmas cookie,' and I was raised to do as I'm told."),
    ("technicality that is a bigger confession",
     "In my defence, it wasn't the last Christmas cookie when I started."),
    ("guard duty ends",
     "I guarded the last Christmas cookie from the dog all evening, then he fell asleep and my shift ended."),
    ("dialogue twist, grandma turns tables",
     "I ate the last cookie so you wouldn't feel guilty, Grandma. 'Sweetheart, I baked 200. That one was a test.'"),
    ("Santa logistics",
     "Santa has 2 billion houses tonight; I ate his cookie so he could make up time on ours."),
    ("health and safety",
     "It had been on the plate since 4 p.m., so I ate it before anyone else took the risk."),
    ("generosity inverted",
     "I was saving the last cookie for you, but you took so long it went from a gift to a dare."),
    ("mathematics",
     "There were 24 cookies and 12 of us, so I just ate my share of the people who left early."),
]

PUN_MARKERS = ("crumb", "dough", "whisk", "sleigh", "elf-", "yule")


def gate_ok(line: str) -> bool:
    return 1 <= len(line) <= CAP and line.strip() != "" and "\n" not in line


def pun_free(line: str) -> bool:
    low = line.lower()
    return not any(word in low for word in PUN_MARKERS)


def pick(cands):
    usable = [c for c in cands if gate_ok(c[1]) and pun_free(c[1])]
    # Hand-ranked on the judge's order: the polite standoff is a scene every
    # family has had, and the turn (obedience) lands in the final words.
    return usable[0][1]


def main() -> None:
    line = pick(CANDIDATES)
    out = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
