#!/usr/bin/env bash
set -euo pipefail

OUT_FILE="${1:-incident_logs.txt}"
docker compose logs --no-color buggy-app > "$OUT_FILE"
echo "Saved logs to $OUT_FILE"
