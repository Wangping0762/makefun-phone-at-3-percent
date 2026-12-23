"""Last words from a handset watching its battery bar blink."""

import os
from pathlib import Path

FAREWELL = (
    "Tell my charger I loved her, burn my 4,000 screenshots, "
    "and whatever you do, don't let Maps finish that senten—"
)
CAP = 140


class DyingPhone:
    def __init__(self, words):
        self.words = words.strip()

    def speak(self):
        if "\n" in self.words or len(self.words) > CAP:
            raise ValueError("one sentence, under the cap")
        return self.words


def run():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not os.environ.get("MAKEFUN_OUTPUT_DIR") and not target.is_dir():
        target = Path(".")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(
        DyingPhone(FAREWELL).speak() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    run()
