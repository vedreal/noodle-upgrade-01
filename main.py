"""make.fun entry: One Packet, One Genius Upgrade.

Writes one vivid sentence (147 characters) to /output/entry.txt.
The sentence names the single best real-world upgrade for a packet of
instant noodles: bloom the dry seasoning in hot oil before adding water.
Python 3 stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    # Chosen from 14 candidates scored in CANDIDATES.md (24/25, highest).
    # Blooming the dry seasoning in hot oil is a foundational chef
    # technique (tadka/tempering) that nobody thinks to apply to the
    # seasoning packet itself: it costs nothing, needs nothing bought,
    # takes thirty seconds, and is not egg, cheese, chili oil, or any
    # viral hack. The flat packet broth becomes smoky, layered, alive.
    "Fry the dry seasoning in a spoon of hot oil for thirty seconds "
    "before the water goes in, and the flat packet broth blooms smoky, "
    "layered and alive."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
