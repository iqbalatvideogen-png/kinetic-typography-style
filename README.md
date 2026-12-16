# Kinetic Typography & Shorts Hooks

> Type-driven motion, beat-synced slams, quiz/countdown hooks and vertical Shorts formats.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Visual craft). Version 1.2.0.

Designs and animates kinetic typography for vertical Shorts, Reels and TikToks and for 16:9 title sequences: words that slam, stomp, counter-slide and mask-reveal on the music beat, word-by-word highlighted captions, Swiss-grid type posters, and proven hook formats (quiz countdown, myth vs fact, "you have 5 seconds", stop-scrolling openers). Produces a beat-synced type cue sheet from voice/words.json and a deterministic Canvas2D scene.html in 9:16 and 16:9 with safe zones for platform UI. Use when the user asks for "kinetic typography", "kinetic type", "text animation short", "animated captions", "word-by-word captions", "TikTok captions", "Hormozi-style captions", "lyric-video type", "text-only Short", "Swiss poster animation", "type slam", "quiz Short", "myth vs fact video", or wants a hook made only of moving words.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/kinetic-typography-style.git ~/.claude/skills/kinetic-typography-style
```

Project-only install: clone into `<your-project>/.claude/skills/kinetic-typography-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `kinetic-typography-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the kinetic-typography-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  houseplant-myth-short.md
references/
  hook-formats.md
  motion-recipes.md
scripts/
  type_beats.py
templates/
  scene.html
  type-plan.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of Swiss grid, viral hook reels. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
