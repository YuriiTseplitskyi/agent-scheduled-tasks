# agent-scheduled-tasks

One skill for any coding agent: `skills/scheduled-tasks`, recipes for recurring tasks.

- Asked to set this up, connect or install it: follow [SETUP.md](SETUP.md).
- Asked to create one of the tasks right away: read `skills/scheduled-tasks/SKILL.md` and the recipe, then follow "Create a task".
- Asked to change it: the content lives only in `skills/`. `CLAUDE.md`, `GEMINI.md` and `.claude-plugin/` only point to it.
  Run `python -m unittest discover tests` after a change to the script.
- Never commit a user's data: filled-in prompts, state files, names, addresses, tokens.
