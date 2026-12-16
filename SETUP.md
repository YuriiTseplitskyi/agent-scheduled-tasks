# Setup, for the agent

You were given the link to this repository and asked to set it up.

1. **Get the files.** Clone the repository to a temporary folder outside the project, or download it. "This project" below is the
   folder the user works in, never this repository. If access is refused, ask the user to sign in
   to the Git host; do not ask for a token.
2. **Copy the folder `skills/scheduled-tasks`** into the skills folder of your agent. Use the one for all projects, because scheduled
   tasks rarely belong to one project; use the project folder when the user asks for it or you may not write outside it.

   | Agent | All projects | This project |
   |---|---|---|
   | Claude Code | `~/.claude/skills/` | `.claude/skills/` |
   | Codex | `~/.agents/skills/` | `.agents/skills/` |
   | Gemini CLI, Antigravity CLI | `~/.agents/skills/` | `.agents/skills/` |
   | Cursor (Grok Build) | `~/.agents/skills/` | `.agents/skills/` |
   | Any other | your skills folder, or `~/.agents/skills/` | `.agents/skills/` |

   A folder with the same name exists: show the difference and ask before replacing it.
   Claude Code asks the user before it writes into `.claude/`. If the write is refused, say which folder to allow and stop.
   No skills support: skip the copy, keep the clone, and read `skills/scheduled-tasks/SKILL.md` directly.
3. **Check.** `python <skills folder>/scheduled-tasks/scripts/in_window.py` prints `run` (Python 3.9 or newer; on some systems
   the command is `python3`).
4. **Tell the user** what was copied and where, that a new session may be needed to see the skill, which scheduler this agent has
   ([docs/agents.md](docs/agents.md)), and the five recipes to choose from.
5. **Create a task only when the user picks a recipe:** follow "Create a task" in the skill.

Limits: during setup change only the skills folder. Do not touch global settings or permissions, create scheduled tasks,
read mail or send messages.

**Undo:** delete the copied folder. Scheduled tasks are deleted in the scheduler that runs them.

**Claude Code as a plugin** (updates with one command, works in all projects):

```
/plugin marketplace add <the repository link>
/plugin install agent-scheduled-tasks@agent-scheduled-tasks
```

**Gemini CLI from Git:** `gemini skills install <the repository link> --path skills/scheduled-tasks`.
