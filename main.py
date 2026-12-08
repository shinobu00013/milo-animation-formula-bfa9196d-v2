"""Milo Animation Formula — Scene-Locked.

Writes the production formula (1-1000 chars, UTF-8) to /output/entry.txt.
Deterministic, stdlib-only, no network, no clock, no randomness.
"""

import os

FORMULA = (
    "SCENE-LOCK: Milo=orange tabby, green eyes, red scarf, white chest, "
    "same proportions, same palette, every shot. "
    "TEMPLATE: [LOCK]+[action]+[camera]+[light]+[sound]. "
    "WORKFLOW: 1) seed 7 + character sheet front/side/back; "
    "2) storyboard 3 scenes; 3) 24fps 16:9, motion 0.4, denoise 0.55, CFG 7; "
    "4) check each frame vs sheet, re-roll drift; "
    "5) grade teal-orange, export ProRes. "
    "TOOLS: image-to-video gen for locked frames + text-to-video, Topaz upscale, "
    "DaVinci grade, Reaper mix; lantern is the only warm light, no new props/colours per scene. "
    "SOUND: rain loop -18dB + lantern hum 220Hz + piano motif, same mix every scene. "
    "S1 RAINY STREET: Milo shakes rain off under a flickering sign, slow push-in, blue-grey dusk. "
    "S2 LANTERN ALLEY: Milo follows the glow, lantern swings, warm amber vs cool rain, low angle. "
    "S3 LANTERN'S GLOW: Milo lifts the lantern, light blooms, close-up, hum swells, rain fades."
)


def main():
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, "formula must be 1-1000 chars"
    text.encode("utf-8")  # gate: valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
