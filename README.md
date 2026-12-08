# one-sentence-coding-agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Mitselwixel/one-sentence-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Mitselwixel/one-sentence-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One sentence for AI coding agents that fixes over-engineering — the failure mode where an agent generalises for callers that do not exist yet, burning context and complexity on speculative abstractions. The entry writes this single system-prompt line to `/output/entry.txt`:

> Do not build for a second caller: ship only what this change's caller needs, and name what you left out instead of generalizing it in advance.

It is 142 characters, paste-ready for a system prompt or `CLAUDE.md` unchanged. It names the behaviour precisely (build only for the caller that exists), and it closes the loop the agent would otherwise skip: instead of silently generalising, the agent must state what it left out, so the missing work stays visible and reviewable rather than hidden inside speculative code.

## Run it

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt` (stdlib only, no dependencies).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
