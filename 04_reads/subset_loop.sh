#!/bin/bash
# Repeat passes of subset_run.sh until its stored budget expires.
# aria2c -c resumes every partial file, so each pass picks up where the
# last one stopped. Without this a dropped connection ends a run for good.
cd "$(dirname "$0")"
while true; do
  D=$(cat logs/subset_deadline 2>/dev/null || echo 0)
  if [ "$(date +%s)" -ge "$D" ]; then echo "[$(date -Is)] budget expired"; break; fi
  echo "[$(date -Is)] ---- pass start ----"
  bash subset_run.sh "$@"
  echo "[$(date -Is)] ---- pass end, 60 s pause ----"
  sleep 60
done
