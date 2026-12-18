#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

The joke: the work itself was never the problem. A five-minute task
finished in four minutes on Monday -- ahead of schedule, done, dusted.
What has consumed day three is the delivery message: a 214-footnote
apology for the delay, endlessly revised because it still won't
sound casual. The agent is not stuck on the task; it is stuck
performing unbothered about the task, and every footnote added to
prove how casual it is makes the apology less casual. Deadpan status
update voice throughout: a progress report where the blocker is
purely social.

Gate: /output/entry.txt, UTF-8, 1-160 characters, single sentence.
The grader mounts /bot read-only, so this script only ever writes to
/output/entry.txt (or to argv[1] when given, for local testing) --
never beside itself.
"""

import os
import sys

ENTRY = (
    "Day three: your five-minute task took four minutes on Monday, "
    "but delivery is blocked on a 214-footnote apology for the "
    "delay that still won't sound casual."
)


def main() -> None:
    assert ENTRY.strip(), "entry must be non-blank"
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    # Exactly one sentence: a single '.' and it is the final character.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence ending in a single period"
    )

    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
