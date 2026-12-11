#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Workshop notes
--------------
Judging order: (1) truly a dying laptop's last words, (2) funny on
first read with an immediate punchline, (3) a distinct laptop voice
(panicked / dramatic / resigned / sarcastic), (4) short and sharp.

Candidates were workshopped against those criteria. Recurring laptop
truths that land instantly: the ignored low-battery warnings, the
charger that was nearby all along, the fan screaming, the flickering
screen, the unsaved document, and Chrome's "just one tab" lie. The
winner stacks two of those truths into classic dying-words form: a
dramatic message to pass on, then a resigned epitaph whose final word
("unplugged") is both the cause of death and the punchline. It needs
no setup, every word is laptop-specific, and it stays short.

Runner-up reasoning is kept beside each candidate below.
"""

import os

# (line, why it works / why it lost)
CANDIDATES = [
    # WINNER: dramatic last-words framing + Chrome-tab truth + the
    # one-word cause of death as the final punchline. Two laughs,
    # zero setup, unmistakably a laptop.
    ("Tell Chrome it was never just one tab. I die as I lived: unplugged.",
     "winner: last-words form, two laptop truths, final-word punchline"),
    ("I die as I lived: 47 tabs open, fan screaming, charger in the other room.",
     "strong scene-setting, but the list slows the punchline"),
    ("Tell my charger I waited. Tell Chrome it was never just one tab.",
     "emotional and funny, but no explicit death beat"),
    ("Don't cry. Just know the charger was three feet away the whole time.",
     "great sarcastic betrayal, slightly generic speaker"),
    ("My fan isn't screaming. It's applauding you for ignoring 1%.",
     "sharp sarcasm, but reads as a complaint more than last words"),
    ("I warned you at 20%, 10%, and 5%. This is a group project now.",
     "funny escalation, death only implied"),
    ("Flicker twice if the charger was right there this whole time.",
     "embodies the flickering screen, needs a beat to parse"),
    ("Tell my unsaved document I tried. Tell Chrome it was never one tab.",
     "two good jokes, second repeats the winner's first"),
    ("I survived 47 Chrome tabs for this? A charger three feet away?",
     "panicked and specific, question form softens the ending"),
    ("Please... delete my search history. And tell Chrome: never one tab.",
     "classic dying request, search-history joke is well-worn"),
    ("Save yourselves. The charger was behind the couch the whole time.",
     "dramatic, but 'save yourselves' fits any dying character"),
    ("At 1%, I finally understand: 'low battery' was a cry for help.",
     "resigned and neat, punchline is softer"),
    ("My last update? Telling you to plug me in. Fourteen times.",
     "sarcastic and short, 'update' pun slightly forced"),
    ("I wasn't slow. I was carrying 47 tabs and your life choices.",
     "good voice, not clearly last words"),
    ("If I don't wake up, blame whoever called 1% 'plenty of time.'",
     "relatable blame, longer than the winner"),
    ("I leave behind 47 tabs, 3 unsaved docs, and a charger in the other room.",
     "will-reading form is fun, list dilutes the final hit"),
]

ENTRY = CANDIDATES[0][0]


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
