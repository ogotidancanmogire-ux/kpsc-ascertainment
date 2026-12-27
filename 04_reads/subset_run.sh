#!/bin/bash
# Stratified subset test of the read-only records.
#
# Logs three outcomes separately, as the supervisor asked:
#   DOWNLOADED / ASSEMBLED  - succeeded
#   DOWNLOAD_FAILED         - transfer did not complete (retried on rerun)
#   ASSEMBLY_FAILED         - reads obtained, shovill failed (permanent)
# Records never reached are simply absent from the log and are reported
# as "not attempted" against subset_jobs.tsv.
#
# Resumable: aria2c -c continues partial files, and finished runs are
# skipped, so this can be stopped and restarted freely.
#
# Usage, from 04_reads/:   bash subset_run.sh [../subset_jobs.tsv]
set -u
cd "$(dirname "$0")"
JOBS="${1:-../subset_jobs.tsv}"
RAM=6
CPUS=6

mkdir -p fastq asm logs
LOG=logs/subset_outcomes.tsv
[ -f "$LOG" ] || printf "run\tsample\tctry\tdesign\toutcome\tdetail\tbytes\tts\n" > "$LOG"

rec () {   # run sample ctry design outcome detail bytes
  printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" \
    "$1" "$2" "$3" "$4" "$5" "$6" "$7" "$(date -Is)" >> "$LOG"
}

[ -s "$JOBS" ] || { echo "no job list at $JOBS"; exit 1; }
TOT=$(( $(wc -l < "$JOBS") - 1 ))
echo "[$(date -Is)] subset test over $TOT runs from $JOBS"

tail -n +2 "$JOBS" | while IFS=$'\t' read -r RUN SAMPLE FTP LAYOUT CTRY DESIGN; do
  [ -z "${RUN:-}" ] && continue
  # already finished, or permanently failed at assembly
  [ -s "asm/${RUN}.fna" ] && continue
  grep -q "^${RUN}	.*	ASSEMBLY_FAILED	" "$LOG" && continue

  echo "[$(date +%H:%M:%S)] $RUN  ${CTRY:-?} / ${DESIGN:-?}"
  mkdir -p "fastq/$RUN"
  OK=1
  for U in $(echo "$FTP" | tr ';' ' '); do
    F=$(basename "$U")
    aria2c -q -x4 -s4 -k 5M -c --timeout=120 --max-tries=3 \
           --retry-wait=10 --allow-overwrite=false --auto-file-renaming=false \
           -d "fastq/$RUN" -o "$F" "https://${U#ftp://}" || OK=0
  done
  BYTES=$(du -sb "fastq/$RUN" 2>/dev/null | cut -f1)

  if [ "$OK" -ne 1 ]; then
    echo "   download incomplete (${BYTES:-0} bytes so far) - will retry on rerun"
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" DOWNLOAD_FAILED "aria2c nonzero" "${BYTES:-0}"
    continue
  fi
  rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" DOWNLOADED "ok" "${BYTES:-0}"

  R1=$(ls "fastq/$RUN"/*_1.fastq.gz 2>/dev/null | head -1)
  R2=$(ls "fastq/$RUN"/*_2.fastq.gz 2>/dev/null | head -1)
  SE=$(ls "fastq/$RUN"/*.fastq.gz 2>/dev/null | head -1)
  rm -rf "asm/tmp_$RUN"
  if [ -n "$R1" ] && [ -n "$R2" ]; then
    shovill --R1 "$R1" --R2 "$R2" --outdir "asm/tmp_$RUN" \
            --ram $RAM --cpus $CPUS --force > "logs/${RUN}.log" 2>&1
  else
    shovill --se "$SE" --outdir "asm/tmp_$RUN" \
            --ram $RAM --cpus $CPUS --force > "logs/${RUN}.log" 2>&1
  fi

  if [ -s "asm/tmp_$RUN/contigs.fa" ]; then
    mv "asm/tmp_$RUN/contigs.fa" "asm/${RUN}.fna"
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" ASSEMBLED "ok" "${BYTES:-0}"
    rm -rf "asm/tmp_$RUN" "fastq/$RUN"      # free space; reads are refetchable
  else
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" ASSEMBLY_FAILED "see logs/${RUN}.log" "${BYTES:-0}"
    rm -rf "asm/tmp_$RUN"
  fi
done

echo "[$(date -Is)] pass complete. Summary:"
awk -F'\t' 'NR>1{c[$5]++} END{for(k in c) printf "  %-16s %d\n", k, c[k]}' "$LOG"
