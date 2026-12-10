#!/usr/bin/env python3
"""Write the entry letter to entry.txt in the output directory."""
import os
from pathlib import Path

LETTER = """Dear future me,

Remember the night you sat on the kitchen floor, phone at 4%, refreshing a chart that had already told you the answer. You had sold the last of your small stack to chase a coin a stranger praised in a chat, and within an hour it halved. The loss was not large. The shame was. You kept whispering that one good trade would fix it.

It didn't. Sleep did, a little. Writing down why you bought did, more.

So here is the lesson to hold: if you cannot explain, in one plain sentence, why you own something and what would make you sell, you do not own a plan. You are renting someone else's confidence, and the rent comes due fast.

Be slower than your fear. Be kinder than your regret.

Still learning,
You, from the kitchen floor
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
