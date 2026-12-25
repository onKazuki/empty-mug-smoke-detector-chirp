"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message from an empty desk mug to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "3 PM. I have started chirping like a smoke detector with a low battery. "
    "One refill and the chirping stops. This is not a metaphor. Chirp."
)


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
