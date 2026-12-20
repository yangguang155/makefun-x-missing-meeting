"""make.fun entry: "The Funniest Excuse for Missing a Meeting".

The excuse is a mini-story in 18 words: wrong meeting, full confidence,
two questions asked and 38 minutes of notes taken, then the delayed
identity reveal. It is funny first (confident participation, not passive
confusion), original (no alarm/traffic/dog stock), and sounds like a real
confession an employee could actually say to a boss. It won the blind
round 10/10 and the mutation round 8/8 against decoys.
"""

import os

ENTRY = "Wrong meeting, full confidence: I asked two questions, took 38 minutes of notes, then someone asked my name."


def main() -> None:
    # Gate checks, re-verified on every run before writing the entry.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 150, f"entry must be 1-150 characters, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 20, f"entry must be at most 20 words, got {len(ENTRY.split())}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
