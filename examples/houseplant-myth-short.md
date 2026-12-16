# Example: text-only myth-vs-fact Short

> Hypothetical worked example. Timings and ledger rows are illustrative, not real data.

## User request

> Make a 25-second vertical Short, text only, no voice actor on camera. Topic: a common houseplant watering myth. I have my narration recorded and a 118 BPM track. Kinetic type, punchy, but readable.

## What the skill asks (one message)

1. Is `voice/words.json` already generated from your recording? (yes)
2. Beat 1 of the track: at what time in the file? (0.12 s)
3. Theme: Paper Grid (default) or Pastel Quiz? (Pastel Quiz)
4. Which claims are verified in `research/ledger.md`? (rows R01-R03, all verified by `source-verification`)

## Cue sheet command

```
python3 scripts/type_beats.py voice/words.json --bpm 118 --offset 0.12 \
  --emphasis "daily,soil,two" --out scenes/type_cues.json
```
Output: 11 chunks, 4 hits, 1 warning ("C006 on screen 0.38 s"). Fix: merged C006 into C005.

## Type plan excerpt (`scenes/type_plan.md`)

Hook format: Myth vs fact. Beat = 0.508 s. Payoff at 18.3 s.

| t (s) | On screen | Voice | Move | SFX |
|---|---|---|---|---|
| 0.12 | `MYTH` chip, peach | - | pop | pop |
| 0.30 | "WATER IT / EVERY DAY." | "You've heard you should water every day." | slide up, 2 lines | - |
| 1.14 | strike-through both lines, dim to 40% | "Don't." | marker swipe | swipe |
| 1.65 | `FACT` chip, mint | - | pop | pop |
| 1.90-2.66 | "CHECK / THE / SOIL / FIRST." stomps on eighth notes | "Check the soil first." | stomp x4 | stomp x4 |

| Beat | Start-End | Hero phrase | Support line | Move | Hit (snapped) | Grid | Colour | SFX | Captions |
|---|---|---|---|---|---|---|---|---|---|
| B01 | 0.12-3.2 | WATER IT EVERY DAY. / CHECK THE SOIL FIRST. | - | strike + stomp | 1.14 | col 1, y 360-1150 | plum on cream | swipe, stomp | off (hero = voice) |
| B02 | 3.2-7.8 | TWO KNUCKLES DEEP | "dry? then water" | slam | 4.18 | col 1, y 640 | plum, peach underline | impact | on |
| B03 | 7.8-12.9 | ROOTS NEED AIR | "wet soil all day = no air" | mask reveal | 8.24 | col 1-6 | cream on plum | soft impact | on |
| B04 | 12.9-18.3 | QUIZ: WHICH POT DRIES FASTER? | A clay / B plastic | quiz countdown 3 s | 14.85 | stacked cards | mint win | tick x3, ding | on |
| B05 | 18.3-25.0 | CHECK FIRST. WATER SECOND. | follow for part 2 | mask reveal + slab | 18.42 | end card | plum on peach slab | impact | on |

Ledger links: B01 fact -> R01; B02 "two knuckles" rule of thumb -> R02 (labelled as a rule of thumb on screen); B04 answer -> R03.

## Gate messages

- Gate 1: "Hook storyboard and five hero phrases are in `scenes/type_plan.md`. Approve the hook and hero words?"
- Gate 2: "12 s sample at `review/type-sample-9x16.mp4` (Pastel Quiz theme). Is this the look and pace?"

## QA results recorded in `review/type-qa.md`

- Countdown measured 3.00 s (frames 446-536 at 30 fps).
- Hero text lowest box y 1182 (< 1450). Captions centred at y 1600.
- Mute test: watched muted; every beat readable from type alone (reviewer and date recorded).
