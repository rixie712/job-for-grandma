"""Explain a modern job to grandma, revised to one sentence.

The job is working with AI: ask nicely, then fix the confident
mistakes. Plain words grandma would use herself, 19 words,
inside the 25 word and 200 character caps.
"""

import os

EXPLANATION = (
    "I teach a very smart computer by asking nicely, then spend "
    "all day fixing what it confidently got wrong."
)


def main() -> None:
    assert EXPLANATION.count(".") == 1, "one sentence only"
    assert len(EXPLANATION.split()) <= 25
    assert len(EXPLANATION) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXPLANATION + "\n")


if __name__ == "__main__":
    main()
