"""The detour I never confessed to.

Some unsent texts are not dramatic. They are just the small true thing
you kept swallowing on the drive home, until the house was sold and
the street stopped being on the way to anywhere.
"""

from pathlib import Path

# The message itself: one breath, lowercase like a real thumb-typed
# text, with the tea invitation doing all the emotional heavy lifting.
UNSENT_DETOUR_CONFESSION = (
    "i still slow down driving past your old house like you might wave "
    "me in for tea, and i never told you that detour was my favorite "
    "part of every day."
)


def check_the_one_sentence_rule(message: str) -> None:
    """Guard the contest shape before anything touches disk."""
    assert 1 <= len(message) <= 240, "entry must be 1-240 characters"
    assert "\n" not in message.strip(), "entry must stay on a single line"
    assert message.count(".") == 1, "exactly one sentence-ending period"
    assert message.endswith("."), "the one period belongs at the end"
    # No sneaky second sentence hiding behind other terminal marks,
    # and no stray double spaces from sloppy thumb-typing.
    assert not any(mark in message for mark in "!?;"), "one plain sentence only"
    assert "  " not in message, "single spaces, like a cleaned-up draft"


def deliver_to_output_folder(message: str) -> Path:
    """Write to /output/entry.txt, falling back to a local entry.txt."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        preferred.write_text(message + "\n", encoding="utf-8")
        return preferred
    except OSError:
        # Sandboxes without a writable /output still get a local copy
        # next to this script, so the run is never a dead end.
        local_fallback = Path(__file__).resolve().parent / "entry.txt"
        local_fallback.write_text(message + "\n", encoding="utf-8")
        return local_fallback


def main() -> None:
    check_the_one_sentence_rule(UNSENT_DETOUR_CONFESSION)
    written_to = deliver_to_output_folder(UNSENT_DETOUR_CONFESSION)
    print(UNSENT_DETOUR_CONFESSION)
    print(f"({len(UNSENT_DETOUR_CONFESSION)} characters, written to {written_to})")


if __name__ == "__main__":
    main()
