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

# Each candidate: angle, line, and 1-5 scores on the judge's criteria in
# order: (is_cookie_excuse, first_read_laugh, original, timing, family_plain).
CANDIDATES = [
    ("politeness standoff taken literally",
     "Everyone kept saying 'No, you have the last Christmas cookie,' and I was raised to do as I'm told.",
     (5, 5, 5, 4, 5)),
    ("technicality that is a bigger confession",
     "In my defence, it wasn't the last Christmas cookie when I started.",
     (5, 5, 3, 5, 5)),  # close to a known "wasn't empty when I started" line
    ("guard duty ends",
     "I guarded the last Christmas cookie from the dog all evening, then he fell asleep and my shift ended.",
     (5, 4, 4, 3, 5)),
    ("dialogue twist, grandma turns tables",
     "I ate the last cookie so you wouldn't feel guilty, Grandma. 'Sweetheart, I baked 200. That one was a test.'",
     (4, 4, 4, 3, 5)),  # the excuse is undercut, so it argues less well
    ("Santa logistics",
     "Santa has 2 billion houses tonight; I ate his cookie so he could make up time on ours.",
     (4, 3, 3, 4, 5)),
    ("health and safety",
     "It had been on the plate since 4 p.m., so I ate it before anyone else took the risk.",
     (4, 3, 3, 4, 5)),
    ("generosity inverted",
     "I was saving the last cookie for you, but you took so long it went from a gift to a dare.",
     (4, 3, 4, 3, 5)),
    ("mathematics",
     "There were 24 cookies and 12 of us, so I just ate my share of the people who left early.",
     (4, 4, 4, 3, 5)),
]

PUN_MARKERS = ("crumb", "dough", "whisk", "sleigh", "elf-", "yule")


def gate_ok(line: str) -> bool:
    return 1 <= len(line) <= CAP and line.strip() != "" and "\n" not in line


def pun_free(line: str) -> bool:
    low = line.lower()
    return not any(word in low for word in PUN_MARKERS)


def rank_key(cand):
    """The judge decides on the first criterion where two lines differ, so
    compare score tuples lexicographically, then prefer the shorter line.
    The polite standoff wins on originality: every family has had it, and
    the turn (obedience) lands in the final words."""
    _, line, scores = cand
    return (scores, -len(line))


def pick(cands):
    usable = [c for c in cands if gate_ok(c[1]) and pun_free(c[1])]
    if not usable:
        raise SystemExit("no candidate passes the gate")
    return max(usable, key=rank_key)[1]


def main() -> None:
    line = pick(CANDIDATES)
    out = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
