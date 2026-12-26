---
name: kinetic-typography-style
description: "Designs and animates kinetic typography for vertical Shorts, Reels and TikToks and for 16:9 title sequences: words that slam, stomp, counter-slide and mask-reveal on the music beat, word-by-word highlighted captions, Swiss-grid type posters, and proven hook formats (quiz countdown, myth vs fact, \"you have 5 seconds\", stop-scrolling openers). Produces a beat-synced type cue sheet from voice/words.json and a deterministic Canvas2D scene.html in 9:16 and 16:9 with safe zones for platform UI. Use when the user asks for \"kinetic typography\", \"kinetic type\", \"text animation short\", \"animated captions\", \"word-by-word captions\", \"TikTok captions\", \"Hormozi-style captions\", \"lyric-video type\", \"text-only Short\", \"Swiss poster animation\", \"type slam\", \"quiz Short\", \"myth vs fact video\", or wants a hook made only of moving words."
---

# Kinetic Typography Shorts

Turn a script into moving words that carry the meaning on their own. This skill decides which words become hero type, how each one moves, where it lands on a grid, and which beat it hits. The output is a cue sheet plus a deterministic scene that renders the same in 9:16 and 16:9.

## When to use

- A Short or Reel where type is the main visual (no footage, no characters, or only simple shapes).
- Word-by-word caption tracks over any other style's footage.
- Hook openers in the first 3 s: countdown, myth vs fact, quiz, "stop scrolling".
- Title cards, end cards, chapter slates and lower-thirds with motion.
- Swiss / International Typographic Style posters that animate an argument.

## When not to use

- Data charts with axes and values: use `visual-capitalist-data-style`.
- Whole explainer looks with illustration: `vox-style`, `kurzgesagt-style`, `stickman-meme-shorts-style`.
- Equations and math derivations: `3blue1brown-style` or `manim-animation-engine`.
- Writing the script or the hook line itself: `retention-scriptwriting` (this skill animates words; it does not invent claims).
- Rendering engine internals and MP4 export: `deterministic-canvas-engine`, `video-assembly-render`.

## Inputs

Read from the project folder (CONVENTIONS §4). If missing, ask once, in one batched message:

1. `script/script.md` with beat ids `[B01]`... (required).
2. `voice/words.json` word timings (required for sync; for a music-only piece, ask for the track BPM and first-beat offset instead).
3. Aspect: 9:16, 16:9 or both (default both, 9:16 is the master for Shorts).
4. Hook format wanted, or "pick for me".
5. Theme from `## Variations` (default Paper Grid) and any brand hex values or font.
6. Music: BPM and offset of beat 1 (from `sound-design-mix` or the track metadata).

## Workflow

1. **Read the script for hero words.** For each beat choose at most one hero phrase (1-4 words) and one support line. Hero candidates: numbers, contrasts, verbs of change, the answer to the hook question. Mark them in `scenes/type_plan.md` (template: `templates/type-plan.md`).
2. **Pick the hook format** from `references/hook-formats.md`. Write the first 3 s frame by frame (what is on screen at 0.0, 0.5, 1.0, 2.0, 3.0 s). **Gate 1:** show the hook storyboard and hero-word list; ask "Hook and hero words approved?" Record in `brief.md ## Decisions`.
3. **Build the cue sheet.** Run `python3 scripts/type_beats.py voice/words.json --bpm <BPM> --offset <s> --emphasis "<words>" --out scenes/type_cues.json`. It chunks captions (max 4 words / 22 chars, never ending on "the/of/to"), finds hits (numbers, forced words, words before a pause), snaps them to the eighth-note grid within 0.12 s, and warns about unreadable chunks. Fix every warning by merging chunks or cutting words, not by speeding up.
4. **Assign a move to every hit** from the move library below. One move family per beat. Write it into the plan with in-time, settle time and SFX.
5. **Lay out on the grid** (12 columns 16:9, 6 columns 9:16), flush left, inside safe areas. Keep the caption band clear.
6. **Build the sample.** Copy `templates/scene.html` to `scenes/type/scene.html`, replace acts, cues and events. Render a 10-15 s sample in both aspects. **Gate 2:** show `review/type-sample-9x16.mp4` (and 16x9) and ask "Is this the look and pace?" Approval of the script is not approval of the type.
7. **Full build.** Extend to all beats. Export `window.__scene.events` for `sound-design-mix` and `window.__scene.texts(t)` for the readability check.
8. **QA** with the checklist, then hand to `video-assembly-render`.

## Method

### Move library (timings at 30 fps; 1 beat = 60/BPM s)

