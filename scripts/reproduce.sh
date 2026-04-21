#!/usr/bin/env bash
set -euo pipefail

URL="${1:-http://localhost:5007/process}"
COUNT="${2:-50}"

ok=0
fail=0

for i in $(seq 1 "$COUNT"); do
  code=$(curl -s -o /tmp/resp.json -w "%{http_code}" "$URL")
  if [ "$code" = "200" ]; then
    ok=$((ok+1))
  else
    fail=$((fail+1))
    echo "Failure #$fail on request $i"
    cat /tmp/resp.json
    echo
  fi
done

echo "Total requests: $COUNT"
echo "Success: $ok"
echo "Failures: $fail"
