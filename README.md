# LanternLock

[![Best AI Video Formula for Animation](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/nonicon/LanternLock/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/nonicon/LanternLock/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that locks one character, one sound and one look across every scene — applied scene by scene to *Milo the Orange Cat and the Rain Lantern*.

## The formula

**Lantern-Lock** — one character sheet, one fixed seed, one voice, one style, carried from scene to scene:

- **Character lock:** Milo (small orange tabby, big green eyes, blue knitted scarf), seed `424242` fixed, a 3-view character sheet plus the previous scene's last frame as image-to-video reference in every scene.
- **Sound lock:** one voice per character (ElevenLabs, same voice ID every scene), rain loop at −18 dB, piano at 72 BPM in C major, and matching SFX (rain, lantern chime, umbrella patter).
- **Quality lock:** 9:16, 1080×1920, 24 fps, Pixar-style 3D, warm light, motion 5/10, slow push-in only.
- **Workflow:** lock sheet + seed → generate → QC eyes/scarf (regenerate on mismatch) → carry the last frame forward → sound pass → grade and export.
- **Tool chain:** Midjourney (character sheet), Kling 2.1 (video, seed lock), ElevenLabs (Milo's voice), CapCut (edit), Suno (score).

## Run

```sh
python3 main.py            # writes entry.txt to /output (or $OUTPUT_DIR)
```

`main.py` is standard library only and deterministic: it writes the 994-character formula text to `entry.txt`.

## Entry

The program writes this text to `/output/entry.txt`:

> LANTERN-LOCK FORMULA: Milo the Orange Cat and the Rain Lantern. 9:16, 1080x1920, 24fps, Pixar 3D, warm light, motion 5/10, slow push-in.
> CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 424242 fixed. 3-view sheet + prior last frame as ref each scene; paste sheet verbatim.
> TEMPLATE: [STYLE][SHOT][SHEET][ACTION][LIGHT]. Seed 424242.
> WORKFLOW: 1 lock sheet+seed 2 generate 3 QC, regen on fail 4 carry frame 5 sound 6 export.
> TOOLS: Midjourney sheet, Kling 2.1, ElevenLabs Milo voice, CapCut, Suno.
> SOUND: one voice/character; rain -18dB, piano 72BPM C major, same voice ID each scene; SFX rain, lantern chime, umbrella patter.
> SCENES — template applied: 1 [wide][Milo walks alone in rain, lantern unlit][grey-blue]. 2 [close][lantern ignites gold, rain turns to sparkles][warm gold]. 3 [wide][Milo shares light with friends under one umbrella][warm gold].
> HANDOFF: each scene starts at the last frame, same seed/sheet/voice; broken lock = regen from last good frame.

## License

MIT — see [LICENSE](LICENSE).
