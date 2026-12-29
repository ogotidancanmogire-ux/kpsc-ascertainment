#!/usr/bin/env bash
# Current state of the subset test.
#
# subset_outcomes.tsv accumulates one row per run PER PASS, so counting rows
# overstates everything: a run that failed to download twice and then
# assembled contributes three rows. This takes the LAST row for each run,
# which is that run's state now.
cd "$(dirname "$0")" || exit 1
LOG=logs/subset_outcomes.tsv
[ -s "$LOG" ] || { echo "no outcomes recorded yet"; exit 0; }

# count real accessions, so a header line (or its absence) cannot shift the total
TOTAL=$(grep -coE '^[EDS]RR[0-9]+' ../subset_jobs.tsv 2>/dev/null)
[ "${TOTAL:-0}" -gt 0 ] || TOTAL=54

echo "=== subset test: state of each run now ==="
awk -F'\t' 'NR>1 && $1!="" {state[$1]=$5} END{
  for (r in state) c[state[r]]++
  n = 0
  for (k in c) { printf "  %-18s %3d\n", k, c[k]; n += c[k] }
  printf "  %-18s %3d\n", "(no row yet)", '"$TOTAL"' - n
}' "$LOG" | sort -k2 -rn

DONE=$(awk -F'\t' 'NR>1 && $1!="" {s[$1]=$5} END{n=0; for (r in s) if (s[r] ~ /^ASSEMBLED/) n++; print n}' "$LOG")
printf "\nassembled: %s of %s  (%d%%)\n" "$DONE" "$TOTAL" "$((DONE * 100 / TOTAL))"

# budget
D=$(cat logs/subset_deadline 2>/dev/null || echo 0)
NOW=$(date +%s)
if [ "$D" -gt "$NOW" ]; then
  LEFT=$(( (D - NOW) / 3600 ))
  echo "budget:    ${LEFT} h remaining (expires $(date -d "@$D" '+%a %d %b %H:%M'))"
else
  echo "budget:    EXPIRED - the loop has stopped"
fi

# is it actually running?
if pgrep -f subset_loop.sh >/dev/null 2>&1; then
  echo "loop:      running (pid $(pgrep -f subset_loop.sh | head -1))"
elif pgrep -f subset_run.sh >/dev/null 2>&1; then
  echo "loop:      single pass running, no loop"
else
  echo "loop:      NOT RUNNING - restart with: (setsid bash subset_loop.sh &)"
fi

# what it is doing this minute
RECENT=$(ls -t logs/*.log 2>/dev/null | head -1)
if [ -n "$RECENT" ]; then
  AGE=$(( ($(date +%s) - $(stat -c %Y "$RECENT")) / 60 ))
  echo "last wrote: $(basename "$RECENT" .log), ${AGE} min ago"
fi

# anything stuck permanently
STUCK=$(awk -F'\t' 'NR>1 && $1!="" {s[$1]=$5} END{for (r in s) if (s[r]=="ASSEMBLY_FAILED") print r}' "$LOG")
[ -n "$STUCK" ] && { echo; echo "locked out by ASSEMBLY_FAILED (will not retry):"; echo "$STUCK" | sed 's/^/  /'; }
exit 0
