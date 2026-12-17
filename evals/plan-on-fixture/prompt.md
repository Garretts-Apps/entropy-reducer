---
description: "Plan-only run on the fixture: every phase's agents are dispatched; the apply set holds the dead function and the duplicate helper, and leaves out export_ndjson (reached only through getattr) and the render pair (whose markup differs); the plan names the unittest command."
runs: 1
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, TodoWrite, "Bash(git:*)", "Bash(wc:*)", "Bash(diff:*)"]
---

/entropy-reducer:reduce-entropy . --plan-only
