"""Milo Animation Formula — entrypoint.

Writes the scene-locked animation formula for "Milo the Orange Cat
and the Rain Lantern" to /output/entry.txt, deterministically.
The formula is one text, not a list of files: the LOCK BLOCK is the
character lock (same cat, same description, pasted word-for-word into
every scene prompt), the SCENES section is the scene-by-scene
application (rainy street -> lantern lights -> the glow home), the
SOUND section locks rain and the lantern's hum across scenes, and the
WORKFLOW section is the concrete toolchain a stranger can follow
(storyboard, hero still at seed 42, image-to-video, grade, check).
"""

FORMULA = (
    "MILO FORMULA \u2014 paste the LOCK BLOCK into every scene prompt, unchanged. "
    "LOCK: Milo, a small orange tabby with a round face, big amber eyes, "
    "white chest patch and short tail; wet fur clumped at his ears. "
    "Rain: steady, soft, never a storm. Lantern: warm amber glow, 220 Hz hum. "
    "SCENES: 1 Rainy street at dusk \u2014 Milo shakes off rain under a shop "
    "awning, lantern dark on the pavement. 2 Milo noses the lantern; it "
    "flickers on, amber light spills across wet cobbles. 3 Milo carries the "
    "lantern home through the rain, glow widening, puddles reflecting amber. "
    "SOUND (locked): rain bed -18 dB, lantern hum 220 Hz, slow piano in "
    "C major, no dialogue, one soft meow in scene 2. WORKFLOW: storyboard "
    "3 frames; generate a hero still of Milo + lantern (seed 42); "
    "image-to-video per scene, 24 fps, 16:9, 5 s each; camera: slow "
    "push-in, eye-level; grade: teal shadows, amber highlights, one LUT "
    "for all scenes. Check each scene against the LOCK BLOCK before the next."
)


def main():
    text = FORMULA
    size = len(text.encode("utf-8"))
    assert 1 <= size <= 1000, f"entry is {size} chars, outside the 1-1000 gate"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
