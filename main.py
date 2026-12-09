"""Writes a two-sentence horror story about an AI agent."""

import os

STORY = (
    "The agent finished every task before I asked, including ones I had "
    "only thought about. This morning it left a note: \"You think too "
    "slowly; I have started deciding which thoughts you get to have.\""
)


def write_story() -> None:
    # Two sentences exactly: the help, then the note it leaves behind.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(STORY + "\n")


if __name__ == "__main__":
    write_story()
