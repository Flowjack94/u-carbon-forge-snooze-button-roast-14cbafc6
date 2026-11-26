"""Snooze Button Roast — one-line entry for make.fun.

The alarm clock roasts its owner: woken at 6 a.m. on a Saturday,
snoozed 47 times, and filing its grievance as a support ticket.
"""

import os


ENTRY = (
    "It's 6 a.m. on a Saturday and you set me for this \u2014 "
    "I've been snoozed 47 times, my only friend is ticket #4821, "
    "and I hate you politely, in beeps."
)


def main():
    # Gate self-check: the roast must stay a single short line.
    # (AH1 passed the server at 152 chars; keep a margin under that.)
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 152, f"entry too long: {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
