# Standup Status: The AI Agent One-Liner
#
# A tiny deterministic program that writes one AI agent's daily standup
# status update to the output directory: what it shipped, what it is
# working on, and what is blocking it, with the punchline at the end.
# The line is fixed so every run produces exactly the same output.
#
# Output: <MAKEFUN_OUTPUT_DIR>/entry.txt (falls back to ./output)
# The file is written as UTF-8 with no trailing newline and mode 0644.

import os

# One standup line: shipped the retry fix, babysitting the flaky tests,
# blocked on the agent's own code review -- approved, flagged, and now
# waiting on itself. Kept as a single literal so the exact text (and its
# length) is visible at a glance.
LINE = "Shipped the retry fix for ticket 481, now babysitting 214 flaky tests, blocked on my own code review: I approved it, flagged it, and I'm waiting on me."

# The gate allows 1 to 160 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "standup line out of bounds"


def main() -> None:
    """Write the standup line to <output dir>/entry.txt as UTF-8, mode 0644."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
