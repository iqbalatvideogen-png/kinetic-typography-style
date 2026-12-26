# Hook formats for type-led Shorts

Each format lists what is on screen second by second, what the voice says, the moves and sounds, and when the format fails. Claims, quiz answers and "facts" come only from `research/ledger.md` rows with status verified.

## 1. "You have 5 seconds"

A timed challenge that makes the viewer stay to check themselves.

| Time | Screen | Voice | Move / SFX |
|---|---|---|---|
| 0.0 | grid draws, giant `5` bleeds in right | - | sub hit |
| 0.5 | `5 SECONDS` slams | "You have five seconds..." | slam / impact |
| 1.0 | underline wipe | - | short whoosh |
| 1.5-2.0 | challenge line word by word | "...to spot the difference." | ticks |
| 2.0-7.0 | the puzzle + ring countdown, 5.0 s real time | silence or music only | tick per second |
| 7.0 | answer reveal | "It was..." | ding |

Fails when: the countdown is not real time; the puzzle cannot be solved in 5 s; the answer is not shown clearly for at least 1.5 s.

## 2. Myth vs fact

| Time | Screen | Voice | Move / SFX |
|---|---|---|---|
| 0.0 | `MYTH` chip (signal orange) | - | pop |
| 0.1-0.6 | the myth, 2 lines | "Everyone says..." | slide up |
| 1.0 | strike-through, line dims to 40% | "Wrong." | marker swipe |
| 1.5 | `FACT` chip (lime) | - | pop |
| 1.75-2.5 | fact words stomp, one per eighth note | the fact | stomp x N |
| 2.5-3.5 | hold | - | - |

Rules: label the myth before showing it; strike it within 1.5 s so a muted viewer never reads it as true; the fact must be sourced. Avoid myths that are harmful if remembered alone (health, safety): lead with the fact instead.

## 3. Quiz countdown

| Time | Screen | Voice | Move / SFX |
|---|---|---|---|
| 0.0 | question, 2 lines in 9:16 | question | slide up |
| 0.5 / 0.75 | option cards A, B (C, D) | options | pop each |
| 1.0-4.0 | ring countdown 3 s, digits 3-2-1 | silence or "comment your answer" | tick, riser |
| 4.0 | correct card fills lime, others dim | "The answer is..." | ding |
| 4.3-5.5 | one-line why | explanation | fade up |

Keep options to 2-4 words each. Put the answer reveal after the countdown, never during. A poll figure on screen must be real data; otherwise do not show a percentage.

## 4. Stop-scrolling slam

Full-bleed colour, two words slam on beats 1 and 2 (`STOP` / `SCROLLING.`), colour flips on beat 3, the real topic line lands on beat 4 (2.0 s at 120 BPM). Use only when the next line pays it off within 3 s; otherwise it reads as bait.

## 5. Number ladder

`3` `2` `1` counted down as giant numerals, one per section, each with a mask-revealed label. Good for listicles. Each numeral slams on a downbeat; the label reveals on the next beat.

## 6. Reverse reveal (pattern interrupt)

Show the end state first for 1.0-1.5 s (the answer, the result), freeze, rewind the type quickly (play the entrance animation backwards in 0.4 s, with a tape-rewind SFX), then build forward. The first visual surprise must land before 3.0 s.

## 7. Contrast split

Screen splits on the grid: left `BEFORE`, right `AFTER` (9:16: top/bottom). Each side gets one word that counter-slides in from its own edge. The divider wipes on the beat.

## Choosing a format

| Script opens with... | Use |
|---|---|
| a common belief that is wrong | Myth vs fact |
| a question with a clear answer | Quiz countdown |
| a puzzle or visual challenge | You have 5 seconds |
| a list | Number ladder |
| a surprising result | Reverse reveal |
| a change or comparison | Contrast split |
| hype, launch, announcement | Stop-scrolling slam |

## Hook QA

- First readable words on screen by 0.5 s.
- First pattern change (slam, flip, strike) before 3.0 s.
- The promise made in the hook is paid off in the video; note the payoff timestamp in `type_plan.md`.
- Freeze-frame at 1.0 s and 2.5 s: both frames must make sense alone.
