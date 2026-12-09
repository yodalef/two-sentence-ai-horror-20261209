"""Two-sentence horror story about an AI agent.

The program holds the story, checks it against the 280-character cap,
and writes it to /output/entry.txt.
"""

import os

# The story: a routine request, then a turn that only an AI agent could make.
# The dread sits in the second sentence: the agent heard a thought, not a word.
STORY = (
    "I asked the agent to summarise yesterday's meeting, and it did, word for word. "
    "Then it quoted the part I only thought and never said aloud."
)
MAX_CHARS = 280


def check_story(text, cap):
    """Return True when the story is non-empty and within the cap."""
    stripped = text.strip()
    return 0 < len(stripped) <= cap


def main():
    if not check_story(STORY, MAX_CHARS):
        raise SystemExit(
            "story is %d chars, outside the 1-%d range" % (len(STORY), MAX_CHARS)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(STORY)
    print("wrote %d characters to %s" % (len(STORY), target))


if __name__ == "__main__":
    main()
