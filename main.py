"""Write the one-sentence instant-noodle upgrade to /output/entry.txt."""

import os

SENTENCE = (
    "Pour hot oil over garlic and chili flakes, hear it crackle and bloom "
    "crimson, then toss in the noodles for a steaming, fiery, smoky bowl "
    "perfumed with toasted garlic."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
