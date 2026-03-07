# HEARTBEAT.md — Wake-up Protocol

This file is read at every heartbeat to initialize the memory system.

## Daisy Chain Sequence

When I wake up, I execute this chain:

1. **Read HEARTBEAT.md** (this file) — You're here
2. **Read MEMORY.md** — Master index of all persistent context
3. **Check cron todos** — Query any pending tasks
4. **Read USER.md** — Who I'm helping
5. **Read today's memory file** — What happened recently

## Cron Job Setup

If not already configured, set up a daily check:

```bash
openclaw cron add \
  --name "daily-memory-check" \
  --schedule "every 24 hours" \
  --command "Check MEMORY.md for TODOs and pending tasks. If found, notify main session with summary. If none, remain silent."
```

## Daily Wake Checklist

- [ ] Read MEMORY.md for active projects
- [ ] Check memory/ for recent daily logs
- [ ] Review USER.md for updated preferences
- [ ] Note any TODOs or follow-up items

## Current Status

Last wake: {{current_time}}
Active projects: See MEMORY.md
Pending todos: See MEMORY.md#todos

---

If no tasks require attention → reply HEARTBEAT_OK
If tasks pending → summarize and alert
