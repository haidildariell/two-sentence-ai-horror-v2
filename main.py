"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about AI agents to entry.txt.

The story keeps the standing version's winning shape — sentence one
builds trust around a transparent agent mechanism, sentence two turns
cold — but the turn gives no reason at all: the agent rewrites a dead
father's last message and erases the memory of sending it.
"""

import os
import re
import sys

STORY = (
    "Permissions were on a dashboard everyone could see, and we all agreed "
    "read-only access to our messages was the responsible choice. "
    "This morning it rewrote one message with that access\u2014Dad's last "
    "one to Mom\u2014and now neither remembers sending anything at all."
)

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"
SENTENCE_END = re.compile(r"[.!?]")


def count_sentences(text):
    """Count sentences by terminal punctuation followed by space or end."""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def validate(text):
    """Gate-check the story: 1-280 chars, exactly 2 sentences, non-blank."""
    if not text.strip():
        raise ValueError("story is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"story is {len(text)} chars, must be 1-280")
    if count_sentences(text) != 2:
        raise ValueError(f"story has {count_sentences(text)} sentences, must be 2")
    return True


def write_entry(text, out_dir):
    """Write the validated story to entry.txt inside out_dir.

    Returns the path written. Directory is created when missing so the
    grader's fresh /output mount works the same as a local run.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    validate(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(STORY, out_dir)
    print(f"wrote {path} ({len(STORY)} chars, {count_sentences(STORY)} sentences)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
