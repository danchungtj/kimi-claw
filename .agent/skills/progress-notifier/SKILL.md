---
name: progress-notifier
description: Send periodic status updates during long-running tasks. Use when the user is on mobile and needs visibility into ongoing work.
trigger: manual
priority: P1
---

# Progress Notifier

> Sends periodic "in progress" messages to keep the user informed during long tasks, especially useful when accessing via mobile app.

## Usage

Activate when starting a long task (est. >2 minutes):

```bash
# Start progress notifications
echo "TASK_START:$(date +%s):[task-name]"

# Every minute, this will send:
# "⏳ Still working on [task-name]... (X minutes elapsed)"
```

Deactivate when done:

```bash
# Stop progress notifications
echo "TASK_END:$(date +%s):[task-name]"
```

## Cron Pattern

**Job:** `progress-check`
- **Frequency:** Every 60 seconds while task is active
- **Condition:** Check for active task marker
- **Action:** Send progress message if task running >60s

## Messages

| Time | Message |
|------|---------|
| 1 min | ⏳ Still working on [task]... (1 minute) |
| 2 min | ⏳ Still working on [task]... (2 minutes) |
| 5 min | ⏳ Still working on [task]... (5 minutes) - taking longer than expected |
| 10 min | ⏳ Still working on [task]... (10 minutes) - may want to check status |

## Implementation

Store active task in `/tmp/active_task`:
```json
{
  "task": "name-of-task",
  "start_time": 1772888888,
  "last_update": 1772888948
}
```

Cron reads this file and sends updates based on elapsed time.
