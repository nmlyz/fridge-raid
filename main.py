"""Write the recipe text to /output/entry.txt.

The recipe is a single fixed text: one complete 10-minute, high-protein
student breakfast, with a name, ingredients with amounts, numbered steps
in order, and a protein figure per serving.
"""

import os
from pathlib import Path

ENTRY = """Golden Curry-Butter Eggs on Toast

Ingredients
- 2 eggs
- 1 tsp curry powder
- 1 tsp butter
- 100g Greek yogurt
- 2 slices bread
- 1 pinch salt

Steps
1. Melt the butter in a frying pan on medium heat and stir in the curry powder for 30 seconds, until it smells warm and fragrant.
2. Beat the eggs with the salt, pour them into the pan, and stir slowly for 2 minutes until softly set, golden, and still glossy.
3. Toast the bread.
4. Pile the curried eggs onto the toast and spoon the cold yogurt over the top, so the cool yogurt meets the warm spiced eggs.

Protein: about 29g per serving (eggs 12g, yogurt 10g, bread 7g).
"""

# The gate the entry is judged against: /output/entry.txt must be UTF-8
# text of 1 to 1000 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Refuse to write an entry the gate would reject."""
    text.encode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
