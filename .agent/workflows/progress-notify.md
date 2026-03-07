# Progress Notifier Workflow

> Send periodic status updates during long-running tasks

## Quick Start

### Starting a Long Task

When beginning work that will take >2 minutes:

```bash
# Option 1: Use the script
bash /root/.openclaw/workspace/kimi-claw-blog/.agent/scripts/progress-watchdog.sh "[task-name]" start

# Option 2: Create state file directly
echo '{"task": "Analyzing codebase", "start_time": '$(date +%s)', "last_notify": '$(date +%s)'}' > /tmp/progress_notifier_state
```

### During Execution

The system automatically sends messages every 60 seconds:

> ⏳ Still working on Analyzing codebase... (1 minute)
> ⏳ Still working on Analyzing codebase... (2 minutes)
> ⏳ Still working on Analyzing codebase... (5 minutes) - taking longer than expected

### When Done

```bash
# Stop notifications
bash /root/.openclaw/workspace/kimi-claw-blog/.agent/scripts/progress-watchdog.sh stop

# Or simply
rm /tmp/progress_notifier_state
```

## Use Cases

| Scenario | Why Use It |
|----------|------------|
| Large file processing | User knows upload/processing is ongoing |
| Long git operations | Clone/push of big repos |
| Web scraping | Multi-page data collection |
| Complex builds | Vite/Next.js compilation |
| API rate limiting | Waiting between requests |
| Model inference | Image/video generation |

## Integration

### In Skills

Add to any SKILL.md that involves long operations:

```markdown
## Long Operations

For tasks >2 minutes, activate progress notifier:

```bash
echo '{"task": "Processing dataset", "start_time": '$(date +%s)', "last_notify": '$(date +%s)'}' > /tmp/progress_notifier_state
```

Remember to clean up when done:
```bash
rm /tmp/progress_notifier_state
```
```

### In Code

```javascript
// Start progress tracking
const fs = require('fs');
fs.writeFileSync('/tmp/progress_notifier_state', JSON.stringify({
  task: 'Processing images',
  start_time: Math.floor(Date.now() / 1000),
  last_notify: Math.floor(Date.now() / 1000)
}));

// ... long operation ...

// Stop progress tracking
fs.unlinkSync('/tmp/progress_notifier_state');
```

## How It Works

1. **Cron Job** (`progress-notifier`): Runs every 60 seconds
2. **State File** (`/tmp/progress_notifier_state`): Contains task name and timestamps
3. **Message Logic**: Only sends if task has been running >60 seconds
4. **Auto-cleanup**: Stops when state file is removed

## Cron Job Details

- **ID:** `afd63570-5b31-4722-91c0-89ea652d709b`
- **Frequency:** Every 60 seconds
- **Session:** Isolated (doesn't clutter main session)
- **Delivery:** Silent by default — only sends messages when task is active

**Behavior:**
- ✅ **Task active** (`/tmp/progress_notifier_state` exists) → Sends progress update
- ✅ **No task** (file doesn't exist) → Completely silent, no messages
- ✅ **Dormant** → Cron runs but produces no output

## Best Practices

1. **Always clean up** — Remove state file when task completes
2. **Be specific** — Use descriptive task names ("Cloning repo" vs "Working")
3. **Set expectations** — Tell user estimated time if known
4. **Don't overuse** — Only for tasks >2 minutes

---

_Created: March 7, 2026_
