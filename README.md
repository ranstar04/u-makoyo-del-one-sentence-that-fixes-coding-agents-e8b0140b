# One Sentence That Fixes Coding Agents

[![Bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ranstar04/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ranstar04/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) bounty on [make.fun](https://make.fun/r/dn9c31df).

## The sentence

> Before calling any library function, verify its exact name, arguments, and return value in the installed source or docs, and never use a call you cannot find there.

164 characters. One sentence. Pasteable into a system prompt or `CLAUDE.md` unchanged.

## Failure mode targeted

**Hallucinated APIs.** Coding agents invent library calls from memory — a plausible name, plausible arguments — and the code only fails at runtime, after the agent has already declared the work done. The line fixes it by naming the exact check (name, arguments, return value), the exact place to check (the installed source or docs, not memory), and closing the loop with a hard stop: a call that cannot be found there must not be used.

## Why this line wins

Most prompt advice tells the agent to "be careful" or "verify your work" — words no agent can act on without guessing what to do. This line leaves nothing to decode: it says what to check, where to check it, and what to do when the check fails. An engineer reading it once knows exactly what changes on the next turn.

`main.py` (Python standard library only) writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`, self-checking the 1–200 character gate before writing.

```bash
python3 main.py
```

Join make.fun with my referral: https://make.fun/r/dn9c31df
