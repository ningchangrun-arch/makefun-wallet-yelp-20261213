"""A worn-out wallet leaves its one-line Yelp review."""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS, TARGET_MAX_CHARS = 199, 190
STARS, OPENING_LIE = "★★☆☆☆", "'Just looking,' he said,"
IMPULSE_TIME, IMPULSE_PRICE = "2:14 a.m.", "$89"
IMPULSE_BUY, FORGOTTEN_SERVICE = "banana hammock", "Hulu"
MONTHS_UNWATCHED, HOME = "third month unwatched", "his back pocket"
CLOSING_EVIDENCE = "I saw everything."


def build_sentence() -> str:
    """Assemble the review from the wallet's own evidence."""
    impulse = (
        f"then at {IMPULSE_TIME} I coughed up {IMPULSE_PRICE} "
        f"for a {IMPULSE_BUY}"
    )
    subscription = (
        f"while {FORGOTTEN_SERVICE} charged us a {MONTHS_UNWATCHED}."
    )
    residence = f"I live in {HOME}."
    parts = [STARS, OPENING_LIE, impulse, subscription, residence]
    return " ".join([*parts, CLOSING_EVIDENCE])


def validate(sentence: str) -> None:
    """Check the gate and the ingredients the joke depends on."""
    assert sentence.strip(), "entry must not be blank"
    assert "\n" not in sentence, "entry must stay on one line"
    assert len(sentence) <= MAX_CHARS, "entry exceeds the gate"
    assert len(sentence) <= TARGET_MAX_CHARS, "entry is too long"
    assert STARS in sentence, "star rating is missing"
    assert IMPULSE_BUY in sentence, "impulse buy is missing"
    assert FORGOTTEN_SERVICE in sentence, "subscription is missing"
    assert HOME in sentence, "wallet's viewpoint is missing"


def main() -> None:
    sentence = build_sentence()
    validate(sentence)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
