"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) targeting the
hallucinated-API failure mode: coding agents inventing library calls from
memory instead of checking the real library first.
"""

import os

# Failure mode: hallucinated APIs. The line names the exact check
# (name, arguments, return value) and the exact source to check it
# against (installed source or docs), then closes the loop with a hard
# stop: a call that cannot be found there must not be used.
# 164 characters, one sentence, pasteable into a system prompt or
# CLAUDE.md unchanged.
SENTENCE = (
    "Before calling any library function, verify its exact name, "
    "arguments, and return value in the installed source or docs, "
    "and never use a call you cannot find there."
)


def main() -> None:
    # Self-check against the bounty gate: 1-200 characters, not blank.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"sentence is {len(text)} characters, must be 1-200")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
