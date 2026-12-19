#!/usr/bin/env python3
"""Self-incriminating bug lines: one confessed, physical consequence.

The reporter caused the mess, never noticed, and now reports it as an
app bug.  The winning mechanism is endorsement conscription: the
reporter left five stars for a freebie, so the business printed their
face/smile on its packaging or poster.  Greed is plain, causality is
the real review-photo path, the bill is visual, and the freebie --
the motive -- lands last.

Earlier mechanisms are kept in the pool at a lower weight because each
leaked its punch or broke causality: explained paradox (outbid
myself), quantity mistakes, label swaps, rehearsals sent for real,
trained signals, inflated credentials, standing-order exceptions,
placeholders, secret-shopper complaints, scam backfires, excuses made
real, self-surveillance, invented freebie identities, decoys, abused
trials, metric optimisation, ironic engagement, rigged draws,
self-binding controls, rule boomerangs, shared shortcuts, polite
raffle prizes, joke suggestions, location spoofs and joke auto-buys.
"""

import os
import re

# Original candidates for this entry.  The endorsement lines come
# first; the rest are the strongest line from each earlier mechanism,
# kept so the winner has to beat real alternatives, not straw men.
CANDIDATES = [
    # Endorsement conscription (current mechanism).
    "Dentist app put my smile on its waiting-room poster after I left five stars for a free toothbrush",
    "Bakery app printed my face on its bread bags after I left five stars for a free croissant",
    "Hotel app printed my face on its key cards after I left five stars for a free breakfast",
    "Optician app put my eyes on its window poster after I left five stars for a free lens cloth",
    "Cafe app put my face on its window poster after I left five stars for a free muffin",
    "Barber app put my haircut on its shop window after I left five stars for a free comb",
    "Pet app put my dog on its delivery vans after I left five stars for a free biscuit",
    "Bookshop app printed my face on its bookmarks after I left five stars for a free tote bag",
    "Florist app printed my face on its delivery cards after I left five stars for a free rose",
    "Pizza app put my face on its boxes after I left five stars for a free garlic bread",
    "Farm app printed my face on its egg boxes after I left five stars for a free dozen",
    "Cheese app printed my face on its labels after I left five stars for a free sample",
    "Tea app put my face on its menu board after I left five stars for a free scone",
    "Garden app put my face on its seed packets after I left five stars for a free sunflower",
    "Bike app printed my face on its repair tags after I left five stars for a free bell",
    "Soup app put my face on its takeaway cups after I left five stars for a free roll",
    "Gym app put my photo on its wall after I left five stars for a free towel",
    # Earlier mechanisms, one or two strong lines each.
    "App delivered 40 deckchairs to my garden after I set auto-buy at a joke price to impress my brother",
    "Delivery app sent my curry to a hotel in Paris after I spoofed my location to watch French football",
    "Gym app replaced all our treadmills with unicycles after I suggested one to annoy my trainer",
    "Raffle app delivered the prize I won after buying one ticket to be polite: a live goose",
    "Navigation app sends cyclists through my garden gate after I shared my shortcut home to beat the traffic",
    "App fined me for my bins on the pavement after I demanded fines for neighbours leaving theirs overnight",
    "App blocked my games and sent my mother a bedtime report after I made myself her child for a discount",
    "Office app assigned me to buy Kevin's Secret Santa present after I rigged the draw to dodge his name",
    "App recommends only tiny-house tours after I watched one to mock the toilet beside the kitchen",
    "App replaced my birthday cake with a cabbage after I told it to make the party healthier",
    "App billed me a full year after I rotated free trials through my cat, my plant, and my middle name",
    "App seated my decoy passenger by the window and me in the middle seat after I invented him for space",
    "Bakery app delivered my wedding cake after I invented a bride to get the free tasting",
    "Fridge camera sent my wife forty photos of me raiding it after I blamed the missing cake on the dog",
    "Delivery app left chicken soup and tissues at my desk after I faked flu to skip the office lunch",
    "Parking app towed my own car from outside my office after I reported it abandoned to dodge the meter",
    "Delivery app delisted my bakery after I posed as a customer and called my croissants stale",
    "After I left the inscription TBD, the jeweller engraved my wedding ring, and my wife now calls me TBD",
    "Delivery app brings cake with every dinner after I added dessert once to celebrate surviving Tuesday",
    "Cooking app hired me to cater a wedding for eighty after I called my toast a signature dish",
    "Smart home opens my curtains whenever I yawn, even at midnight, after I taught it yawn means sunrise",
    "Rent app delivered the love letter I rehearsed for my girlfriend to my landlord, signed with a kiss",
    "After I swapped our name tags, the doorbell app announces me as Visitor and my dog as Homeowner",
    "App printed the performance review I wrote for myself on my name badge: Do Not Promote",
    "App sent flowers to my wife, my mother, and my ex after I scheduled them under Important Women",
    "Calendar booked my dentist for my dog after I listed him as my dependent",
    "Auction app sold me my own wedding ring after I outbid myself",
    "Grocery app won't take back 214 bananas I ordered by typing my weight",
]

# Stock tech lanes the visible field already crowds.
SATURATED = (
    "delete", "password", "printer", "alarm", "pocket", "thumb",
    "resignation", "storage", "reply-all", "wifi", "todo", "prod",
    "coffee", "typo", "forgot", "confession",
)

