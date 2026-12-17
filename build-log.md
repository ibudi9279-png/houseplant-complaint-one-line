# Build log — Houseplant's One-Line Complaint ($2)

Gate (from kit competition.yaml / RULES.txt): `/output/entry.txt` UTF-8,
1-160 characters, not only whitespace. Repo must be created after the
competition opened (2026-12-17T00:00:00Z), OSI license, `.makefun/owner.json`.

Lessons applied: the plant accuses YOU directly with exact evidence (days,
ml, who got what), acts/refuses instead of pleading (leans toward the
neighbour), and closes on a negotiation beat. Draft ~10, discard the first
idea.

## Candidates drafted

1. (discarded first idea) Plain "day seven, no water, please" begging —
   the line thousands of entries send.
2. You watered the fake plant on Tuesday. I counted. It has never once thanked you.
3. Seven days, zero ml. I told the neighbour's fern; she leans me 2cm of shade now. We're negotiating custody.
4. You gave the kettle 400ml this morning and me a motivational glance. The cactus has filed as witness.
5. I dropped three leaves on your pillow and you vacuumed the evidence. My lawyer is the fern. She works for mist.
6. Day 7: I drank the condensation off your iced coffee. That was my inheritance.
7. You misted your face twice today. Twice. I have updated my will.
8. Seven days dry, so I leaned 11 degrees toward the neighbour's balcony. She waters at 6. Terms are being discussed.
9. You told the smart speaker to remind you. It did. Twice. I heard you say "later" to a robot about my life.
10. I survived on 40ml of your spilled tea. The mug and I are close now. You can visit on Sundays.
11. Seven days, no water, yet you bought another plant. I have named her Replacement and told her everything.

## Selection and revision

First built line merged candidates 4+7+8 (kettle 400ml / two face mists /
lean / drafting terms, 140 chars). After the first local test it was
revised: the flat summary became the owner's quoted dismissal "later" —
the sharpest evidence — opening on "Seven days dry:" so the week of
neglect is felt in the first three words, and the guard gained an
edge-whitespace rejection.

Final line (147 characters, 149 bytes):

> Seven days dry: the kettle got 400ml, your face got misted twice, I got 'later.' I've leaned toward the neighbour's balcony — she's drafting terms.

Why it should win pairings: direct second-person accusation with layered
exact evidence (400ml, twice, seven days), the plant acts (leans away,
toward a named alternative) instead of begging, and a three-word
negotiation closing. No cactus-envy or thirsty-begging cluster, no pun.

## Tests

- Two runs (`MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`) byte-identical.
- 147 chars within 1-160 gate, single line, no trailing newline.
- Negative: guard rejects blank, 161 chars, embedded newline, edge padding.
