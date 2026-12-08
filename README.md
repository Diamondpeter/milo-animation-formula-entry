# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Diamondpeter/milo-animation-formula-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Diamondpeter/milo-animation-formula-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A tiny program that writes the scene-locked animation formula for
"Milo the Orange Cat and the Rain Lantern" to `/output/entry.txt` —
one text a studio could hand to a model and run without asking a
question.

> MILO FORMULA — paste the LOCK BLOCK into every scene prompt, unchanged. LOCK: Milo, a small orange tabby with a round face, big amber eyes, white chest patch and short tail; wet fur clumped at his ears. Rain: steady, soft, never a storm. Lantern: warm amber glow, 220 Hz hum. SCENES: 1 Rainy street at dusk — Milo shakes off rain under a shop awning, lantern dark on the pavement. 2 Milo noses the lantern; it flickers on, amber light spills across wet cobbles. 3 Milo carries the lantern home through the rain, glow widening, puddles reflecting amber. SOUND (locked): rain bed -18 dB, lantern hum 220 Hz, slow piano in C major, no dialogue, one soft meow in scene 2. WORKFLOW: storyboard 3 frames; generate a hero still of Milo + lantern (seed 42); image-to-video per scene, 24 fps, 16:9, 5 s each; camera: slow push-in, eye-level; grade: teal shadows, amber highlights, one LUT for all scenes. Check each scene against the LOCK BLOCK before the next.

## Why this formula

The LOCK BLOCK is the character lock: the same cat, described the
same way, pasted word-for-word into every scene prompt, so nothing
drifts between shots. The SOUND section locks the rain and the
lantern's hum across scenes. The WORKFLOW section names the concrete
toolchain and settings — storyboard, hero still at seed 42,
image-to-video at 24 fps, one LUT — so a stranger can follow it
without guessing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: two runs produce byte-identical files.
