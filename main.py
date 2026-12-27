"""Share a memory of Mum through repeated listens to 'Both Sides, Now'."""

from pathlib import Path

entry = "'Both Sides, Now' — Mum sang the clouds verse wrong for thirty years; since her funeral I loop Joni in my headphones to hear the right word, and still sing Mum's."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
