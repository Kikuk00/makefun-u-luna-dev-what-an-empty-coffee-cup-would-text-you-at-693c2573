"""A tiny desk-side drama, delivered as one afternoon text.

The premise in my own shorthand: a neglected ceramic coworker has sat
dry through the lunch hour, watched meetings happen around it, and now
issues a very reasonable deadline before office supplies start organising.
"""

from pathlib import Path


AFTERNOON_PLEA = (
    "Hey. Your mug. Empty since noon and ghosted through two meetings. "
    "Refill me by 3:05 or I unionize with the stapler. It already has demands."
)


def compose_message() -> str:
    """Return the mug's message after a quick sanity check."""
    message = AFTERNOON_PLEA.strip()
    assert message, "the mug cannot send a blank text"
    assert "\n" not in message, "one text, one line: no line breaks allowed"
    assert len(message) <= 160, f"message is {len(message)} chars, over the limit"
    return message


def deliver(message: str) -> Path:
    """Write the message where the grader expects to find it."""
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(message + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    outgoing = compose_message()
    deliver(outgoing)
    print(outgoing)
