#!/usr/bin/env python3
"""LanternLock — Best AI Video Formula for Animation.

Saves the Lantern-Lock formula — a compact, repeatable recipe for AI
animation video that keeps one character, one sound and one look
consistent across every scene — to /output/entry.txt.

Standard library only. No network access. Deterministic output.
"""

import os

ENTRY = (
    "LANTERN-LOCK FORMULA: Milo the Orange Cat and the Rain Lantern. "
    "9:16, 1080x1920, 24fps, Pixar 3D, warm light, motion 5/10, slow push-in.\n"
    "CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. "
    "Seed 424242 fixed. 3-view sheet + prior last frame as ref each scene; "
    "paste sheet verbatim.\n"
    "TEMPLATE: [STYLE][SHOT][SHEET][ACTION][LIGHT]. Seed 424242.\n"
    "WORKFLOW: 1 lock sheet+seed 2 generate 3 QC, regen on fail 4 carry frame "
    "5 sound 6 export.\n"
    "TOOLS: Midjourney sheet, Kling 2.1, ElevenLabs Milo voice, CapCut, Suno.\n"
    "SOUND: one voice/character; rain -18dB, piano 72BPM C major, same voice ID "
    "each scene; SFX rain, lantern chime, umbrella patter.\n"
    "SCENES \u2014 template applied: 1 [wide][Milo walks alone in rain, lantern unlit]"
    "[grey-blue]. 2 [close][lantern ignites gold, rain turns to sparkles]"
    "[warm gold]. 3 [wide][Milo shares light with friends under one umbrella]"
    "[warm gold].\n"
    "HANDOFF: each scene starts at the last frame, same seed/sheet/voice; "
    "broken lock = regen from last good frame."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
