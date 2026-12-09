"""A tiny emitter for one very committed horizontalist.

The whole program does a single job and then, fittingly, stops:
it drops its one joke line into the output folder and rests.
"""

import os
from pathlib import Path

# The line, kept as two halves so the setup and the payoff stay
# easy to tell apart while editing. Joined once, never varied.
# "Pre-rest" is the coinage doing the heavy lifting, so the payoff
# leans on showing up — attendance language — for the twist.
SETUP = "I don't procrastinate, I pre-rest"
PAYOFF = "I'm not avoiding work, I'm just showing up embarrassingly early for tomorrow's exhaustion"


def assemble_line() -> str:
    """Glue setup to payoff with an em dash and a full stop."""
    return f"{SETUP} — {PAYOFF}."


def drop_the_line() -> Path:
    """Write the assembled line where the grader expects to find it."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(assemble_line(), encoding="utf-8")
    return target


if __name__ == "__main__":
    drop_the_line()
