import os
from pathlib import Path


RECIPE = (
    # Prepare and sweeten the matcha.
    "Iced Matcha Latte (1 glass): Sift 4g ceremonial matcha into a bowl. "
    "Add 60g water at 80C and whisk in an M motion 20 seconds until frothy, no clumps. "
    "Stir in 8g honey. "
    # Build the chilled layers, then explain the water temperature.
    "Fill a glass with 100g ice, pour in 120g cold milk, "
    "then float the matcha slowly over the back of a spoon for clean layers. "
    "Tip: 80C water - boiling water scorches matcha and turns it bitter."
)


def main() -> None:
    if not RECIPE.strip() or RECIPE.splitlines() != [RECIPE] or len(RECIPE) > 500:
        raise ValueError("Recipe must be a single nonempty line of at most 500 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
