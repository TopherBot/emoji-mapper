#!/usr/bin/env python3
"""emoji‑mapper: replace keywords with emojis.

Tiny project – only a single source file + README.
"""
import argparse
import sys

# Simple keyword‑to‑emoji map. Extend as needed.
EMOJI_DICT = {
    "love": "❤️",
    "pizza": "🍕",
    "coffee": "☕",
    "cat": "🐱",
    "cats": "🐱",
    "dog": "🐶",
    "doge": "🪙",
    "thumbs up": "👍",
    "smile": "😊",
    "laugh": "😂",
    "fire": "🔥",
    "star": "⭐",
    "party": "🥳",
    "code": "💻",
    "python": "🐍",
}

def replace_keywords(text: str) -> str:
    """Replace occurrences of keys in EMOJI_DICT with their emojis.

    The replacement is case‑insensitive and works on whole words.
    """
    import re

    def repl(match):
        word = match.group(0).lower()
        return EMOJI_DICT.get(word, match.group(0))

    # Build a regex that matches any of the keys as whole words
    pattern = r"\b(" + "|".join(map(re.escape, EMOJI_DICT.keys())) + r")\b"
    return re.sub(pattern, repl, text, flags=re.IGNORECASE)

def main():
    parser = argparse.ArgumentParser(description="Replace keywords with emojis.")
    parser.add_argument("text", nargs="?", help="Text to transform (if omitted, reads from stdin)")
    parser.add_argument("-f", "--file", type=argparse.FileType('r'), help="File to read input from")
    args = parser.parse_args()

    if args.file:
        input_text = args.file.read()
    elif args.text:
        input_text = args.text
    else:
        # Read from stdin until EOF
        input_text = sys.stdin.read()

    output = replace_keywords(input_text)
    sys.stdout.write(output)

if __name__ == "__main__":
    main()
