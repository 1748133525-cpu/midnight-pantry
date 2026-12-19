"""Write a midnight pantry rescue recipe card to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

CARD = """Midnight Pantry Rescue: Spicy Peanut Chickpea Noodles
Serves 1; ready in 10 minutes.

Pantry haul:
- 85g instant noodles or spaghetti
- 120g drained canned chickpeas (1/2 can)
- 2 tbsp peanut butter, 1 tbsp soy sauce
- 2 tsp rice vinegar, 1 tsp sugar
- 1-2 tsp chili crisp or hot sauce
- Pinch of salt

Sauce ratio: 2:1 peanut butter to soy, loosened with noodle water.

Steps:
1. Boil noodles 1 minute shy of packet time; reserve 120ml cooking water.
2. Whisk peanut butter, soy, vinegar, sugar and chili with 2 tbsp hot water until glossy; add splashes until it pours like thin cream.
3. Drain noodles, toss in sauce over low heat for 30 seconds.
4. Fold in chickpeas, warm 1 minute, loosen with water if clumping.
5. Taste: vinegar if flat, sugar if harsh, chili if sleepy.

Pro tip: Toast chickpeas in a dry pan 3 minutes first; crisp edges make pantry food taste planned, not desperate."""


def validate(card: str) -> None:
    assert 600 <= len(card) <= 950, "Card must be 600-950 characters."
    assert card.count("\n") >= 10, "Card must be multi-line."
    assert card == card.strip(), "Card must not have surrounding whitespace."
    assert all(line == line.rstrip() for line in card.splitlines()), (
        "No line may have trailing whitespace."
    )

    # Required sections must appear, in reading order.
    sections = ("Pantry haul:", "Sauce ratio:", "Steps:", "Pro tip:")
    positions = [card.find(section) for section in sections]
    assert all(pos >= 0 for pos in positions), "Missing a required section."
    assert positions == sorted(positions), "Sections are out of order."

    # Exact ratios and a complete numbered method keep it cookable.
    for token in ("85g", "120g", "2 tbsp", "1 tbsp", "2 tsp", "1 tsp", "2:1"):
        assert token in card, f"Missing exact ratio/amount: {token}"
    for step in range(1, 6):
        assert f"\n{step}. " in card, f"Missing step {step}."


def main() -> None:
    validate(CARD)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CARD, encoding="utf-8")

    # Read back and verify exactly what landed on disk.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == CARD, "Written entry does not match the intended card."
    validate(written)

    print(CARD)


if __name__ == "__main__":
    main()
