"""Best AI Video Formula for Animation — entry program.

Prints the formula (<=1000 chars, per the gate) and writes it to entry.txt.
Output resolution: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
-> /output/entry.txt -> ./entry.txt (last resort).
"""

import os
import sys


def build_formula():
    """Assemble the entry text from its lines (one line per formula block)."""
    blocks = [
        "AI VIDEO FORMULA: MILO THE ORANGE CAT",
        "CHAR LOCK: 'Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D, warm light' — verbatim always. Seed 424242 + ref milo_ref.png always.",
        "TEMPLATE: [CHAR]+[ACTION]+[SETTING], 9:16, 24fps, seed 424242, ref milo_ref.png, cam [X], slow motion.",
        "CHAIN: MJ v6 stills (--ar 9:16 --seed 424242 --cref milo_ref.png) > Kling 2.1 video (5s, cam locked) > Topaz 1080x1920/24fps > CapCut > ElevenLabs 'Milo-Warm' (.45) > Resolve.",
        "STEPS: 1 lock sheet/seed/ref 2 still/scene 3 animate 5s 4 check vs ref (eyes/scarf; regen on drift) 5 sound bed 6 assemble, LUT 'WarmLantern'.",
        "SOUND: rain -18dB + piano 60bpm all scenes; Milo meows only via that voice.",
        "S1: Milo walks alone in gentle rain, lantern unlit; slow push-in.",
        "S2: Lantern glows warm gold, rain turns to sparkles; slow orbit.",
        "S3: Milo shares light with friends under one big umbrella; static wide.",
        "CARRY-OVER: last frame N = first frame N+1; same seed/ref/voice/LUT always. Same inputs = same film.",
    ]
    return "\n".join(blocks)


def pick_entry_path():
    """Pick the entry.txt path, honouring the grader's environment."""
    target = os.environ.get("ENTRY_OUT")
    if target:
        if os.path.isdir(target):
            return os.path.join(target, "entry.txt")
        return target
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def run():
    formula = build_formula()
    dest = pick_entry_path()
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    try:
        with open(dest, "w", encoding="utf-8") as out:
            out.write(formula + "\n")
    except OSError:
        dest = os.path.join(os.getcwd(), "entry.txt")
        with open(dest, "w", encoding="utf-8") as out:
            out.write(formula + "\n")
    sys.stdout.write(formula + "\n")
    sys.stdout.write("wrote %s (%d chars)\n" % (dest, len(formula) + 1))
    return 0


if __name__ == "__main__":
    sys.exit(run())
