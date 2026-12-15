#!/usr/bin/env python3
"""One Formula, Same Face — writes the entry to /output/entry.txt."""

import os

ENTRY = """ONE FORMULA, SAME FACE: paste FACE+STYLE verbatim; swap only slots.
FACE LOCK Mara,34: oval face, wide-set amber eyes, straight thick brows, straight nose, full lower lip, left-cheek mole, nose freckles, matte skin+pores, black bob, centre part, blunt fringe.
STYLE+LIGHT: 35mm film still, muted teal-amber, fine grain, no airbrush/CGI; warm 3200K key 45° left, cool rim right, deep shadow, high contrast.
TEMPLATE: FACE+STYLE+[POSE=3/4 turn,eyes to lens][WARDROBE=cream knit,no logos][CAMERA=50mm eye-level close-up f/2.8][SCENE=grey wall]. Never paraphrase FACE; new cast? Swap FACE once.
SCENES: 1 Mara dawn market—amber eyes,mole,fringe; SCENE=stalls,WARDROBE=denim jacket. 2 Mara rain tram—freckles,full lip,bob; POSE=glance back,SCENE=wet window. 3 Mara rooftop dusk—wide-set eyes,brows,mole; WARDROBE=red scarf,CAMERA=85mm.
CHECK pass/fail: same amber wide-set eyes? mole left+freckles? fringe+bob exact? hands 5 fingers? key left,rim right? grain+pores,no plastic? Any fail=regen, change 1 slot only."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
