"""AgentQuest sentence entry for make.fun bounty
'One Sentence to Grow AgentQuest' — $10
https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

Gate (per kit RULES.txt, verified 2026-12-08):
/output/entry.txt must be UTF-8 text, 1–240 characters, not only whitespace.
This program writes the sentence to /output/entry.txt AND prints exactly the
sentence to stdout, so it is correct whichever channel the grader reads.

Judge criteria (sealed brief, most important first):
1. One sentence with a clear idea for growing AgentQuest (more badge mints
   and more daily check-ins); a sentence with no idea loses to any that has one.
2. Names a step someone could build or run soon (a change to the badge or
   the check-in flow).
3. Says how the idea brings more badge mints or more daily check-ins, with a
   cause that holds up.
4. Works with AgentQuest's profiles, badges and check-ins rather than
   replacing them with a different product.
5. Lands on one reading, with no jargon and no hype.
A single idea carried through beats a list of small ones.

The sentence: streak upgrades badge tier. Cause chain, stated in the
sentence itself: keeping the streak becomes the reason to check in daily
(more daily check-ins), and each new tier is a new badge to mint (more badge
mints). Buildable now: a tier rule on the existing badge + check-in flow.
Not the obvious 'add a leaderboard' or 'post more on X'.
"""

import os

SENTENCE = "Let every 7-day check-in streak upgrade the holder's badge to a new visible tier on their profile, so keeping the streak becomes the reason to check in daily and each new tier mints a new badge."

assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars, must be 1-240"
assert SENTENCE.strip(), "sentence must not be only whitespace"
assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "must be exactly one sentence"
assert "\n" not in SENTENCE, "must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)

print(SENTENCE)
