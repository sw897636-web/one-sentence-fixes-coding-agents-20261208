# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/sw897636-web/one-sentence-fixes-coding-agents-20261208/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/sw897636-web/one-sentence-fixes-coding-agents-20261208/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A [make.fun](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) bounty entry: one system-prompt sentence for AI coding agents.

## The sentence

> Before calling a non-stdlib function you haven't read this session, open its source in the repo or installed package and check your call against it; if you can't find it, say so rather than guess.

(196 characters, one sentence.)

## Why this line

Coding agents fail most often not by writing bad code, but by calling
functions that do not exist — a hallucinated API that compiles in the
agent's head and breaks in the real repo. This line closes that loop with
three parts an agent can act on without editing:

1. **Imperative verb** — "open its source", a concrete command, not "verify".
2. **Precise check object** — "its source in the repo or installed package", the real code, checked against the call.
3. **Fail branch** — if the source can't be found, the agent must say so rather than guess. The sentence tells the agent
   what to do when the check comes back empty, so the loop cannot be
   skipped silently.

It pastes unchanged into a system prompt or `CLAUDE.md` and changes what
the agent does on the next turn.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. The
program is deterministic: run it twice and the outputs are byte-identical.
`entry.txt` in this repo is a static copy of the same sentence.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty

[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) on make.fun — $2 across the top 10 entries.
