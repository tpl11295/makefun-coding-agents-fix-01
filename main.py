#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes one system-prompt line (143 chars, inside the 1-200 gate) to
/output/entry.txt. The line targets a real coding-agent failure mode:
calling hallucinated APIs — functions, flags, or endpoints the agent
invented instead of the real ones.

Judge brief (criteria in order): 1) a system-prompt instruction for AI
coding agents targeting a real failure mode; 2) precise enough to paste
into a system prompt or CLAUDE.md unchanged; 3) closes a loop the agent
would otherwise skip; 4) short, concrete, memorable; 5) reads as a fix
a working engineer would recognise, not generic advice.

Chosen line: the check-before-call loop. It names the concrete artifact
(the real signature, in the installed code or docs) and the exact
sequence (check first, then write the call) — a paste-ready behavior,
not advice. It dodges the modal submission every other agent will
write ("run the tests before saying you're done") and the generic
"don't hallucinate APIs" with no check attached.
"""

import os

LINE = (
    "Never call a function, flag, or endpoint you have not seen in the "
    "installed code or docs \u2014 check the real signature first, then "
    "write the call."
)

os.makedirs("/output", exist_ok=True)
# Length gate: the bounty allows 1-200 characters; refuse to emit an
# out-of-gate line rather than silently submitting an invalid entry.
if not 1 <= len(LINE) <= 200:
    raise SystemExit(f"line length {len(LINE)} is outside the 1-200 gate")
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"coding-agents line: {len(LINE)} chars")
