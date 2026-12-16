# Weekly infrastructure audit

**Purpose:** find out whether the agent setup (instruction files, skills, hooks, scheduled tasks, connectors, memory) works, and which
rules the agents broke, before the same mistake repeats.

**When:** once a week, early on the first workday, for the previous seven full days. Late run: still useful the same day, skip after it.

**Ask once:** where the rules are, which projects and repositories count, where the report goes.

**Inputs:** session transcripts and logs of the week, instruction files, skills, hook configuration and logs, the scheduler's run history,
pull requests and commits, the task tracker, last week's report.

**Steps**

1. Late-run check.
2. List the rules that can be checked, each with a way to check it and the day it took effect. A break before that day is not a break.
3. Check with scripts, not by reading everything: transcripts are long. Keep the scripts and extend them when a rule is added.
   - Rules: text that must not be in commits, merges to the main branch, deletions or messages without a yes, work outside the chat's own task.
   - Hooks: how often each ran, refused, failed; whether a chat went around a refusal; hooks that never ran.
   - Skills: used, not loaded when they applied, steps skipped, paths and tools named in them that no longer exist.
   - Scheduled tasks: late, failed, doubled, stopped on a permission, wrong model.
   - Connectors and tools: errors by type, blind retries, lost access.
   - Memory and knowledge: entries that are out of date, double, or contradict a rule.
4. Open the evidence of every serious finding. Drop false alarms and count them.
5. Compare with last week: new, repeated, gone.
6. Propose fixes ranked by effect. A rule broken twice becomes an automatic check; a rule nobody needs is removed.

**Output:** the main finding first; breaks with date, chat, rule and evidence; a line per component: works, does not work, not used this week;
the top three fixes; what was not checked.

**Must not:** change rules, hooks, skills, settings or tasks, delete memory, message other people, copy secrets or private text into the report.
Fixes are applied in a normal chat after the user's yes.

**Adapt:** start with three rules and one script; a small setup needs it once a month.
