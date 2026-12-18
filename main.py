"""Group chat reply, third mechanism.

Counting line threatened mothers; READY rebuild
actually adds them. This alternative threatens
the other universal fear: the screenshot leaving
the chat for the chat about the chat. Meta, short,
and everyone instantly knows that second group.
"""

import os

TEXT = "Screenshot taken. Sending it to the group chat about this group chat."


def main() -> None:
    """Emit the gated reply."""
    assert 1 <= len(TEXT) <= 280 and len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
