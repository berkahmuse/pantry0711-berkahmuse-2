import os
from pathlib import Path

ENTRY = """Midnight Spicy Peanut Noodles (1 serving, 10 min)
Ingredients: 1x85g instant noodles; 2 Tbsp (32g) peanut butter; 1 Tbsp soy sauce; 2 tsp rice vinegar or bottled lime; 1-2 tsp chili crisp or sambal; 1 tsp sugar (skip if peanut butter sweetened); 1 egg; 2 Tbsp crushed peanuts; 1 Tbsp frozen/dried scallions; 1/2 cup frozen peas (optional).
1. In a bowl, whisk peanut butter, soy, vinegar/lime, chili and sugar to a paste.
2. Boil 500ml water on high. Add noodles and peas; cook 90 seconds. Crack egg on top, cover, lower heat and simmer 2 min, until white sets.
3. Reserve 80ml (1/3 cup) noodle water, then drain it all onto the paste.
4. Add half the water; toss 30 seconds. Splash in more until glossy and coating, not soupy.
5. Taste: add 1 tsp vinegar if flat. Top with peanuts and scallions; eat now.
Pro tip: Use at most half the seasoning packet: soy and peanut butter bring salt, and the full packet makes it harsh."""

def main() -> None:
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
