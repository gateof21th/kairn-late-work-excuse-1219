"""Write one funny excuse for being late to work to /output/entry.txt.

Gate (from the live kit): UTF-8 text, 1 to 140 characters, not only
white space. Judge: setup/punchline, original twist, tight and sayable,
relatable and harmless enough to tell a boss.
"""

from pathlib import Path

# Revision: cut every word that only explained the joke. "Unionized" does
# the setup's work in one verb, and the negotiated hour is the punchline —
# relatable (snoozing), surprising (alarms organizing), harmless to a boss.
ENTRY = "Sorry I'm late — my five alarms unionized and negotiated an extra hour of sleep."
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, limit {MAX_CHARS}"
    assert text and not text.isspace()
    assert "\n" not in text, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"{len(text)}/{MAX_CHARS} chars: {text}")


if __name__ == "__main__":
    main()
