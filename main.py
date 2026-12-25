"""Keep a Shop Open for Three Days: prepared guest book, <=1000 chars.

Three ORIGINAL shop concepts drafted in-session:
1. Lost-Property Counter at the night-bus terminus: sells nothing; it
   keeps one blue-handled umbrella, tag 17, behind the counter until
   Nora says otherwise. Her thirty years on the 14 and her small blue
   notebook become the continuity test itself: promise, check, release.
2. A bakery giving away day-old loaves at closing time. Warm, but the
   daily question collapses into "any bread left?" three times.
3. A clock shop that repairs departure boards. The timetable angle is
   neat, yet Nora would only watch other people leave.

Choice: #1. It is the sharpest because nothing can be sold, so the only
thing the shop can do is keep its word exactly -- and Nora, who logged
every stop for thirty years, is the one customer who will check. The
stamps chain BLUE -> EVENING -> GLASS (last letter = next first letter).
This is a fictional, prepared guest book written in-session; no outside
service was contacted and no real score, stamp or key is claimed.
"""

import os
import re

SHOP = "Lost-Property Counter"
STAMPS = ("BLUE", "EVENING", "GLASS")
ENTRY = (
    "Guest book, Lost-Property Counter, night-bus terminus.\n"
    "Day 1, stamp BLUE\n"
    'Nora said: "I drove the 14 thirty years; last run 2:40 a.m. '
    'Is the blue-handled umbrella, tag 17, here?"\n'
    'Shop answered: "Yes: tag 17, blue handle, behind the counter. '
    'We will keep it there until you say otherwise."\n'
    'Nora thought: In her small blue notebook, under years of stops, '
    'she wrote "Tag 17, kept."\n'
    "Day 2, stamp EVENING\n"
    'Nora said: "You said tag 17 stays behind the counter until I say '
    'otherwise. Has evening shift moved it?"\n'
    'Shop answered: "No: tag 17, blue handle, still behind the counter. '
    'You have not said otherwise."\n'
    'Nora thought: She underlined "kept" and asked for nothing.\n'
    "Day 3, stamp GLASS\n"
    'Nora said: "I say otherwise now. Put tag 17 in the window where '
    'the 14 stopped, so its owner sees it?"\n'
    'Shop answered: "Yes: tag 17, blue handle, in the window where the '
    '14 stopped, as you said otherwise."\n'
    'Nora thought: She wrote "Tag 17, in the window" and closed the '
    "notebook. Word kept; nothing was sold."
)


def check_limits() -> None:
    """Entry cap, three days, stamp chain, continuity, nothing sold."""
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY) + 1
    assert len(ENTRY) <= 990, len(ENTRY)
    # All three days present, each with said / answered / thought.
    for day in (1, 2, 3):
        assert f"Day {day}, stamp {STAMPS[day - 1]}" in ENTRY
    assert ENTRY.count("Nora said:") == 3
    assert ENTRY.count("Shop answered:") == 3
    assert ENTRY.count("Nora thought:") == 3
    # Stamp chain: first letter of a stamp = last letter of previous.
    for prev, nxt in zip(STAMPS, STAMPS[1:]):
        assert nxt[0] == prev[-1], (prev, nxt)
    # The only all-capitals words are the three stamps.
    caps = re.findall(r"\b[A-Z]{2,}\b", ENTRY)
    assert caps == list(STAMPS), caps
    # Continuity: Day 1 promise kept verbatim on Day 2, released Day 3.
    for anchor in (
        "I drove the 14 thirty years; last run 2:40 a.m.",
        "small blue notebook",
        "keep it there until you say otherwise",
        "still behind the counter. You have not said otherwise",
        "I say otherwise now",
        "in the window where the 14 stopped",
        "nothing was sold",
    ):
        assert anchor in ENTRY, anchor
    # Tag 17 / blue handle never change; the shop invents no new item.
    assert ENTRY.count("tag 17") + ENTRY.count("Tag 17") >= 6
    assert "http" not in ENTRY and "www." not in ENTRY
    # Days in order.
    order = [ENTRY.index(f"Day {d},") for d in (1, 2, 3)]
    assert order == sorted(order), order


def write_entry(text: str) -> str:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return "entry.txt"


def main() -> None:
    check_limits()
    print(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
