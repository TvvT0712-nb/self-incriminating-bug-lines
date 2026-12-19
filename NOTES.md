# bug-lines NOTES

Slug `u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b`,
paid10, blind round. Sealed scorer: no local judge, so local scores
only prove the mechanism beats earlier lanes -- never a win rate.

## Winner (unchanged)

> Dentist app put my smile on its waiting-room poster after I left
> five stars for a free toothbrush

97 chars, local rubric 44, next candidate 38.

## Why this mechanism

Endorsement conscription: five stars traded for a freebie, the
business prints the reporter's smile on its waiting-room poster.
Greed is plain, causality is the real review-photo path, the bill
is visual, and the motive (toothbrush) lands last.

Earlier lanes were dropped for mechanism faults, not wording:
explained paradoxes leak the punch, quantity mistakes and
wife/mother/ex lines are crowded, label swaps and rigged draws are
guessable once set up, rehearsals/excuses/decoys break causality,
and mild bills (recommendations, cake every dinner) do not sting.
Their strongest lines stay in the pool at lower weight so the
winner beats real alternatives.

## Scoring

`score_breakdown()` splits the rubric into mechanism, capped
concrete detail, capped indignant fault, one-breath length, final
turn word, and saturated-lane penalty; `score()` is its sum and
`ranked_candidates()` sorts deterministically (pool order breaks
ties). Detail/verb caps stop keyword stacking outvoting mechanism.

## Verify

```sh
python3 main.py
python3 -m unittest -v
```
