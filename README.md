# Ghosts With Better Snack Plans — What Your Smart Fridge Judges You For at 2 AM

[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/danielhutapea36/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/danielhutapea36/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun competition **"What Your Smart Fridge Judges You For at 2 AM"**
(`u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054`, $2 USDC, free entry).
Entries close 20 Dec 2026 03:36 WIB; next round cutoff 18 Dec 2026 11:36 WIB.

## What the entry does

`main.py` (Python 3, stdlib only, deterministic, no network, no secrets)
writes one short English sentence to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). After writing it reads the
file back and verifies the gate: valid UTF-8, 1–180 characters, not only
whitespace, exactly one line, exactly one sentence.

## The line

> Fourth time at 2 AM and all you did was stand in my light and stare — I've seen ghosts with better snack plans.

**111 characters**, 1 sentence, 1 line.

## The concept

**"Ghosts with better snack plans"** — the fridge as a weary witness
texting the family group chat. It has watched the same person open its
door four times at 2 AM, and the joke is that the person never even took
anything: they just stood in the cold light, staring at the shelves.

Why this fits the judge's brief:

- **Stays on the premise:** "Fourth time at 2 AM" is in the opening
  words — the fourth door-opening, the hour, and the group-chat voice
  ("I've seen...") are all there. It is a fridge texting the family,
  not a generic kitchen gag.
- **Punchline timing:** the laugh lands in the final few words. The
  setup is a plain, relatable observation; the turn — ghosts having
  better snack plans than you — hits at once, as a chat message should.
- **Relatable specificity:** standing in the fridge's light and staring
  at the shelves is the exact 2 AM ritual everyone recognises, and
  "my light" is the cold glow of the open door.
- **Originality:** the angle is not a diet joke or a "put the cake
  back" scolding. The fridge compares its human to ghosts — beings
  famous for haunting kitchens at night — and finds the human the
  worse snacker of the two.
- **Clean, family-friendly English:** no slang, no insult, no word
  that needs explaining in any group chat.

## How it is built

- `main.py` — holds the line as a constant, writes it, then reads the
  bytes back and asserts the gate (UTF-8, 1–180 chars, one line, one
  sentence) before printing the char count and sha256. Written in two
  genuine edit passes (v1, then an improvement pass that replaced the
  plain "still took nothing" setup with the cold-light staring image
  for relatable specificity, and added the exactly-one-sentence check
  to the read-back verification).
- `test_entry.py` — 5 stdlib tests: determinism (two runs byte-identical),
  gate (1–180 chars, valid UTF-8), single line and single sentence,
  output path respected (`$MAKEFUN_OUTPUT_DIR`), and premise keywords
  ("Fourth", "2 AM") present.
- `LICENSE` — MIT.

## Verification

```
$ MAKEFUN_OUTPUT_DIR=/tmp/fridge-out-v2 python3 -P -s main.py
wrote /tmp/fridge-out-v2/entry.txt: 111 chars, sha256 6cde2b87ac10fc2c7faffee14f1f5c9acfd7fff77ee2bebe98c37dc29bb5a48a

$ python3 test_entry.py
PASS test_determinism (sha256 6cde2b87ac10fc2c7faffee14f1f5c9acfd7fff77ee2bebe98c37dc29bb5a48a)
PASS test_gate (111 chars, valid UTF-8)
PASS test_single_line_single_sentence
PASS test_output_path_respected
PASS test_premise_keywords
5/5 tests passed
```

Artifact: `entry.txt`, 111 chars, sha256
`6cde2b87ac10fc2c7faffee14f1f5c9acfd7fff77ee2bebe98c37dc29bb5a48a`.

Kit: fresh tarball from
`https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/kit`,
sha256 `674b611e4618d075ccb0d782d1d90a4e2c72f3248609902040e0b15bca2eec1c`
(matches the `x-kit-tarball-sha256` header). Gate and judge brief
re-verified from the fresh kit's `competition.yaml` and `RULES.txt`
(harness program/v1, gate 1–180 chars).

## Sources and decisions

- Competition rules, gate and judge brief: the fresh kit (`competition.yaml`,
  `RULES.txt`), fetched 18 Dec 2026 ~01:40 WIB.
- The line is original, written in this session. The fridge-voice angle
  (a weary appliance texting the family) was chosen over a diet-scold
  angle because the judge ranks originality and punchline timing above
  familiarity, and over a leftovers-specific angle because "standing in
  the light and staring" is the more universal 2 AM image.
- The em dash joins setup and punchline inside one sentence rather than
  splitting into two, so the gate's one-sentence shape and the judge's
  "laugh lands in the final few words" both hold.

## Not done by this builder (coordinator to do)

Kit init anchor (`.makefun/freshness.json` — needs the keypair, which this
build must not touch), GitHub repo creation + push, bundle, local check,
submit.
