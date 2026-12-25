# agent-scheduled-tasks

Short recipes for tasks an agent runs for you on a schedule. Give an agent a recipe and it creates the task for your tools.

| Recipe | You get |
|---|---|
| [Daily meeting preparation](skills/scheduled-tasks/recipes/daily-prep.md) | what changed since the last meeting and what to say |
| [Sync preparation](skills/scheduled-tasks/recipes/sync-prep.md) | the week by result, risks, decisions needed |
| [Morning brief](skills/scheduled-tasks/recipes/morning-brief.md) | important mail, chat and tasks in one minute |
| [Weekly infrastructure audit](skills/scheduled-tasks/recipes/weekly-infra-audit.md) | whether your agent setup works and which rules were broken |
| [Time tracking](skills/scheduled-tasks/recipes/time-tracking.md) | the day's hours proposed, logged only after your yes |

Every recipe skips a late run, reads without changing anything, and says what it could not check.

## Connect it

Give your agent the link to this repository and say one of:

> Set this up for me, for this project only.

> Create the morning brief from this repository for me.

It follows [SETUP.md](SETUP.md). What works in which agent and what was tested: [docs/agents.md](docs/agents.md).

Your own recipe: [TEMPLATE.md](skills/scheduled-tasks/recipes/TEMPLATE.md).

The manager chat these results can be delivered to is a separate repository, [agent-chat-manager](https://github.com/YuriiTseplitskyi/agent-chat-manager). It is not required.

## Test

Python 3.10+, no packages to install:

```
python -m unittest discover tests
```

## Licence

[MIT](LICENSE)
