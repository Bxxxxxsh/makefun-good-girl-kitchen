"""A beginner kitchen-perfumery recipe inspired by Good Girl.

Only the public notes are used: almond and coffee on top,
tuberose and jasmine sambac in the heart, then tonka bean,
cacao, and vanilla underneath. The batch is a small 20-gram
oil perfume, weighed rather than guessed in drops.
"""

from pathlib import Path

# Carrier first, then every named note weighed to the centigram.
INGREDIENTS = [
    ("jojoba oil", 17.60),
    ("almond fragrance oil", 0.50),
    ("coffee fragrance oil", 0.30),
    ("tuberose fragrance oil", 0.50),
    ("jasmine sambac fragrance oil", 0.50),
    ("tonka bean fragrance oil", 0.25),
    ("cacao fragrance oil", 0.15),
    ("vanilla fragrance oil", 0.20),
]

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 1000


def ingredient_line() -> str:
    """Render the weighed ingredients as one compact list."""
    parts = [f"{name} {grams:.2f} g" for name, grams in INGREDIENTS]
    return "Weigh: " + "; ".join(parts) + "."


def build_recipe() -> str:
    """Build the complete recipe with steps, curing, and safety."""
    opening = "Good Girl-inspired oil perfume, 20 g batch (not the original)."
    mixing = (
        "Use cosmetic-grade, skin-safe fragrance oils and follow each "
        "supplier's maximum. Stir tonka, cacao, and vanilla into the "
        "jojoba first, add almond and coffee, then tuberose and jasmine "
        "sambac last; mix gently for one minute."
    )
    curing = (
        "Pour into a dark glass bottle, cap tightly, and cure 14 days "
        "in a cool dark place, shaking briefly each day."
    )
    safety = (
        "Patch-test a drop inside the elbow and wait 24 hours; stop if "
        "irritation occurs. External use only; keep away from eyes, "
        "broken skin, children, and flames; never ingest."
    )
    return " ".join([opening, ingredient_line(), mixing, curing, safety])


def verify_recipe(text: str) -> str:
    """Check the limit, the total weight, and every required note."""
    assert len(text) <= CHARACTER_LIMIT, len(text)
    assert abs(sum(grams for _, grams in INGREDIENTS) - 20.00) < 0.001
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka", "cacao", "vanilla"):
        assert note in text, note
    assert "14 days" in text and "Patch-test" in text
    return text


def main() -> None:
    """Write the verified recipe to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_recipe(build_recipe()).encode("utf-8"))


if __name__ == "__main__":
    main()
