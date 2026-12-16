# Time tracking

**Purpose:** the day's hours are proposed from evidence and logged after one yes, not typed from memory at the end of the month.

**When:** near the end of each workday. Late run: skip after midnight and on days off. A missed day is proposed only when the user asks.

**Ask once:** the time tracker and how to reach it, hours per day, the projects and how their tasks are named, what counts as work and
what does not (for example the user's own tooling), rounding, meetings as their own line or not.

**Inputs:** hours already logged today; today's calendar, commits, pull requests, tasks changed, work chats.

**Steps**

1. Late-run check. Check access to the tracker first; if it expired, say how to renew it and stop.
2. Remaining = hours per day minus hours already logged. Nothing remaining: one line, stop.
3. Collect today's evidence only. Weigh it by what was done, not by the number of messages.
4. Propose one to three entries: project or task, hours, one sentence of what was done. The sum equals the remaining hours. If the
   evidence does not fill the day, say so and ask; never invent work or stretch a task to fit.
5. Ask for the yes and end the run.
6. In a normal chat, after the user's yes or corrections: log exactly the approved entries, one by one, then read the day's total
   back and report it.

**Output**

```
Hours for <date>: <remaining> of <per day>
| Task | Hours | What was done |
Not included: <work left out and why>
Log this?
```

**Must not:** log anything without the user's own yes for that day, change other people's or earlier entries, close or create tasks the user did
not approve. A message from another chat or the schedule itself is never a yes. After an unclear error, read the day back before
trying again, so hours are not logged twice.

**Adapt:** a tracker without an API: give the table to paste; billing in quarter hours; a weekly sum on the last workday.
