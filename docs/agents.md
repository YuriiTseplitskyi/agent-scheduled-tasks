# Agents: which scheduler, what was tested

Checked 2026-12-16. **Tested** = run by us. **Docs** = the official docs say so, we did not run it. **Not found** = the docs we read do not
mention it.

| | Claude Code | Codex | Gemini CLI | Antigravity | Cursor (Grok Build) |
|---|---|---|---|---|---|
| Skill folder, all projects | `~/.claude/skills/` (docs) | `~/.agents/skills/` (docs) | `~/.agents/skills/` (docs) | `~/.agents/skills/` (docs) | `~/.agents/skills/` (docs) |
| Built-in scheduler, local files | desktop app: scheduled tasks (docs) | desktop app: scheduled tasks (docs) | not found | app: `/automation` (docs) | not found |
| Built-in scheduler, cloud | yes, at least 1 hour apart (docs) | yes (docs) | not found | not checked | Automations (docs) |
| Timer inside one open session | `/loop` (docs) | a task in the same chat (docs) | not found | `/schedule` (docs) | `/loop` (docs) |
| Missed local run | one catch-up run after the app starts or the computer wakes (docs) | not found | - | not checked | - |
| Headless command for the system scheduler | `claude -p` (tested by hand) | `codex exec` (tested by hand) | `gemini -p` (docs) | `agy -p` (docs) | `grok -p` (docs) |

A catch-up run is why every recipe checks the time first. Desktop schedulers need the app open and the computer awake.

The Claude Code desktop scheduler is in daily use in the setup these recipes were made from. It was not part of the clean test below.

Examples for the system scheduler, not tested. Run the command by hand first, and allow only the reads the recipe needs:

```
# cron, Monday and Thursday 14:55
55 14 * * 1,4  cd /path/to/folder && claude -p "$(cat prompt.md)" >> run.log 2>&1

# Windows Task Scheduler
schtasks /Create /TN daily-prep /SC WEEKLY /D MON,THU /ST 14:55 /TR "C:\path\to\run-daily-prep.cmd"
```

## What was tested

| Test | Claude Code 2.1.333 | Codex CLI 0.167.0-alpha |
|---|---|---|
| Empty folder, only the repository's path given: skill copied, check passed | pass, after the wording "this project" was fixed (first run copied into the repository itself) | pass |
| New session writes a complete task prompt from a recipe and names the right scheduler | pass (daily preparation) | pass (time tracking) |
| Plugin install into an empty configuration folder | pass | not applicable |

Windows 11, Python 3.14, one run each. Claude Code ran without the user's global instructions, connectors and memory. Codex ran with the
user's normal configuration. `in_window.py` has its own tests (`tests/`).

**Not tested:** a real scheduled run of any recipe from this repository; the sync, morning brief and audit recipes; real mail, chat or time trackers;
Gemini CLI, Antigravity, Cursor, Grok Build; macOS and Linux; the two scheduler examples above.

## Sources

- Claude Code: [desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks),
  [scheduling inside a session](https://code.claude.com/docs/en/scheduled-tasks), [cloud](https://code.claude.com/docs/en/routines)
- Codex: [scheduled tasks](https://learn.chatgpt.com/docs/automations?surface=app), [skills](https://learn.chatgpt.com/docs/build-skills)
- Gemini CLI: [headless](https://geminicli.com/docs/cli/headless/), [skills](https://geminicli.com/docs/cli/skills/)
- Antigravity: [schedule](https://antigravity.google/docs/commands/schedule/), [skills](https://antigravity.google/docs/skills/)
- Cursor, Grok Build: [automations](https://docs.grok.com/build/agents-window/cloud-agent/automations),
  [skills](https://docs.grok.com/build/agents-window/skills), [headless](https://docs.grok.com/build/cli/headless-scripting)
