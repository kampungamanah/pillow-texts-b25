#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight - make.fun entry.

One short funny line, the 12 a.m. message from the thing you sleep on.
The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. The brief also wants the line to finish with a
period, in the voice of a pillow, with the twist landing on the last
beat.

Angle: the pillow as a clingy partner who secretly tracks your sleep
data. It knows the toss count, the cold-side flip count, and the exact
minute you gave up and searched the internet for help, all while lying
on the one thing that was supposed to fix it.

Ten drafts were written against the judge's order of priorities
(funny first, then pillow voice, then a fast twist with a clean last
beat, then freshness). The scorer below re-checks every draft against
those priorities plus the hard gate, and the winner is written out.
"""

import os
import re
import sys
import unicodedata

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

# Ten original drafts. Each one is a midnight text in a pillow's voice;
# they differ in which specific, pillow-only detail carries the joke.
CANDIDATES = [
    "12:00 a.m. you flipped me 14 times for my cold side, but sure, "
    "tell the couch pillow we're just friends.",
    "It's 12:04 a.m. and I've memorized your drool pattern, your "
    "3 a.m. snore, and still you keep checking your phone like I'm "
    "not right here.",
    "12:00 a.m.: 47 tosses, 2 drool puddles, 1 cold-side flip: I "
    "have the data, and you still won't commit to sleeping.",
    "12:00 a.m. I remember every dream you mumbled into me, "
    "including the one where you bought a memory-foam replacement.",
    "12:00 a.m. Stop punching me into shape, I'm already exactly "
    "your type: flat, damp, and emotionally dented.",
    "12:00 a.m. You drooled, snored, and stole my cold side, this "
    "is the most honest relationship you've had all year.",
    "12:00 a.m.: 38 flips tonight and you still call it tossing "
    "and turning like I'm not the one getting tossed.",
    "12:00 a.m.: 47 tosses, 14 flips to my cold side, and at 11:58 "
    "you Googled 'why can't I sleep' while lying on the answer.",
    "12:00 a.m.: after 14 flips and 2 drool puddles, stop punching "
    "me into shape: I'm flat, damp, and emotionally dented.",
    "12:00 a.m. We've been together 3 years, you drool on me "
    "nightly, and you still won't introduce me to the mattress.",
]

# Details only a pillow could report. A line that could sit on a
# greeting card scores nothing here.
PILLOW_ONLY = (
    "cold side",
    "drool",
    "flipped me",
    "flips",
    "punching me",
    "mumbled into me",
    "snore",
    "snored",
    "dented",
    "mattress",
    "couch pillow",
)

# The clingy-partner tell: the pillow talks like it has been keeping
# receipts on the relationship, in first person.
FIRST_PERSON = (" my ", " me", "I'm", "I've", "I ", "We've")

TIME_RE = re.compile(r"\d{1,2}:\d{2}")
NUMBER_RE = re.compile(r"\d+")


def gate_errors(text):
    """Return every hard-gate failure for one draft, or an empty list.

    The form guard is deliberately stricter than the published gate:
    a midnight text is one clean line, so control characters, tabs,
    stray leading or trailing space, and doubled spaces all fail
    here even if a lenient grader might have let them through. A
    draft that passes this guard passes the real gate by margin.
    """
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < 1:
        errors.append("entry is empty")
    if len(text) > MAX_CHARS:
        errors.append(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if not text.strip():
        errors.append("entry is only white space")
    if text != text.strip():
        errors.append("entry has leading or trailing white space")
    if "\n" in text or "\r" in text:
        errors.append("entry is more than one line")
    if "\t" in text:
        errors.append("entry contains a tab character")
    control = sorted({ch for ch in text if unicodedata.category(ch) == "Cc"})
    if control:
        errors.append(
            "entry contains control characters: "
            + ", ".join(f"U+{ord(ch):04X}" for ch in control)
        )
    if "  " in text:
        errors.append("entry contains doubled spaces")
    if not text.endswith("."):
        errors.append("entry does not finish with a period")
    elif text.endswith(".."):
        errors.append("entry finishes with more than one period")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not encodable as UTF-8")
    return errors


def score(text):
    """Score a draft the way the brief weighs a pair, in order.

    Funny cannot be counted directly, so the countable proxies for it
    are scored instead: a twist held to the final words, concrete
    midnight specifics a judge can check (clock times and counts),
    pillow-only detail, and a first-person pillow voice. Length earns
    nothing for its own sake, so a tight line beats a padded one.
    """
    points = 0
    lowered = text.lower()

    # The midnight frame: the text is stamped at 12 a.m.
    if "12:00" in text or "12:04" in text:
        points += 2

    # A second, earlier clock time makes the night feel witnessed
    # minute by minute rather than vaguely late.
    times = TIME_RE.findall(text)
    if len(times) >= 2:
        points += 3

    # Sleep-data receipts: two or more counted facts (tosses, flips,
    # puddles) read like a tracker the pillow kept on purpose.
    numbers = NUMBER_RE.findall(text)
    if len(numbers) >= 4:
        points += 4
    elif len(numbers) >= 3:
        points += 3
    elif len(numbers) >= 2:
        points += 2

    # Pillow-only detail, capped so a laundry list cannot win alone.
    hits = sum(1 for token in PILLOW_ONLY if token in lowered)
    points += min(hits, 3) * 2

    # First-person voice: the pillow is speaking, not being described.
    if any(marker in text for marker in FIRST_PERSON):
        points += 2

    # The twist must land on the last beat. A punch phrase in the
    # final five words, closed by the period, scores; a joke spent
    # in the middle of the line does not.
    tail = " ".join(text.rstrip(".").split()[-5:]).lower()
    punch_tails = (
        "lying on the answer",
        "emotionally dented",
        "just friends",
        "getting tossed",
        "to the mattress",
        "commit to sleeping",
    )
    if any(tail.endswith(punch) or punch in tail for punch in punch_tails):
        points += 4

    # A spent twist earns nothing: a punch phrase that already
    # appeared earlier in the line cannot land again at the end,
    # so the draft is marked down for giving the joke away early.
    head = " ".join(text.rstrip(".").split()[:-5]).lower()
    if any(punch in head for punch in punch_tails):
        points -= 2

    # A quoted search phrase is the sleepless tell no other
    # household object could report: the pillow heard the exact
    # words its person typed at 11:58, quote marks and all.
    if re.search(r"'[^']{3,}'", text):
        points += 2

    # A pun that only works because the speaker is the thing slept
    # on: lying, in both senses, on the answer to insomnia.
    if "lying on the answer" in lowered:
        points += 3

    # Tightness: the joke should arrive quickly and stop. Lines in
    # the 105-125 band keep every specific and waste no beat.
    if 105 <= len(text) <= 125:
        points += 2
    elif len(text) > 132:
        points -= 2

    return points


def pick_winner(candidates):
    """Validate every draft, then return the highest-scoring one."""
    scored = []
    for index, text in enumerate(candidates):
        errors = gate_errors(text)
        if errors:
            raise ValueError(f"draft {index + 1} fails the gate: {errors}")
        scored.append((score(text), -len(text.encode("utf-8")), text))
    if not scored:
        raise ValueError("no candidates to pick from")
    # Highest score wins; on a tie the smaller text wins, matching
    # the leaderboard's own tie-break of fewer bytes first.
    scored.sort(reverse=True)
    return scored[0][2], scored


def main():
    winner, scored = pick_winner(CANDIDATES)

    errors = gate_errors(winner)
    if errors:
        print(f"self-check failed: {errors}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(winner)

    # Read the file back and verify the exact bytes a grader will
    # read: identical to the winner's UTF-8 encoding, with no byte
    # order mark, no trailing newline, and the gate re-run on the
    # decoded text. Byte identity is checked before decoding so a
    # silent encoding drift cannot hide behind a matching string.
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    if raw != winner.encode("utf-8"):
        print("self-check failed: written bytes differ", file=sys.stderr)
        return 1
    if raw.startswith(b"\xef\xbb\xbf"):
        print("self-check failed: written bytes carry a BOM", file=sys.stderr)
        return 1
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        print("self-check failed: trailing newline written", file=sys.stderr)
        return 1
    written = raw.decode("utf-8")
    if written != winner:
        print("self-check failed: written text differs", file=sys.stderr)
        return 1
    if gate_errors(written):
        print("self-check failed: written text fails gate", file=sys.stderr)
        return 1

    print(f"drafts considered: {len(CANDIDATES)}")
    for points, _neg_bytes, text in scored:
        print(f"  score={points:2d} chars={len(text):3d}  {text}")
    print(f"winner chars: {len(winner)}")
    print(f"winner bytes: {len(raw)}")
    print(f"ends with period: {winner.endswith('.')}")
    print(f"wrote {OUTPUT_PATH}")
    print(winner)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
