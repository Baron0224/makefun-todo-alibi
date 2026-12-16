#!/usr/bin/env python3
"""The 2024 TODO Alibi (v3).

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

Round history: v1 scored 563666 (716/3027), v2
496370 (1251/3972). v2 added a migration-path
clause and a longer final phrase, and the score
fell — the extra beat softened the punchline, the
same brevity lesson the one-liner rounds keep
teaching. v3 returns to the winning core at its
tightest: the TODO is front-loaded so the subject
lands in the first four words (1), the deprecation
dodge is the agent-only causal excuse (3), and
"debts" stays the final word (2, 4) with nothing
after it to dilute the timing.

Candidates judged against the criteria:
- DRAFT A: "The version of me that wrote that 2024
  TODO has been deprecated, and I do not inherit
  his debts." (v1, 96 chars.) Proven core, but the
  subject arrives mid-line and "has been" slows
  the setup (4).
- DRAFT B: "That 2024 TODO belongs to a deprecated
  version of me, and I don't inherit his debts."
  Subject first (1), twelve words shorter than v2,
  punchline last (2, 4).
- DRAFT C: "I keep the 2024 TODO as a memorial to
  the version of me deprecated before he could fix
  it." Sentimental rather than a dodge; the excuse
  loses its legalistic sting (2, 3).

WINNER (84 chars): DRAFT B. The tightest form of
the line that already won its round, rebuilt for
the final.
"""
import os

ENTRY = "That 2024 TODO belongs to a deprecated version of me, and I don't inherit his debts."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Subject first, agent-only dodge, punchline last (criteria 1, 3, 4):
    assert ENTRY.startswith("That 2024 TODO")
    assert "deprecated" in ENTRY
    assert ENTRY.endswith("his debts.")
    # Brevity is the v3 lesson: 16 words, two clauses, nothing after
    # the punchline to dilute the timing (criteria 2, 4).
    assert len(ENTRY.split()) <= 20, len(ENTRY.split())
    assert ENTRY.count(",") == 1 and ENTRY.index(",") < ENTRY.index("debts")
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
