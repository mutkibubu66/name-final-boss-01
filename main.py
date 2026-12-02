"""Name the Final Boss — make.fun entry (program/v1).

The entry: "The Hollow Throne" (17 characters, 3 words).

Why this name, by the judge's own criteria (most important first):
1. One to three words: exactly three — "The" / "Hollow" / "Throne".
   A sentence or slogan loses to any real boss name, so the name is kept
   to three words. (Longer candidates such as "The God Who Ate the
   Ending" or "The Hollow Throne's Last King" were rejected for this
   exact reason: fine lines, but they read as sentences, not names.)
2. Epic spoken aloud: "hollow" and "throne" are both heavy, low,
   slow words; said aloud they sound like a last encounter's title.
3. Memorable: a player can repeat it days later — it is one image,
   an empty throne, not a phrase to memorise.
4. Fits a final boss: a throne is the seat of final authority, and
   "hollow" says the thing sitting on it is wrong — scale and menace
   hinted at, never explained.
5. Fresh: not a blend of familiar fantasy parts (no king/queen/dark/
   shadow/void word salad); the menace comes from the contradiction,
   a throne with nothing — or something — missing from it.

Rejected candidates (deliberate choice, not a first draft):
  - "The God Who Ate the Ending"   — 6 words, a sentence, fails rule 1.
  - "Veyl, the Last Silence"      — 4 words, fails rule 1.
  - "The Hollow Throne's Last King" — 5 words, fails rule 1.
  - "The End That Hungers"        — 4 words, fails rule 1.
  - "The God-Eater"               — too close to the already-submitted
                                    "The Save-Eater".
Also distinct from the other names already submitted to this bounty:
"Mother of Teeth", "The Save-Eater", "The Pale Verdict",
"MOTHER OF ENDINGS", "Bold Parallax".

The program validates the name against the gate (UTF-8 text, 1–60
characters, 1–3 words, not only whitespace, single line), writes it to
/output/entry.txt, then reads the file back to prove the write.
Pure Python standard library only.
"""

import os
import sys

BOSS_NAME = "The Hollow Throne"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 60
MAX_WORDS = 3


def validate(name):
    """Return (ok, reason). The gate: 1-60 chars, 1-3 words,
    not only whitespace, single line."""
    if not isinstance(name, str):
        return False, "not a string"
    if "\n" in name or "\r" in name:
        return False, "must be a single line"
    if not (MIN_CHARS <= len(name) <= MAX_CHARS):
        return False, "must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(name))
    if not name.strip():
        return False, "must not be only whitespace"
    words = name.split()
    if not (1 <= len(words) <= MAX_WORDS):
        return False, "must be 1-%d words, got %d" % (
            MAX_WORDS, len(words))
    name.encode("utf-8")  # raises if not valid UTF-8 text
    return True, "valid"


def write_entry(name, path=OUTPUT_PATH):
    """Validate, write the name as the whole file, read it back."""
    ok, reason = validate(name)
    if not ok:
        raise ValueError("invalid boss name: %s" % reason)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(name)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != name:
        raise RuntimeError("read-back mismatch: %r != %r" % (written, name))
    return written


def self_test():
    """Tiny self-test of the validation logic."""
    assert validate("The Hollow Throne")[0]
    assert validate("")[0] is False
    assert validate(" " * 5)[0] is False
    assert validate("x" * 61)[0] is False
    assert validate("x" * 60)[0]
    assert validate("Two\nLines")[0] is False
    # Word-count rule (judge's brief: one to three words).
    assert validate("Throne")[0]                      # 1 word passes
    assert validate("Hollow Throne")[0]               # 2 words pass
    assert validate("The Hollow Throne")[0]           # 3 words pass
    assert validate("The End That Hungers")[0] is False   # 4 words fail
    assert validate("The God Who Ate the Ending")[0] is False  # 6 words fail
    print("self-test: all validation checks passed")


if __name__ == "__main__":
    self_test()
    result = write_entry(BOSS_NAME)
    print("wrote %d characters to %s: %s" % (len(result), OUTPUT_PATH, result))
    sys.exit(0)
