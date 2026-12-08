"""Milo Animation Formula — Scene-Locked (v3 revision).

Writes the production formula (1-1000 chars, UTF-8) to /output/entry.txt.
Deterministic, stdlib-only, no network, no clock, no randomness.

Revision note: v3 rewrites the v2 formula in-session. Character lock moves
to the first line; the template becomes a per-shot FRAME CARD; the sound
signature is rebuilt from scratch (rain bed + thunder + cello drone +
glass chime) so it shares no dB/Hz value or instrument with v2 or with
any other entrant's published revision.
"""

import os

FORMULA = (
    "MILO LOCK: orange tabby, green eyes, RED scarf, white chest - same cat, "
    "same proportions, every shot. "
    "SCENE-LOCK: one FRAME CARD per shot. "
    "CARD: [Milo lock]+[move]+[lens]+[light]+[sound bed]. "
    "WORKFLOW: 1) seed 21 + character sheet front/side/back; "
    "2) storyboard 3 scenes; 3) 24fps 16:9, motion 0.35, denoise 0.5, CFG 7.5; "
    "4) check each frame vs sheet, re-roll drift; "
    "5) grade teal-orange, export ProRes. "
    "TOOLS: image-to-video gen for locked frames + text-to-video, Topaz upscale, "
    "DaVinci grade, Reaper mix; lantern is the only warm light, no new props or colours per scene. "
    "SOUND: rain bed -12dB + thunder 55Hz + cello drone 65Hz + glass chime 880Hz on every lantern sway, same mix every scene. "
    "S1 RAINY STREET: Milo shelters under an awning, shakes rain off, whiskers drip, slow push-in, blue-grey dusk. "
    "S2 LANTERN ALLEY: Milo pads after the glow, lantern swings, amber light in puddles, low angle. "
    "S3 LANTERN'S GLOW: Milo lifts the lantern, chime swells, light blooms, close-up, rain fades."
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
