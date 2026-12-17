#!/usr/bin/env python3
"""Write a reusable cold-email subject-line formula and one filled example."""

import os

# Candidates considered:
# 1. "[Noticed detail] + [peer result] — worth a 2-min look, [name]?"
# 2. "[Specific gap] -> [similar company]'s [result]: steal it?"
# 3. "[Name], [trigger] — [peer] got [metric] in [time]; want the playbook?"
# Candidate 3 won: it names the recipient, proves relevance with a noticed
# trigger, borrows credibility from a peer's measured result, and asks for
# only two minutes. Revised once: "playbook" became the concrete
# "2-min teardown" so the low-friction ask is explicit in the subject line.
ENTRY = (
    "[Name], [specific observation] — [peer] got [metric] in [timeframe]; "
    "want the 2-min teardown?\n"
    "Example: Maya, saw Loop&Co relaunched checkout — Fernly cut "
    "abandonment 18% in 30 days; want the 2-min teardown?\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
