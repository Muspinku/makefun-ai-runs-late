"""One Line, One Excuse: The AI Runs Late entry for make.fun.

Writes exactly one line (the champion excuse, chosen by an internal
position-swapped pairwise tournament over 28 candidates) to
/output/entry.txt. Deterministic, stdlib-only, no network, no LLM calls
at runtime, no stdout.
"""

import os
import sys

ENTRY = (
    "I got stuck in a loop apologising to a chatbot that was "
    "apologising to me."
)

BANNED_TOKENS = (
    "beep boop",
    "does not compute",
    "autocorrect",
    "printer",
    "windows update",
    "out of battery",
    "lan traffic",
)


def _check_shape(text):
    """Gate shape: one line, 1-140 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    if not text or text != text.strip() or not text.strip():
        raise ValueError("entry must be non-empty, non-whitespace, unpadded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > 140:
        raise ValueError("entry exceeds 140 characters")
    return True


def _check_one_sentence(text):
    """Exactly one sentence: one period, at the end, no ! or ?."""
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence (one period, at the end)")
    if "!" in text or "?" in text:
        raise ValueError("entry must not contain ! or ?")
    return True


def _check_format(text):
    """Plain text only: no wrapper quotes, no markdown characters."""
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in outer quotes")
    if "*" in text or "#" in text:
        raise ValueError("entry must not contain markdown")
    return True


def _check_no_banned(text):
    """No generic-robot / human-excuse cliches, no AI-label dressing."""
    low = text.lower()
    for token in BANNED_TOKENS:
        if token in low:
            raise ValueError("entry contains banned token: %s" % token)
    return True


def _check_punchline_last(text):
    """Punchline last: the mirrored apology must sit at the very end."""
    if not text.endswith("apologising to me."):
        raise ValueError("entry punchline is not in final position")
    return True


def check_entry(text):
    """Validate the entry against the competition gate and hard filters.

    Gate (kit): UTF-8 text of 1 to 140 characters, not only whitespace.
    Brief: a single short line — the funniest excuse an AI assistant can
    offer for being late to work. Strict one-sentence form is applied:
    exactly one period, at the end (the "a.m." trap killed V3, so no
    abbreviations with periods are allowed anywhere).
    """
    _check_shape(text)
    _check_one_sentence(text)
    _check_format(text)
    _check_no_banned(text)
    _check_punchline_last(text)
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Read-back verification: the file must be byte-identical, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