# Concrete everyday detail an ordinary reader grasps with no tech
# knowledge.  Credit is capped in score() so keyword stacking cannot
# outvote mechanism and causality.
DETAIL = (
    "dentist", "smile", "poster", "toothbrush", "bakery", "croissant",
    "garden", "curry", "hotel", "treadmills", "unicycles", "goose",
    "cyclists", "bins", "pavement", "games", "bedtime", "present",
    "toilet", "kitchen", "cake", "cabbage", "cat", "plant", "window",
    "seat", "wedding", "bride", "fridge", "photos", "dog", "soup",
    "desk", "lunch", "car", "office", "meter", "ring", "dinner",
    "toast", "curtains", "midnight", "letter", "landlord", "badge",
    "flowers", "wife", "mother", "bananas",
)

# Indignant complaint voice: the reporter blames the app.
INDIGNANT = (
    "put", "printed", "delivered", "sent", "replaced", "sends",
    "fined", "blocked", "assigned", "recommends", "billed", "seated",
    "left", "towed", "delisted", "engraved", "brings", "hired",
    "opens", "announces", "booked", "sold",
)

# Words that can land the turn in the final breath.
TURN = (
    "toothbrush", "croissant", "breakfast", "cloth", "muffin", "comb",
    "biscuit", "bag", "rose", "bread", "dozen", "sample", "scone",
    "sunflower", "bell", "roll", "towel", "brother", "football",
    "trainer", "goose", "traffic", "overnight", "discount", "name",
    "kitchen", "healthier", "space", "tasting", "dog", "lunch",
    "meter", "stale", "tbd", "tuesday", "dish", "sunrise", "kiss",
    "homeowner", "promote", "women", "dependent", "myself", "weight",
)

# Current mechanism: five stars traded for a freebie, face conscripted
# as the endorsement.  One hit only -- repeating the phrase is not
# twice as funny.
ENDORSEMENT = ("left five stars for a free",)

# Earlier mechanisms: real, but each explains its trick, guesses its
# tail, or breaks causality, so they score below endorsement.
EARLIER = (
    "set auto-buy at a joke price", "spoofed my location",
    "suggested one to annoy", "one ticket to be polite",
    "shared my shortcut", "demanded fines for neighbours",
    "made myself her child", "rigged the draw", "watched one to mock",
    "make the party healthier", "rotated free trials", "decoy passenger",
    "invented a bride", "blamed the missing cake", "faked flu",
    "reported it abandoned to dodge", "posed as a customer",
    "left the inscription tbd", "dessert once to celebrate",
    "called my toast a signature dish", "taught it yawn means sunrise",
    "love letter i rehearsed", "swapped our name tags",
    "performance review i wrote for myself",
    "scheduled them under important women", "listed him as my dependent",
)

# Explained paradoxes state the whole joke; the reader finishes nothing.
EXPLAINED = ("outbid myself", "automated my own job", "yes to everything")


def _word_hits(words, low):
    """Count distinct words present, on word boundaries.

    Substring hits are artifacts (``car`` inside ``card``), so every
    vocabulary check goes through here.
    """
    return sum(
        bool(re.search(r"\b" + re.escape(word) + r"\b", low))
        for word in set(words)
    )


def score_breakdown(line):
    """Per-criterion points for ``line``; ``score`` is their sum.

    Splitting the rubric out makes every win auditable: a candidate
    must lead on mechanism and causality, not on stacked keywords,
    and the caps below are visible instead of buried in arithmetic.
    """
    low = line.lower()
    # One breath: full credit in the 85-105 band where setup, bill
    # and motive all fit; partial credit either side of it.
    if 85 <= len(line) <= 105:
        breath = 5
    elif 55 <= len(line) <= 115:
        breath = 2
    else:
        breath = 0
    last = low.rstrip(".,!").rsplit(" ", 1)[-1]
    return {
        # Mechanism: endorsement conscription beats earlier lanes,
        # whose tricks are explained, guessable or causally broken.
        "mechanism": (
            14 * bool(any(p in low for p in ENDORSEMENT))
            + 8 * sum(p in low for p in EARLIER)
            - 5 * sum(p in low for p in EXPLAINED)
        ),
        # Concrete everyday situation, capped at four details so
        # keyword stacking cannot outvote mechanism.  A bare number
        # is only mild specificity: quantity mistakes are crowded.
        "detail": 3 * min(4, _word_hits(DETAIL, low))
        + (2 if re.search(r"\d", line) else 0),
        # Reporter indignant, fault plainly theirs ("I ..."),
        # capped against verb stacking for the same reason.
        "fault": 2 * min(3, _word_hits(INDIGNANT, low))
        + (4 if " i " in low or low.startswith("i ") else 0),
        # One breath, with the turn arriving on the last word.
        "breath": breath,
        "turn": 5 if last in TURN else 0,
        # Crowded stock lanes and the wife/mother/ex lane.
        "penalty": -8 * sum(w in low for w in SATURATED)
        - (4 if "my ex" in low else 0),
    }


def score(line):
    """Rubric score mirroring the judge brief, most important first."""
    return sum(score_breakdown(line).values())


def ranked_candidates(candidates=None):
    """Candidates best-first, as ``(score, line)`` pairs.

    Ties keep pool order, so ranking is deterministic and the
    endorsement lines -- written first -- win any dead heat.
    """
    pool = CANDIDATES if candidates is None else candidates
    order = {line: index for index, line in enumerate(pool)}
    return sorted(
        ((score(line), line) for line in pool),
        key=lambda pair: (-pair[0], order[pair[1]]),
    )


def entry_line():
    """Return the highest-scoring candidate (stable, deterministic)."""
    return ranked_candidates()[0][1]


def write_entry(path="/output/entry.txt"):
    """Write the line as UTF-8 with a trailing newline; return path."""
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
        write_entry(os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "output", "entry.txt"))
    print(entry_line())


if __name__ == "__main__":
    main()
