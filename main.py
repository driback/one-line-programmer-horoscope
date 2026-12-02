"""Write this entry's one-line programmer horoscope to /output/entry.txt."""

import os

HOROSCOPE = (
    "A stranger will enter your life this week, leave 14 comments on your "
    "pull request, and vanish without merging. You will think of them often."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(HOROSCOPE)
