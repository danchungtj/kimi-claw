---
name: progress-notifier
description: Send periodic status updates during long-running tasks. Use when a task will take >5 minutes and the user needs visibility.
trigger: manual
priority: P1
---

# Progress Notifier

> Sends periodic "still working" messages during long tasks. Only active when explicitly started for a specific task.

## Usage

**I will activate this myself** when starting a long task (estimated >5 minutes). You don't need to do anything.

When active, you'll receive updates every 5 minutes:
- "⏳ Still working on [task]... (5 minutes)"
- "⏳ Still working on [task]... (10 minutes)"
- etc.

**No notifications when:**
- No task is running
- Cron jobs are executing
- Short tasks (<5 minutes)

## How It Works

1. I detect a long-running task starting
2. I set a timer for 5 minutes
3. At 5 min intervals, I send you a brief update
4. When the task completes, updates stop automatically

## Example Messages

| Elapsed | Message |
|---------|---------|
| 5 min | ⏳ Still working on [analyzing codebase]... (5 minutes elapsed) |
| 10 min | ⏳ Still working on [analyzing codebase]... (10 minutes elapsed) |
| 15+ min | ⏳ Still working on [analyzing codebase]... (15 minutes elapsed) |

## Design Principle

**Silent by default, vocal when working.**

No polling. No spam. Only updates when there's actual work in progress that you should know about.
