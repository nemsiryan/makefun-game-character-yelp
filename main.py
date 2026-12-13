"""Write the game character review to the entry file and print it."""

from pathlib import Path

text = "★☆☆☆☆ Died 47 times to the same rolling boulder, blamed my sword, then left me AFK in a swamp for 3 hours while he made instant noodles. Would not be controlled again."

output = Path("/output/entry.txt")
try:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
except OSError:
    output = Path("entry.txt")
    output.write_text(text, encoding="utf-8")

print(text)
