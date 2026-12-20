#!/usr/bin/env python3
"""Small text helpers for Roman Urdu (Urdu written in Latin script).

Functions:
    slugify(text)      -> URL/file-safe slug, e.g. "Meri Kahani!" -> "meri-kahani"
    clean_text(text)   -> collapse extra spaces, tidy punctuation spacing
    count_words(text)  -> number of words
    count_chars(text)  -> characters, with and without spaces

CLI usage:
    python3 roman_urdu_text_tools.py slug "Meri Kahani, Part 2!"
    python3 roman_urdu_text_tools.py clean "yeh   ek  test hai , theek ?"
    python3 roman_urdu_text_tools.py count "yeh ek test hai"
"""

from __future__ import annotations

import re
import sys
import unicodedata

# Common Roman Urdu spellings that slugify better with a canonical form.
_NORMALISE = {
    "hai": "hai",
    "hain": "hain",
    "mein": "mein",
    "main": "main",
    "aur": "aur",
    "kya": "kya",
}


def clean_text(text: str) -> str:
    """Collapse whitespace and remove spaces before punctuation."""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.!?;:])", r"\1", text)
    text = re.sub(r"([,.!?;:])(?=[A-Za-z])", r"\1 ", text)
    return text


def slugify(text: str) -> str:
    """Turn Roman Urdu text into a lowercase hyphenated slug."""
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = text.replace("'", "").replace("\u2019", "")
    words = re.findall(r"[a-z0-9]+", text)
    words = [_NORMALISE.get(w, w) for w in words]
    return "-".join(words)


def count_words(text: str) -> int:
    return len(re.findall(r"\S+", text.strip())) if text.strip() else 0


def count_chars(text: str) -> dict[str, int]:
    return {
        "with_spaces": len(text),
        "without_spaces": len(re.sub(r"\s", "", text)),
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    command, text = argv[0], " ".join(argv[1:])
    if command == "slug":
        print(slugify(text))
    elif command == "clean":
        print(clean_text(text))
    elif command == "count":
        chars = count_chars(text)
        print(f"words: {count_words(text)}")
        print(f"characters (with spaces): {chars['with_spaces']}")
        print(f"characters (without spaces): {chars['without_spaces']}")
    else:
        print(f"Unknown command: {command}\n")
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
