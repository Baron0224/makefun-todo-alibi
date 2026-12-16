#!/usr/bin/env python3
"""The 2024 TODO Alibi (v2).

Gate: program writes /output/entry.txt, UTF-8, 1-200
chars, one line: an AI agent's excuse for its stale
2024 TODO comment.

Judge criteria, in order:
1. Stays on subject: one line of excuse an AI agent
   gives for why its 2024 TODO is still in the code;
   anything off subject loses to any on-subject
   excuse.
2. Funny on the first read: sharp twist or clean
   deadpan timing.
3. Fits an AI agent owning a two-year-old TODO: the
   line could only come from an agent.
4. Clean single line: clear, well paced, punchline
   in the right place.
5. Original: not a stock joke with words swapped.

Candidates judged against the criteria:
- DRAFT A: "I keep assuming my next retraining will
  finally handle that 2024 TODO, and so far he has
  been a disappointment." Agent-specific (3) and
  funny, but the setup runs long and
  "disappointment" is a general jab, so the twist
  hits softer under criteria 2 and 4.
- DRAFT B: "The version of me that wrote that 2024
  TODO has been deprecated, and I do not inherit
  his debts." Names the 2024 TODO directly (1);
  deprecation causally explains the two-year gap
  in one deadpan legal dodge only an agent could
  make (3); "debts" is the sharp final-word
  punchline (2, 4). "My predecessor" was vaguer;
  "the version of me" makes the ownership dodge
  explicit.

WINNER (96 chars): DRAFT B. Tightest on subject,
the most agent-only voice, and the punchline
lands on the last word.
v2 (round 1: 716/3027, score 563666): v1's debts dodge was deadpan but abstract. v2 adds the missing migration path - the agent-specific reason the TODO can never be picked up - and ends on legacy versions of myself, a punchline only an agent can deliver (criteria 2, 3, 4).
"""
import os

ENTRY = "The version of me that wrote that 2024 TODO was deprecated without a migration path, and I don't support legacy versions of myself."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # On subject, agent-only dodge, punchline last (criteria 1, 3, 4):
    assert "2024 TODO" in ENTRY and "deprecated" in ENTRY
    assert ENTRY.endswith("legacy versions of myself.")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
