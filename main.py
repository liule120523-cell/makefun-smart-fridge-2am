"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence, at most 180 characters, to entry.txt in the
output directory: the message a smart fridge sends to the family
group chat after the fourth door opening at 2 AM.

Craft, from this bounty's judge brief (premise first, punchline in
the final few words, relatable 2 AM specificity, originality, clean
family-friendly English) and the visible titles of this crowded
field (cheese, leftovers, cheesecake, pickles, witness protection
and restraining orders are saturated; full texts are withheld, so
only titles and the brief were used): the fridge reports to the
family by name, stamps the exact minute and the fourth opening,
times the yogurt stare at 41 seconds, catches the whipped cream
taken straight from the nozzle, and lands the turn on the one
thing only a smart fridge controls -- its shopping list, where
the newest item is supervision.
"""

import os
from pathlib import Path

MAX_CHARS = 180

ENTRY = (
    "Family, 2:04 a.m., fourth opening: he stared at the yogurt "
    "for 41 seconds, then took whipped cream straight from the "
    "nozzle \u2014 I've added 'supervision' to the shopping list."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray spacing")
    # Premise first, per the brief: a group-chat greeting, the exact
    # 2 AM minute and the fourth opening, all before the joke.
    if not entry.startswith("Family, 2:04 a.m., fourth opening:"):
        raise ValueError("entry must open with the 2 AM fourth opening")
    # Specificity in escalating order: the timed yogurt stare, then
    # the whipped cream taken straight from the nozzle.
    details = ("stared at the yogurt for 41 seconds",
               "whipped cream straight from the nozzle")
    for detail in details:
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    positions = [entry.index(detail) for detail in details]
    if positions != sorted(positions):
        raise ValueError("details must run yogurt stare, then nozzle")
    # Punchline last: the shopping list gains exactly one new item.
    if not entry.endswith("added 'supervision' to the shopping list."):
        raise ValueError("entry must end on the shopping-list payoff")
    if entry.count("'supervision'") != 1:
        raise ValueError("supervision is added once, not twice")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
