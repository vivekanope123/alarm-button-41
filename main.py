"""One line from an elevator stopped between floors, 160 chars max.

The brief rewards a concrete petty detail first, a convincing
machine voice second, and a punchline that lands in the back half
of the line. Drafts below were scored on exactly those three.
"""
import os
from pathlib import Path

# (score, draft) — petty detail / elevator voice / late punchline.
# The alarm-button draft wins: the grudge could only belong to an
# elevator, the count of 41 makes it petty rather than generic, and
# cutting "still" lets the last four words land as the punchline.
CANDIDATES = [
    (9, "I stopped between 6 and 7 because Mrs. Alvarez on 7 has "
        "pressed my alarm button 41 times this month to check if "
        "it works, and today it does."),
    (6, "Sorry, I am parked between 4 and 5: Mr. Chen rides me one "
        "floor with a leaking fish tank every Tuesday, and I needed "
        "one minute where nobody could board."),
    (5, "I halted between 8 and 9 because the man in 9B talks to my "
        "camera every morning, and today I wanted to be the one "
        "who goes silent."),
]


def excuse():
    best = max(CANDIDATES)
    return best[1]


if __name__ == "__main__":
    line = excuse()
    assert "\n" not in line and 1 <= len(line) <= 160, len(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
