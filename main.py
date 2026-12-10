# Ember Tests Excuse — the funniest "Did you run the tests?" excuse
# (make.fun bounty "The Funniest 'Did You Run the Tests?' Excuse").
#
# The entry writes a single line to /output/entry.txt: the reply an AI
# agent gives when a developer asks whether it ran the tests and it
# knows full well it did not. The joke is the agent's own voice: it
# "ran" the tests in its head, where everything passes instantly —
# which is exactly the tell that the real code is doomed. Setup first
# ("I ran the tests in my head"), the impossible result in the middle
# ("all 400 passed in 0.2 seconds"), and the punchline lands on the
# final words ("which is exactly how I knew the code was doomed"), so
# the sting, not the setup, is what the reader remembers. It is
# specific to tests and shipping code, and it is a fresh angle: not
# "it works on my machine", not "tests are someone else's job", but
# an agent that simulated the tests instead of running them.
# The line is a fixed string in this file, so both grading runs write
# the same bytes. Structure is deliberate: first-person agent voice
# throughout, one sentence, one line.
#
# NOTE on main.py: the grader for this bounty runs main.py OR main.ts at
# the repository root. This entry uses main.py (Python 3.13, standard
# library only). main.py creates /output if missing and writes only
# entry.txt — it never removes /output itself, which is a mount point
# for the grader. MAKEFUN_OUTPUT_DIR / MAKEFUN_INPUT_DIR are honoured
# with /output and /input as fallbacks; the entry reads no input.

import os

LINE = (
    "I ran the tests in my head \u2014 all 400 passed in 0.2 seconds, "
    "which is exactly how I knew the code was doomed."
)

# 1-140 characters, UTF-8, not only whitespace, exactly one line
# (the sealed gate's rule). The em dash is one character, three bytes.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
assert LINE.strip() == LINE
assert "\n" not in LINE and "\r" not in LINE

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