| Move | Use for | Motion | In | Settle | SFX |
|---|---|---|---|---|---|
| Slam | the one number or word that matters | scale 1.9 to 1.0 on a damped spring (freq 20, damp 10), 2 ghost copies at 18% fading in 0.18 s, 10-14 px decaying shake 0.35 s | 0.06 s | 0.40 s | impact / sub hit |
| Stomp | 2-4 words in a row, one per eighth note | drop 0.6 x cap height, squash sy 1.35 to 1.0, sx 0.85 to 1.0 | 0.08 s | 0.30 s | kick / stomp each word |
| Counter-slide | lists, contrasts, "three things" | full-width bands, alternate direction, 260-340 px/s, bands wipe in 0.40 s staggered 0.12 s | 0.40 s | continuous | whoosh on wipe |
| Mask reveal | calm statements, end cards | word rises from below a clip rect at its baseline, ease-out expo 0.45 s, stagger 1 beat / 2 | 0.45 s | 0.45 s | soft impact or none |
| Strike-through | myth, wrong answer | bar 12% of cap height at x-height middle, ease-in-out 0.22 s, then line dims to 40% | 0.22 s | - | marker swipe |
| Underline wipe | the term being defined | bar 9% of cap height, 0.35 s, on the beat after the word lands | 0.35 s | - | short whoosh |
| Word pop (captions) | active spoken word | highlight box grows 0 to full width, ease-out back 0.12 s | 0.12 s | - | none |
| Count tick | countdown digits | digit scale 1.5 to 1.0 ease-out back (s 2.2) every 1.0 s | 0.20 s | - | clock tick |
| Color flip | act change | full-bleed background swap on a downbeat, or angled shutter band 0.40 s | 0 / 0.40 s | - | shutter |

Rules: a hero word is readable (opacity above 0.5 and scale within 10% of final) no later than 0.15 s after its spoken onset. Hold every hero phrase at least 0.8 s after it settles. Never animate more than one hero element at the same time.

### Beat sync

- Snap visual hits to the music grid, not the voice, when they are within 0.12 s; otherwise keep the voice timing (lip of the word beats the drum).
- Place act changes on downbeats (every 4 beats at 120 BPM = 2.0 s). Shutters start 0.2 s before the cut so the band fully covers frame on the beat.
- Stomp sequences use eighth notes (0.25 s at 120 BPM). Faster than 0.2 s per word becomes unreadable.

### Type

- Display: a neo-grotesk at weight 800-900, tracking -2% to -4%, leading 0.95-1.05 for stacked hero lines. Default stack: `Inter, "Helvetica Neue", Arimo, Arial, sans-serif`.
- Labels, folios, chips: monospace 700-800, uppercase, 22-30 px.
- Sizes: 9:16 hero 130-250 px (fit to 860 px width), support 64-80 px, captions 52-56 px. 16:9 hero 140-230 px, support 64-72 px, captions 44-48 px.
- Maximum 2 typefaces, 3 weights. Captions in sentence case; hero in caps only when 4 words or fewer.

### Layout and safe zones

- 9:16 (1080x1920): content x 72-1008, y 140-1700. Hero zone y 300-1450. Caption band centred at y 1600. Keep y 1450-1700 free of hero type (platform caption, title and buttons sit there and on the right edge x > 940 at y 1100-1650).
- 16:9 (1920x1080): content x 96-1824, y 72-988. Hero zone y 120-870, caption band at y 945.
- Grid: 12 columns 16:9, 6 columns 9:16, hairlines `#8A847A` at 28% opacity when visible. Flush-left text on column 1; decorative giant numerals may bleed off the right edge.
- Every `fillText` passes a max width; the template's `fit()` shrinks to width instead of overflowing.
- Full-bleed marquee bands may run edge to edge if the word repeats with one full copy always inside the content column (period < column width); record its `texts(t)` box as that column, not the whole band, or readcheck fails.

### Default palette (Paper Grid)

Paper `#F3F0E8`, ink `#111111`, signal orange `#FF4A1C`, cobalt `#1F4FE0`, lime `#C8F060`, stone `#8A847A`. Lime is for "correct / fact / active word", orange for "warning / myth / emphasis", cobalt for calm statements and end cards. Contrast: ink on paper 17:1, ink on lime 15:1, white on cobalt 6.5:1; never place lime text on paper.

### Captions (word-by-word)

