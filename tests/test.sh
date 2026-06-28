#!/usr/bin/env bash
set -euo pipefail

LOGS_DIR=/logs/verifier
mkdir -p "$LOGS_DIR"

pytest /tests/test_outputs.py -v \
    --tb=short \
    --json-report \
    --json-report-file="$LOGS_DIR/ctrf.json"

STATUS=$?

if [ $STATUS -eq 0 ]; then
    echo "1" > "$LOGS_DIR/reward.txt"
else
    echo "0" > "$LOGS_DIR/reward.txt"
fi

# Verifier process always exits 0; reward.txt encodes pass/fail
exit 0
