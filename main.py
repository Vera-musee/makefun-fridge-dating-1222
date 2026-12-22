"""A dating profile, authored by the appliance that knows you best."""

import os
from pathlib import Path


class FridgeProfile:
    """What the shelves would say if they could swipe."""

    def __init__(self):
        self.seeking = (
            "Seeks someone who meal-preps on Sunday "
            "and still orders takeout on Tuesday."
        )
        self.inventory = (
            "Three mustards, no commitment issues, "
            "one mystery container we're not discussing."
        )

    def __str__(self):
        return f"{self.seeking} {self.inventory}"


def publish(profile):
    # An empty OUTPUT_DIR should fall back too, not resolve to the cwd.
    folder = Path(os.getenv("OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(str(profile) + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish(FridgeProfile())
