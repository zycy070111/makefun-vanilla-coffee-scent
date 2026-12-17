#!/usr/bin/env python3
"""Write a short vanilla-coffee room scent recipe from kitchen ingredients."""
import os
from pathlib import Path

RECIPE = """Vanilla Coffee Room Scent (simmer pot)

Ingredients: 500 ml water; 3 tbsp coarsely ground coffee; 1 tsp vanilla sugar (or 1/2 split vanilla pod); 1 tsp cocoa powder; 1 tsp brown sugar; 1 cinnamon stick; 2 strips orange peel; 1 pinch of salt.

Steps:
1. Put everything in a small saucepan and bring to a gentle simmer.
2. Turn to the lowest heat and simmer uncovered for 20 minutes, topping up with 100 ml hot water if it drops by half.
3. Leave the pan where the steam can drift, reheating gently for 10 minutes to refresh the scent; discard after one day.

Scent: warm espresso softened by vanilla and cocoa, with a bright orange-cinnamon lift — like a quiet luxury cafe at opening time.

Room scent only: do not apply to skin. Made with water and kitchen ingredients only, with no flammable solvents. Keep attended while simmering.
"""


def validate(text: str) -> None:
    low = text.lower()
    for needed in ("vanilla", "coffee", "500 ml", "3 tbsp", "1 tsp", "steps:", "scent:"):
        assert needed in low, f"missing {needed!r}"
    assert "do not apply to skin" in low, "must state room scent only"
    assert "no flammable solvents" in low, "must state no flammable solvents"
    for banned in ("vodka", "rubbing alcohol", "isopropyl", "essential oil", "perfume oil"):
        assert banned not in low, f"banned ingredient mentioned: {banned}"
    assert len(text.split()) <= 180, "recipe should stay short"
    assert "20 minutes" in low and "10 minutes" in low, "steps need exact timings"
    assert "keep attended" in low, "simmer-pot safety note required"


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(f"{len(RECIPE.split())} words, {len(RECIPE)} chars")
    print(RECIPE)


if __name__ == "__main__":
    main()
