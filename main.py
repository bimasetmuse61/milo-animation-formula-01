#!/usr/bin/env python3
"""Milo Animation Formula entry.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt. Deterministic, standard library
only, no network, no API keys.
"""

import os

FORMULA = """MILO FORMULA: "Milo the Orange Cat and the Rain Lantern"
LOCKED CAT (paste in every prompt): small orange tabby, cream belly, white chest, green eyes, pink nose, folded left ear, red scarf, 2:3 head-body, Pixar-style 3D. LANTERN: round paper lantern, amber glow, bamboo ribs, red tassel, right paw.
SETTINGS: 16:9, 24fps, seed 42, style "cinematic, volumetric light, teal-orange grade, shallow DOF", CFG 7, 24 steps, motion 0.35.
CHAIN: Midjourney keyframes > Runway Gen-4 video > ElevenLabs voice > Resolve grade+mix.
SOUND (same every scene): rain -18dB, lantern hum 60Hz -24dB, piano+strings A minor, no dialogue, baritone narrator.
SCENES: 1 Rainy street: Milo under awning, wide, rain streaks, blue-teal. 2 First glow: lantern appears, close-up, amber rim light. 3 The carry: Milo walks, lantern swings, tracking. 4 Glow spreads: lantern lights street, pull-back, warm wash.
QA/SCENE: folded ear? scarf? ribs+tassel? seed 42? hum audible? FAIL: regen same seed; never change locked tokens."""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # The gate allows 1..1000 UTF-8 characters; refuse to write an
    # out-of-range entry rather than ship an invalid one.
    size = len(FORMULA.encode("utf-8"))
    if not 1 <= size <= 1000:
        raise ValueError(f"formula is {size} bytes, gate allows 1..1000")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