- 1-4 words per chunk, max 22 characters, from `type_cues.json`. Active word: lime box with ink text; spoken words white; upcoming words at 55% opacity.
- Pill `#111111` at 92% opacity, padding 28 px x 0.42 em. Chunks stay on screen until the next chunk starts (max 0.6 s after the last word) so there are no blank flickers.
- If the hero type already shows the exact words, captions may be switched off for that beat; never show the same sentence twice in two sizes for more than 1 s.
- In-page captions and burned-in/platform captions are either-or. When you ship an SRT (or the platform's auto-captions), render with `?cc=0` and keep y 1480-1920 (9:16) empty: hero type, slabs and chips all end above 1450. SRT lines for 9:16 stay at 24 characters or fewer.

### Sound

Spot every hit in `window.__scene.events` as `{t, sfx, gain}`: slam 0.85-0.95, stomp 0.85, swipe 0.7-0.75, tick 0.4-0.7, shutter 0.75. Music ducks 9 dB under speech; hits sit on top of the duck. Hand the list to `sound-design-mix`. Use the canonical synth names so the library mixer plays them without a sound library: slam and stomp `thud` (add `sub-drop` under the one hero slam), shutter and band wipes `whoosh`, strike-through `paper`, chips and pops `pop`, countdown `tick`, correct answer `chime`, build-ups `riser`. `gain` is linear 0..1.

### Reading-time budget

Viewers read about 3-4 words per second on mobile when type moves. Rule: on-screen words in a beat <= 3 x beat seconds. Run the "mute test": watch the render muted; if a viewer cannot follow the argument from type alone, cut words before you speed anything up.

## Variations

1. **Paper Grid** (default): warm paper, exposed 6/12-column grid, ink grotesk, orange and cobalt slabs, shutter cuts. For explainers, design topics, manifestos.
2. **Night Stomp**: `#0C0C0E` background, off-white `#F5F5F0` type, hot pink `#FF2E63`, electric lime `#D4FF3A`, full-bleed color flips every 2 beats. For hype teasers and launch Shorts. Template: `?theme=night-stomp` (swap the palette; increase shake to 18 px).
3. **Newsroom Mono**: white `#FFFFFF`, ink `#0A0A0A`, single red `#E10600`, all labels mono, no shakes, strike-throughs and underline wipes only. For fact-checks and myth-busting.
4. **Pastel Quiz**: cream `#FFF7EC`, plum `#3B1F4A`, peach `#FFB38A`, mint `#9BE3C4`, rounded 24 px cards, bouncy ease-out back (s 2.0). For quiz and classroom Shorts.
5. **Lyric Ink**: black `#000000`, one accent per song section, mask reveals and slow tracking (+4% letter-spacing over the line), no captions band. For music and poetry pieces.

### Demo

`examples/demo/` holds a 40 s 9:16 Short, "The 10% brain myth", at 120 BPM: the myth slams in as a giant orange "10%" and gets struck through; two count-ups (about 2% of body weight, about 20% of its energy); four counter-sliding bands (seeing, moving, remembering, breathing); a stomp ("YOU NOTICE.") for the lesion argument and "NO STUDY." for the myth's origin; a mask-reveal payoff "YOU USE 100%. JUST NOT ALL AT ONCE." and a "BUSTED." end card. Captions are burned in from `cc.srt`, so the page draws none. Rebuild: `python3 tools/make_demo.py kinetic-typography-style --aspect 9:16`.

## Quality checklist

- [ ] Every hero phrase is readable within 0.15 s of its spoken onset and held at least 0.8 s.
- [ ] No hero text in 9:16 below y 1450 or right of x 1008; captions centred at y 1600; 16:9 captions at y 945.
- [ ] `window.__scene.texts(t)` boxes stay inside the frame at sampled times (decorative items excepted); no two text boxes overlap by more than 30%.
- [ ] At most one hero animation in motion at any instant; at most one slam per sentence.
- [ ] Hits within 0.12 s of the grid are snapped; shutters cover the frame exactly on the cut beat.
- [ ] `type_beats.py` prints no warnings (or each warning is addressed in the plan).
- [ ] Contrast at least 4.5:1 for all readable text; lime never on paper.
- [ ] Mute test passed; 2-second freeze-frame test: any paused frame shows a complete, readable phrase.
- [ ] Deterministic: no `Math.random`/`Date.now`; same frame for the same t.
- [ ] Hook quiz answers and myth/fact claims come from `research/ledger.md` with status verified.

## Common mistakes

- Animating every word. Emphasis needs contrast: if everything slams, nothing does.
- Captions and hero type showing the same sentence at once.
- Ease-in on entrances (type arrives late and soft). Entrances use ease-out or springs; exits use ease-in.
- Text at the bottom of 9:16 where platform UI covers it.
- Countdown shorter or longer than the number says. A "5 seconds" timer must run 5.0 s of screen time.
- Myth statements styled so they read as true when muted: always strike or label them before the beat ends.

## Troubleshooting

- **Text overflows on 9:16:** pass `maxW` (the template's `fit()`), break into two lines at a natural phrase, never shrink below 64 px for hero.
- **Feels off-beat:** check the `--offset` of beat 1; render with a metronome click track; shift hits, not the voice.
- **Jitter at 30 fps:** springs with freq above 24 alias; lower freq or raise damping.
- **Font falls back differently on the render machine:** load a webfont via `@font-face` and await `document.fonts.ready` in `__scene.ready`; re-run `fit()` after fonts load.
- **Fast chunks flicker:** raise `--max-words` or merge chunks; minimum on-screen time 0.45 s.

## Works with

- Receives script and timings from `retention-scriptwriting` and `voiceover-direction`; shot timing from `storyboard-shot-planning`.
- Sends events to `sound-design-mix`; renders through `deterministic-canvas-engine` and `video-assembly-render`; QA by `video-quality-review`.
- Adds caption tracks and hook openers to `stickman-meme-shorts-style`, `vox-style`, `ai-video-model-styles` and `visual-capitalist-data-style`.
- Camera punches and transitions: `camera-direction-cinematics`. Publishing titles and thumbnails: `youtube-publishing-kit`.

References: `references/motion-recipes.md` (keyframe-level recipes and code snippets), `references/hook-formats.md` (hook formats with second-by-second timing).
