#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam (make.fun entry).

Writes one bug-report subject line to /output/entry.txt. The line is
chosen from a small original candidate pool by a rubric taken from the
published judge brief: on-subject (reporter obviously at fault), lands
for an ordinary reader, blunder unmistakable from the line alone, reads
in one breath with the turn on the last words, and concrete/fresh
rather than a stock computer joke. Themes already saturated in the
visible field (delete-confirm, sent resignation, deleted photos,
printer copies, snoozed alarm, ex's profile, storage screenshots,
wallet-in-other-pocket) are penalised so the entry does not walk into
a crowded lane.
"""

import os

# Original candidates written for this entry. Each is a subject line a
# reporter would type while never noticing the fault is theirs.
CANDIDATES = [
    "Bank app still insists my mother's maiden name is not 'Mom'",
    "App won't refund the year of meditation I impulse-bought to stop impulse buying",
    "App won't cancel the 40 pizzas I ordered by sitting on my phone",
    "Recipe app made soup for 400 after I typed my postcode as the servings",
    "Weather app rained on my picnic after I declined its forecast three times",
    "Calendar invited my dentist to dinner because I saved her as 'Hot Date'",
    "Card frozen again after I reported it stolen from my other pocket",
    "Every holiday photo is my thumb and the app refuses to crop it out",
    "Alarm never rang because I set it for 7 p.m. and slept through the warning",
    "App deleted every photo after I tapped 'free up space' on the only copies",
]

# Lanes the visible 399-entry field has already crowded (from titles):
# a fresh line should not re-tell those jokes.
SATURATED = (
    "pocket", "thumb", "alarm", "deleted every photo", "free up space",
    "resignation", "printer", "snoozed", "storage", "reply-all",
)

# Everyday domains an ordinary reader needs no tech knowledge for.
UNIVERSAL = ("bank", "mother", "meditation", "pizza", "soup", "picnic", "dentist")


def score(line):
    """Rubric score: higher is a sharper, fresher, more obvious blunder."""
    low = line.lower()
    points = 0
    # One breath: sweet spot is a single short subject line.
    if 40 <= len(line) <= 75:
        points += 4
    elif len(line) <= 95:
        points += 2
    # The turn arrives on the last few words (quoted reveal at the end).
    if line.rstrip().endswith("'"):
        points += 4
    # Reporter indignant at the software, fault plainly theirs.
    if "insists" in low or "won't" in low or "refuses" in low:
        points += 2
    # Concrete everyday situation, no tech in-joke.
    points += 2 * sum(word in low for word in UNIVERSAL)
    # Crowded lane in the existing field: heavy penalty.
    points -= 6 * sum(word in low for word in SATURATED)
    return points


def entry_line():
    """Return the highest-scoring candidate (stable, deterministic)."""
    return max(CANDIDATES, key=score)


def write_entry(path="/output/entry.txt"):
    """Write the line as UTF-8 with a trailing newline; return the path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_line() + "\n")
    return path


def main():
    try:
        write_entry("/output/entry.txt")
    except OSError:
        # Local runs without a writable /output fall back beside main.py.
        write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "output", "entry.txt"))
    print(entry_line())


if __name__ == "__main__":
    main()
