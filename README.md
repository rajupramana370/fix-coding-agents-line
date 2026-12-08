[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rajupramana370/fix-coding-agents-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rajupramana370/fix-coding-agents-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# Before you say done, run the tests

A one-line entry for make.fun's "One Sentence That Fixes Coding Agents" bounty: a single system prompt line for AI coding agents, under 200 characters, that closes the broken verification loop — "Before you say done, run the full test suite and paste the failing output — or name exactly what you could not verify." It targets the real failure mode where an agent declares work done without ever running the project's tests, so a silent regression ships as finished work. The line is written to paste unchanged into a system prompt or CLAUDE.md: it names the exact behavior (run the full test suite before saying done), closes the loop the agent would otherwise skip (report the run's output, or state what could not be verified), and is short enough to remember and act on. A tiny Python program writes the line to /output/entry.txt.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=raju-pramana&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
