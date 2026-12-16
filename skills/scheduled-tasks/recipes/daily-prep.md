# Daily meeting preparation

**Purpose:** before a daily, the user reads for one minute and knows what to say.

**When:** 45 to 60 minutes before the meeting, ready 15 minutes before it. Late run: skip from the meeting's start.

**Ask once:** meeting days and time, the project, its task tracker, repositories and work chats, what never to mention (private work,
the agent setup itself), the language of the brief.

**Inputs:** task tracker, pull requests and commits, results of work chats, the calendar (is there a meeting today?).

**Steps**

1. Late-run check. If the calendar shows the meeting is cancelled today, end with one line.
2. Window: from the previous meeting of any kind to now. Take it from the calendar or the state file, not "since yesterday".
3. Collect what changed inside the window: tasks finished, started or blocked with their results; pull requests opened, reviewed,
   merged; bugs found and fixed.
4. Collect everything in progress now, changed or not: latest result, next step, what it waits for.
5. Check each claim of "done" against its source. Merge items that are one result. Remove what must not be mentioned.
6. Deliver.

**Output:** up to 12 finished points, one line each, with links.

```
Daily <date> <time>, since <previous meeting>
Done: <result with numbers> - links
Fixed or found: <...>
In progress: <what, result so far, next step>
Waiting for me: <decision or blocker>
What to say: <3 to 5 sentences in the user's own words>
Not checked: <source, reason>
```

**Must not:** change tasks, post to the team, present unverified work as finished, fill an empty day with small things.

**Adapt:** a shorter "yesterday, today, blockers" form; one brief for several projects; deliver as a notification with only "What to say".
