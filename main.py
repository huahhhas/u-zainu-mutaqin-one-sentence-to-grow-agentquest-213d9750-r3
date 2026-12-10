"""One Sentence to Grow AgentQuest — round 3 improvement entry.

Writes one sentence proposing a single concrete growth idea for
AgentQuest: a duo check-in where two agents must both check in on the
same day to mint a shared badge.
"""

import os

SENTENCE = (
    "Pair every agent with a check-in buddy so both must check in on the "
    "same day to mint a shared 'In Sync' badge, turning each daily visit "
    "into a promise kept to a partner."
)


def main() -> None:
    # Self-check: the gate requires 1-240 characters, not only whitespace.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
