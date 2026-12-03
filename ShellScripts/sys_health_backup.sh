#!/bin/bash

TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
LOG_FILE="health_report_$TIMESTAMP.log"
BACKUP_DIR="backup_$TIMESTAMP"

echo "=== System Health Report ($TIMESTAMP) ===" > "$LOG_FILE"
echo "User: $(whoami)" >> "$LOG_FILE"
echo "Memory Usage:" >> "$LOG_FILE"
free -h >> "$LOG_FILE"
echo "Disk Usage:" >> "$LOG_FILE"
df -h / >> "$LOG_FILE"

mkdir -p "$BACKUP_DIR"
cp -r ../Linux "$BACKUP_DIR/"
echo "Backup of ../Linux completed into $BACKUP_DIR" >> "$LOG_FILE"

echo "Done! Report saved to $LOG_FILE"
cat "$LOG_FILE"
