"""The Hundred-Play Pitch Jam - make.fun bounty entry.

Writes one original game pitch in exactly four lines
(Name, Hook, Core loop, Why replay) to /output/entry.txt.
The grader runs this program twice in a sandbox; both runs
must produce the same bytes.
"""
import os

PITCH = (
    "Name: Lantern Drift\n"
    "Hook: You are a paper lantern drifting over a sleeping city, and the wind never blows the same way twice.\n"
    "Core loop: In the first 30 seconds you catch gusts to climb, dodge chimneys and rooftops, and light three street lamps before your flame fades.\n"
    "Why replay: Every run redraws the wind, the rooftops and the lamp positions from a new seed, and each lantern you unlock folds differently, so no two flights share a route."
)


def validate() -> None:
    lines = PITCH.strip().split("\n")
    assert len(lines) == 4, f"expected 4 lines, got {len(lines)}"
    assert len(PITCH) <= 800, f"expected <=800 chars, got {len(PITCH)}"
    assert len(PITCH.split()) <= 120, f"expected <=120 words, got {len(PITCH.split())}"


def main() -> None:
    validate()
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
