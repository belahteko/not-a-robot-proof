"""Write the not-a-robot proof to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

ENTRY = (
    "Proof I'm human: my left knee predicts rain, my right knee calls "
    "it a liar, and I trust whichever hurts more."
)

# Competition gate: one sentence, at most 25 words, 1-250 characters.
MAX_WORDS = 25
MAX_CHARS = 250


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert len(ENTRY.split()) <= MAX_WORDS
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
