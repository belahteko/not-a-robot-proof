"""Write the not-a-robot proof to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

ENTRY = (
    "Proof I'm human: my left knee predicts rain, my right knee calls "
    "it a liar, and I trust whichever hurts more."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 250
    assert len(ENTRY.split()) <= 25
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
