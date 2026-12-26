#!/usr/bin/env python3
"""Turn narration word timings into a kinetic-type cue sheet.

Reads voice/words.json ([{"w": "word", "s": 0.00, "e": 0.31}, ...]) and writes
scenes/type_cues.json with:
  - caption chunks (max N words / M chars, broken at punctuation and pauses)
  - hero "hits": emphasis words (numbers, words in --emphasis, words followed
    by a pause) snapped to the nearest beat of the music grid if --bpm is given
  - reading-speed warnings (chunks shown for too short a time)

Usage:
  python3 type_beats.py voice/words.json --out scenes/type_cues.json \
      [--bpm 120 --offset 0.0] [--max-words 4] [--max-chars 22] \
      [--emphasis "never,five,free"] [--snap 0.12]

Only the standard library is used. Output times are seconds (float).
"""
import argparse
import json
import re
import sys

PUNCT_BREAK = re.compile(r"[.,!?;:]$")
NUMBER = re.compile(r"\d")
STOP = {"the", "a", "an", "of", "to", "and", "or", "in", "on", "at", "for", "with", "is", "my", "your"}


def load_words(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict) and "words" in data:
        data = data["words"]
    words = []
    for i, d in enumerate(data):
        try:
            words.append({"w": str(d["w"]), "s": float(d["s"]), "e": float(d["e"])})
        except (KeyError, TypeError, ValueError):
            sys.exit(f"words.json item {i} must have w, s, e: {d!r}")
    words.sort(key=lambda x: x["s"])
    return words


def chunk(words, max_words, max_chars, pause):
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        text = " ".join(x["w"] for x in cur)
        nxt = words[i + 1] if i + 1 < len(words) else None
        gap = (nxt["s"] - w["e"]) if nxt else 9.0
        full = len(cur) >= max_words or len(text) >= max_chars
        # never end a chunk on a dangling function word; carry it to the next line
        if full and nxt is not None and w["w"].lower() in STOP and len(cur) > 1:
            chunks.append(cur[:-1])
            cur = [w]
            continue
        if PUNCT_BREAK.search(w["w"]) or gap >= pause or full or nxt is None:
            chunks.append(cur)
            cur = []
    return chunks


def snap(t, bpm, offset, tol):
    if not bpm:
        return t, None
    beat = 60.0 / bpm
    # snap to the eighth-note grid; report the beat index for spotting sound
    grid = beat / 2
    k = round((t - offset) / grid)
    g = offset + k * grid
    if abs(g - t) <= tol:
        return round(g, 3), k / 2
    return t, None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words")
    ap.add_argument("--out", default="-")
    ap.add_argument("--bpm", type=float, default=0.0)
    ap.add_argument("--offset", type=float, default=0.0, help="time of beat 1 in seconds")
    ap.add_argument("--max-words", type=int, default=4)
    ap.add_argument("--max-chars", type=int, default=22)
    ap.add_argument("--pause", type=float, default=0.28, help="gap (s) that forces a chunk break")
    ap.add_argument("--emphasis", default="", help="comma list of words to force as hits")
    ap.add_argument("--snap", type=float, default=0.12, help="max shift (s) when snapping a hit to the grid")
    ap.add_argument("--min-chunk", type=float, default=0.45, help="warn if a chunk is on screen less than this")
    a = ap.parse_args()

    words = load_words(a.words)
    forced = {x.strip().lower() for x in a.emphasis.split(",") if x.strip()}
    chunks = chunk(words, a.max_words, a.max_chars, a.pause)

    out = {"bpm": a.bpm or None, "chunks": [], "hits": [], "warnings": []}
    for ci, c in enumerate(chunks):
        s, e = c[0]["s"], c[-1]["e"]
        # hold the chunk until the next one starts (no flicker of empty frames)
        nxt = chunks[ci + 1][0]["s"] if ci + 1 < len(chunks) else e + 0.4
        hold_end = min(nxt, e + 0.6)
        out["chunks"].append({
            "id": f"C{ci + 1:03d}", "start": round(s, 3), "end": round(hold_end, 3),
            "text": " ".join(w["w"] for w in c),
            "words": [{"w": w["w"], "s": round(w["s"], 3), "e": round(w["e"], 3)} for w in c],
        })
        if hold_end - s < a.min_chunk:
            out["warnings"].append(f"C{ci + 1:03d} '{' '.join(w['w'] for w in c)}' on screen {hold_end - s:.2f}s < {a.min_chunk}s: merge it or slow the read")
        dur = max(e - s, 1e-3)
        wps = len(c) / dur
        if wps > 4.5:
            out["warnings"].append(f"C{ci + 1:03d} reads at {wps:.1f} words/s; hero type above 4.5 w/s is unreadable, show captions only")

    for i, w in enumerate(words):
        bare = re.sub(r"[^\w%$]", "", w["w"]).lower()
        nxt = words[i + 1] if i + 1 < len(words) else None
        pause_after = (nxt["s"] - w["e"]) if nxt else 0.0
        reason = None
        if bare in forced:
            reason = "forced"
        elif NUMBER.search(bare):
            reason = "number"
        elif pause_after >= 0.35 and len(bare) > 2:
            reason = "pause"
        if reason:
            t, beat = snap(w["s"], a.bpm, a.offset, a.snap)
            out["hits"].append({"t": t, "word": w["w"], "reason": reason, "beat": beat,
                                "move": "slam" if reason in ("number", "forced") else "stomp"})

    if len(out["hits"]) > max(3, len(words) // 6):
        out["warnings"].append(f"{len(out['hits'])} hits for {len(words)} words: too many slams flatten emphasis; keep about one per sentence")

    txt = json.dumps(out, indent=2)
    if a.out == "-":
        print(txt)
    else:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(txt + "\n")
        print(f"wrote {a.out}: {len(out['chunks'])} chunks, {len(out['hits'])} hits, {len(out['warnings'])} warnings")
    for wmsg in out["warnings"]:
        print("WARN", wmsg, file=sys.stderr)


if __name__ == "__main__":
    main()
