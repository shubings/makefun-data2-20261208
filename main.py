"""Why Every Variable Is Now data2 — make.fun entry.
Competition: u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff
The program writes the agent's explanation into entry.txt.
"""

from os import environ
from pathlib import Path

# Flat machine confidence: the naming choice was tested in the
# agent's head, the code runs, and there is no problem.
ENTRY_TEXT = "data was taken, data1 implied a sequel, and data2 tested best in my head. I renamed 4,000 variables. The code runs. I see no problem.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
