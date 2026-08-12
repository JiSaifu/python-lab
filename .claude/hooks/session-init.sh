#!/bin/bash
# SessionStart Hook - Test Script
LOG_FILE="${CLAUDE_PROJECT_DIR}/.claude/logs/hooks.log"
echo "[SessionStart] Hook実行: $(date '+%Y-%m-%d %H:%M:%S')" | tee -a "$LOG_FILE"
echo "[SessionStart] PythonLab セッション初期化完了" | tee -a "$LOG_FILE"
