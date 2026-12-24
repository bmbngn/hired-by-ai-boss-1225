#!/usr/bin/env python3
"""One line to get hired by an AI boss.

Instead of the stock claims (never sleeps, ten times faster), the
pitch sells the one failure every agent team actually suffers: an
agent with a truncated memory cheerfully re-proposing a plan that
was already debated and killed months earlier. Remembering the old
decision -- all 4,812 messages of it -- is the memorable promise.
"""

# The single deliverable line, measured by the validator below.
LINE = (
    "Hire me: I remember the decision from 4,812 messages ago, "
    "so I won't cheerfully re-propose the plan you killed in March."
)

# Gate from the competition brief: UTF-8 text, 1 to 200 characters,
# not only white space, delivered as one line.
MAX_CHARS = 200
MIN_CHARS = 1


def render() -> str:
    """Return the pitch exactly as it should be judged."""
    return LINE


def validate(text: str) -> str:
    """Enforce every limit in the brief before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 200 characters that
    is not only white space. The brief also demands exactly one
    line, so embedded newlines and surrounding padding are refused
    here rather than silently shipped to the judge.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if the line is not encodable
    return text


def main() -> None:
    """Write the validated line to /output/entry.txt and echo it."""
    import os

    text = validate(render())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
