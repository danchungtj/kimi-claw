#!/bin/bash
# progress-watchdog.sh - Sends periodic progress updates for long tasks

TASK_NAME="$1"
ACTION="$2"
STATE_FILE="/tmp/progress_notifier_state"
PID_FILE="/tmp/progress_notifier_pid"

start_notifier() {
    if [ -z "$TASK_NAME" ]; then
        echo "Usage: $0 start [task-name]"
        exit 1
    fi
    
    # Stop any existing notifier
    stop_notifier 2>/dev/null
    
    # Create state file
    echo "{\"task\": \"$TASK_NAME\", \"start_time\": $(date +%s), \"last_notify\": $(date +%s)}" > "$STATE_FILE"
    
    # Start background process that sends messages every 60 seconds
    (
        while true; do
            sleep 60
            if [ -f "$STATE_FILE" ]; then
                START_TIME=$(cat "$STATE_FILE" | grep -o '"start_time": [0-9]*' | awk '{print $2}')
                CURRENT_TIME=$(date +%s)
                ELAPSED=$((CURRENT_TIME - START_TIME))
                MINUTES=$((ELAPSED / 60))
                
                TASK=$(cat "$STATE_FILE" | grep -o '"task": "[^"]*"' | cut -d'"' -f4)
                
                if [ $MINUTES -ge 1 ]; then
                    echo "⏳ Still working on $TASK... ($MINUTES minute$( [ $MINUTES -ne 1 ] && echo 's' ))"
                fi
            fi
        done
    ) &
    
    echo $! > "$PID_FILE"
    echo "✅ Progress notifier started for: $TASK_NAME"
}

stop_notifier() {
    if [ -f "$PID_FILE" ]; then
        kill $(cat "$PID_FILE") 2>/dev/null
        rm -f "$PID_FILE"
    fi
    rm -f "$STATE_FILE"
    echo "✅ Progress notifier stopped"
}

case "$ACTION" in
    start)
        start_notifier
        ;;
    stop)
        stop_notifier
        ;;
    status)
        if [ -f "$STATE_FILE" ]; then
            cat "$STATE_FILE"
        else
            echo "No active task"
        fi
        ;;
    *)
        echo "Usage: $0 [task-name] {start|stop|status}"
        exit 1
        ;;
esac
