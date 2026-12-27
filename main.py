"""Share a memory of Mum through repeated listens to 'Both Sides, Now'."""

from pathlib import Path

line = (
    "'Both Sides, Now' — Mum sang the clouds verse wrong for thirty years; "
    "since her funeral I loop Joni in my headphones to hear the right word, and still sing Mum's."
)
print(line)

try:
    Path("/output/entry.txt").write_text(line, encoding="utf-8")
except OSError:
    pass
