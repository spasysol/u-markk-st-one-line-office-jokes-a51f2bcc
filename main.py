#!/usr/bin/env python3
"""One-Line Office Jokes — make.fun bounty entry.

The entry is a single joke about office life: the printer that has
worn an OUT OF ORDER sign since March, until someone tapes a smaller
sign underneath it. Two voices, one escalation, and the laugh lands
in the last few words.
"""

import os


JOKE = "The printer has worn an OUT OF ORDER sign since March, and yesterday someone taped a smaller one underneath it: 'It was never in order.'"

MAX_CHARS = 199


def validate(text: str) -> str:
    """Check one entry line against the bounty gate and return it cleaned.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 199
    characters, not only white space, and the judge brief requires a
    single line under 200 characters, so enforce all of it here:
    one line, within the length cap, real content, one complete
    sentence, and nothing the judge would have to decode.
    """
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or only whitespace")
    if cleaned != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} chars, got {len(cleaned)}"
        )
    if any(ord(ch) < 32 for ch in cleaned):
        raise ValueError("entry must not contain control characters")
    # A closing quote may follow the terminal punctuation
    # ("...never in order.'): the sentence still ends on it.
    core = cleaned.rstrip("'\"")
    if not core.endswith((".", "!", "?")):
        raise ValueError("entry must be one complete sentence")
    return cleaned


def main() -> None:
    text = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
