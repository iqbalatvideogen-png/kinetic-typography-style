# Motion recipes

Keyframe-level recipes for every move in the SKILL.md move library. Times in seconds, sizes in px at native resolution (1080x1920 or 1920x1080). `t0` is the hit time from `type_cues.json`. All functions are deterministic; the snippets match helpers in `templates/scene.html`.

## Easing toolkit

| Curve | Formula (k in 0..1) | Use |
|---|---|---|
| ease-out cubic | `1-(1-k)^3` | default entrance, slides, fades |
| ease-out expo | `1-2^(-10k)` | mask reveals, giant numerals (fast start, long tail) |
| ease-out back (s) | `1+(s+1)(k-1)^3+s(k-1)^2` | pops, chips, countdown digits (s 1.7 normal, 2.2 punchy) |
| ease-in-out cubic | `k<.5 ? 4k^3 : 1-(-2k+2)^3/2` | wipes, shutters, underline bars |
| ease-in cubic | `k^3` | exits only |
| damped spring | `1-e^(-d x)cos(f x)`, x=t-t0 | slams (f 20, d 10), stomps (f 22, d 11) |

Spring tuning: overshoot is roughly `e^(-d*pi/f)`. f 20 d 10 overshoots about 21% and settles (<2%) by 0.40 s. Keep f under 24 at 30 fps or the bounce aliases into jitter.

## Slam

```
s  = spring(t, t0, 20, 10)          // 0 -> 1 with one overshoot
sc = lerp(1.9, 1.0, s)              // scale
alpha = clamp((t - t0) / 0.06)      // 2 frames to full opacity
ghost: 2 copies at scale sc*(1+0.12*g*b), alpha 0.18*b, b = 1-(t-t0)/0.18
shake: amp 14 px * (1-p)^2, p over 0.35 s, sin/cos at 97 and 84 rad/s
```
Land the slam on a downbeat. Follow with an underline wipe one beat later. Never slam two things within 1.0 s.

## Stomp sequence

Words of a phrase drop in one per eighth note (0.25 s at 120 BPM).
```
k  = min(1, spring(t, t0_i, 22, 11))
y  = baseline - (1-k) * 0.6 * size
sy = lerp(1.35, 1.0, k); sx = lerp(0.85, 1.0, k)   // squash on landing
camera shake: 8 px for the whole sequence, decaying
```
Lay out every word's x position from the final layout first, so later words never push earlier ones.

## Counter-slide bands

- 3 bands (4 maximum), band height = (zone height - 2 gaps) / 3. Gap 18-24 px.
- Each band wipes in from alternating sides over 0.40 s, stagger 0.12 s.
- Text repeats as `WORD  /  ` tiles, size 0.74 x band height, speed 260 (9:16) to 340 (16:9) px/s, directions alternate.
- Fill order that reads well: ink, signal, cobalt. Text colour must hit 4.5:1 on its band.
- For readability QA, register one box per band with the band's word.

## Mask reveal

```
clip rect: x 0..W, y baseline-0.86*size .. baseline+0.16*size
text y = baseline + (1-k) * 1.05 * size, k = easeOutExpo((t-t0)/0.45)
stagger: half a beat per line
```
Pair with a slab wipe (ease-in-out 0.35 s) behind the last line on the next downbeat.

## Strike-through and dim

Bar height 12% of cap size, centred at 0.36 x size above baseline, extends 10 px past each end, 0.22 s ease-in-out, lines staggered 0.12 s. After the strike, dim the struck text to 40% over 0.3 s. Always label the struck line ("MYTH") before the strike lands.

## Word-by-word captions

- Chunk: 1-4 words, <= 22 chars, from `scripts/type_beats.py`.
- Active word highlight: box from x-8 to x+w+8, height 1.0 em, width animated with ease-out back over 0.12 s.
- States: upcoming 55% white, active ink on lime, spoken 100% white.
- Pill fades in 0.12 s at chunk start; no fade out (the next chunk replaces it).

## Countdown

- The number shown must equal the real seconds left. A 3-2-1 runs 3.0 s; "5 seconds" runs 5.0 s.
- Ring: stroke 26-32 px, track `#DDD8CC`, progress cobalt, turns signal orange for the last third.
- Digit: scale 1.5 to 1.0 ease-out back (s 2.2) over 0.20 s at each whole second, last digit in signal.
- Sound: tick at each whole second, riser across the last 0.5 s, ding at reveal.

## Shutter cut

Angled band (skew 0.35 x H), width 1.35 x W + skew, sweeps from off-left to off-right over 0.40 s with ease-in-out, centred on the cut time so it covers the full frame on the beat. A 36 px ink edge trails it. Swap the scene underneath at the exact cut time.

## Colour flip

Full-bleed background swap on a downbeat with no transition; type colour inverts in the same frame. Use at most every 2 beats; 4 or more flips in a row need a photosensitivity check (no more than 3 full-frame luminance flashes per second).

## Giant numeral (decorative)

Size 900-1200 px, bleeds off the right edge, scale 1.2 to 1.0 ease-out expo 0.6 s, opacity 0.9. Mark it `decorative: true` in the text registry so the out-of-frame check ignores it. Keep it out of the hero text's bounding box.
