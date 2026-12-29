#!/usr/bin/env bash
# Record the long-read deposits as permanently unassemblable, WITH their cause.
# These pass every filter in the retrieval - they are KpSC, from the right
# countries, deposited as reads, and download and validate cleanly. Platform
# is not a field the ENA query selects on, so nothing distinguishes them until
# the assembler aborts. Recorded as ASSEMBLY_FAILED so the runner does not
# retry them, with the reason in the note column.
cd "$(dirname "$0")" || exit 1
LOG=logs/subset_outcomes.tsv
JOBS=../subset_jobs.tsv
cp "$LOG" "logs/subset_outcomes_PRE_LONGREAD_$(date +%Y%m%d_%H%M%S).tsv"

while read -r RUN MED; do
  [ -n "$RUN" ] || continue
  INFO=$(awk -F'\t' -v r="$RUN" '$1==r{print $2"\t"$5"\t"$6; exit}' "$JOBS")
  S=$(echo "$INFO" | cut -f1); C=$(echo "$INFO" | cut -f2); D=$(echo "$INFO" | cut -f3)
  B=$(du -sb "fastq/$RUN" 2>/dev/null | cut -f1); B=${B:-0}
  grep -v -E "^$RUN	" "$LOG" > /tmp/lr.$$ && mv /tmp/lr.$$ "$LOG"
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$RUN" "${S:-NA}" "${C:-NA}" "${D:-NA}" \
    "ASSEMBLY_FAILED" "long-read deposit, median ${MED} bp; short-read assembler cannot process" "$B" >> "$LOG"
  echo "recorded $RUN  ${C:-?} / ${D:-?}  median ${MED} bp"
done <<'RUNS'
ERR8007839 2582
ERR8007866 5338
SRR33251907 2980
SRR33251911 2640
RUNS
echo
echo "these four will no longer be retried; the reason is in the note column"
