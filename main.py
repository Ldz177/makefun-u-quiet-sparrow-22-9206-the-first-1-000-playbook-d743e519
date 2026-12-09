#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

Stdlib only. Deterministic: the same text on every run.
"""

import os

ENTRY = (
    "Day 1: your agent pulls 400 expired home listings in your city \u2014 "
    "owners who tried to sell and failed. Day 2: it writes each one a short "
    "text: \"Your listing expired. I have a buyer looking on your street "
    "\u2014 10 minutes this week?\" Days 3\u20135: it sends 400 texts from a "
    "$15 Twilio number, answers every reply, and books calls into a "
    "realtor's calendar. The realtor pays $100 per booked appointment, no "
    "sale needed. The funnel: 400 texts \u2192 60 replies \u2192 12 "
    "appointments \u2192 2 no-shows = 10 paid \u00d7 $100 = $1,000. Stripe "
    "takes $29; you keep $971. If only 7 appointments hold, you still make "
    "$700 and the realtor rebooks you for week two. First action today: "
    "pick one city, one realtor, ask for their calendar link. The $1,000 is "
    "the small money \u2014 the 400 owners who now know your name are the "
    "business."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Self-check: gate is 1-900 chars, UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 900, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is blank"
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
