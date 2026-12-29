#!/bin/bash
# Stratified subset test of the read-only records.
#   DOWNLOADED / ASSEMBLED  - succeeded
#   DOWNLOAD_FAILED         - transfer did not complete (retried on rerun)
#   ASSEMBLY_FAILED         - reads obtained, shovill failed (permanent)
#   not attempted           - written to logs/subset_unattempted.tsv at budget end
# Resumable: aria2c -c continues partial files; finished runs are skipped.
# The deadline is stored on first start, so restarting does not extend it.
# To begin a fresh budget, delete logs/subset_deadline.
#   BUDGET_H=120 bash subset_run.sh [../subset_jobs.tsv]
set -u
cd "$(dirname "$0")"
JOBS="${1:-../subset_jobs.tsv}"
# shovill lives in a conda environment that a non-interactive shell does
# not activate. Without this every run fails instantly as command-not-found.
export PATH="$HOME/miniconda3/envs/asm/bin:$PATH"
command -v shovill >/dev/null || { echo "shovill not on PATH - aborting"; exit 1; }

# Assembly scratch must NOT go to /tmp: on WSL2 that is a tmpfs of
# half the RAM, which SPAdes fills and then dies with error 28.
ASMTMP="$PWD/.asmtmp"
mkdir -p "$ASMTMP"
export TMPDIR="$ASMTMP"
RAM=9
CPUS=6
BUDGET_H="${BUDGET_H:-120}"
RUN_MAX_H="${RUN_MAX_H:-4}"

mkdir -p fastq asm logs
LOG=logs/subset_outcomes.tsv
DEADLINE_F=logs/subset_deadline
[ -f "$LOG" ] || printf "run\tsample\tctry\tdesign\toutcome\tdetail\tbytes\tts\n" > "$LOG"

if [ ! -f "$DEADLINE_F" ]; then
  echo $(( $(date +%s) + BUDGET_H * 3600 )) > "$DEADLINE_F"
  echo "[$(date -Is)] budget ${BUDGET_H} h, expires $(date -d "@$(cat $DEADLINE_F)" -Is)"
else
  echo "[$(date -Is)] resuming, expires $(date -d "@$(cat $DEADLINE_F)" -Is)"
fi
DEADLINE=$(cat "$DEADLINE_F")

rec () {
  printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" \
    "$1" "$2" "$3" "$4" "$5" "$6" "$7" "$(date -Is)" >> "$LOG"
}

[ -s "$JOBS" ] || { echo "no job list at $JOBS"; exit 1; }
TOT=$(( $(wc -l < "$JOBS") - 1 ))
echo "[$(date -Is)] subset test over $TOT runs from $JOBS"

tail -n +2 "$JOBS" | while IFS=$'\t' read -r RUN SAMPLE FTP LAYOUT CTRY DESIGN; do
  [ -z "${RUN:-}" ] && continue
  if [ "$(date +%s)" -ge "$DEADLINE" ]; then
    echo "[$(date -Is)] budget exhausted; stopping before $RUN"; break
  fi
  [ -s "asm/${RUN}.fna" ] && continue
  grep -q "^${RUN}	.*	ASSEMBLY_FAILED	" "$LOG" && continue

  echo "[$(date +%H:%M:%S)] $RUN  ${CTRY:-?} / ${DESIGN:-?}"
  mkdir -p "fastq/$RUN"
  BEFORE=$(du -sb "fastq/$RUN" 2>/dev/null | cut -f1); BEFORE=${BEFORE:-0}
  T0=$(date +%s); OK=1
  for U in $(echo "$FTP" | tr ';' ' '); do
    F=$(basename "$U")
    timeout "${RUN_MAX_H}h" \
      aria2c -q -x2 -s2 -k 5M -c --timeout=300 --file-allocation=none --lowest-speed-limit=10K --retry-wait=60 --max-tries=20 \
             --retry-wait=30 --allow-overwrite=false --auto-file-renaming=false \
             -d "fastq/$RUN" -o "$F" "https://${U#ftp://}" || OK=0
  done
  BYTES=$(du -sb "fastq/$RUN" 2>/dev/null | cut -f1)
  SECS=$(( $(date +%s) - T0 )); [ "$SECS" -lt 1 ] && SECS=1
  DELTA=$(( ${BYTES:-0} - BEFORE ))
  [ "$DELTA" -lt 0 ] && DELTA=0
  RATE=$(( DELTA / SECS ))   # bytes moved THIS pass, not total on disk

  if [ "$OK" -ne 1 ]; then
    echo "   incomplete (${BYTES:-0} B in ${SECS}s, ${RATE} B/s) - retry on rerun"
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" DOWNLOAD_FAILED "${SECS}s ${RATE}B/s" "${BYTES:-0}"
    continue
  fi
  # A resumed transfer can leave a truncated or corrupt gzip that aria2c
  # still reports as complete. Verify before trusting it, or the damage
  # surfaces later as an assembly failure and gets misattributed.
  BADGZ=0
  for F in "fastq/$RUN"/*.fastq.gz; do
    [ -e "$F" ] || continue
    gzip -t "$F" 2>/dev/null || { echo "   corrupt: $F - removing"; rm -f "$F" "$F.aria2"; BADGZ=1; }
  done
  if [ "$BADGZ" -ne 0 ]; then
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" DOWNLOAD_FAILED "corrupt gzip, refetched next pass" "${BYTES:-0}"
    continue
  fi

  echo "   ${BYTES} B in ${SECS}s = ${RATE} B/s"
  rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" DOWNLOADED "${SECS}s ${RATE}B/s" "${BYTES:-0}"

  R1=$(ls "fastq/$RUN"/*_1.fastq.gz 2>/dev/null | head -1)
  R2=$(ls "fastq/$RUN"/*_2.fastq.gz 2>/dev/null | head -1)
  SE=$(ls "fastq/$RUN"/*.fastq.gz 2>/dev/null | head -1)
  rm -rf "asm/tmp_$RUN"
  # --- Route by the files that actually arrived, not the declared layout. ---
  # ENA reports library_layout=PAIRED for some runs that deposited only a
  # single _1 file. An unmatched glob leaves the literal pattern in the
  # variable, and that pattern is a non-empty string, so the old test
  # [ -n "$R2" ] passed and shovill was handed an --R2 that does not exist.
  # It printed its usage text and the run was locked out as ASSEMBLY_FAILED.
  R1=""; R2=""; SE=""
  for F in "fastq/$RUN"/*_1.fastq.gz; do [ -f "$F" ] && R1="$F"; done
  for F in "fastq/$RUN"/*_2.fastq.gz; do [ -f "$F" ] && R2="$F"; done
  for F in "fastq/$RUN"/*.fastq.gz; do
    case "$F" in
      *_1.fastq.gz|*_2.fastq.gz) ;;
      *) [ -f "$F" ] && SE="$F" ;;
    esac
  done
  # a lone _1 with no mate is single-end data under a paired-looking name
  if [ -n "$R1" ] && [ -z "$R2" ]; then SE="$R1"; R1=""; fi
  if [ -z "$R1" ] && [ -z "$SE" ]; then
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" DOWNLOAD_FAILED "no readable fastq on disk" "${BYTES:-0}"
    continue
  fi

  if [ -f "$R1" ] && [ -f "$R2" ]; then
    shovill --R1 "$R1" --R2 "$R2" --outdir "asm/tmp_$RUN" --ram $RAM --cpus $CPUS \
      --tmpdir "$ASMTMP" --force > "logs/${RUN}.log" 2>&1
  else
    # shovill is paired-end only - it has no --se option. Single-end runs go
    # to SPAdes directly, which is the assembler shovill wraps, so the same
    # engine without its stitching step. Logged as ASSEMBLED_SE.
    spades.py -s "$SE" -o "asm/tmp_$RUN" --isolate -t $CPUS -m $RAM --tmp-dir "$ASMTMP" > "logs/${RUN}.log" 2>&1
  fi

  CTG=""
  [ -s "asm/tmp_$RUN/contigs.fa" ]    && CTG="asm/tmp_$RUN/contigs.fa"      # shovill
  [ -s "asm/tmp_$RUN/contigs.fasta" ] && CTG="asm/tmp_$RUN/contigs.fasta"   # spades
  if [ -n "$CTG" ]; then
    mv "$CTG" "asm/${RUN}.fna"
    OUTC=ASSEMBLED; [ -z "$R2" ] && OUTC=ASSEMBLED_SE
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" "$OUTC" "ok" "${BYTES:-0}"
    rm -rf "asm/tmp_$RUN" "fastq/$RUN"
  else
    rec "$RUN" "$SAMPLE" "$CTRY" "$DESIGN" ASSEMBLY_FAILED "see logs/${RUN}.log" "${BYTES:-0}"
    rm -rf "asm/tmp_$RUN"
  fi
done

UNATT=logs/subset_unattempted.tsv
tail -n +2 "$JOBS" | cut -f1 | sort -u > logs/.all_runs
awk -F'\t' 'NR>1 {print $1}' "$LOG" | sort -u > logs/.seen_runs
printf "run\tctry\tdesign\treason\tts\n" > "$UNATT"
comm -23 logs/.all_runs logs/.seen_runs | while read -r R; do
  META=$(awk -F'\t' -v r="$R" 'NR>1 && $1==r {print $5"\t"$6; exit}' "$JOBS")
  printf "%s\t%s\tnot attempted within budget\t%s\n" "$R" "${META:-?\t?}" "$(date -Is)" >> "$UNATT"
done
rm -f logs/.all_runs logs/.seen_runs
NUNATT=$(( $(wc -l < "$UNATT") - 1 ))

echo "[$(date -Is)] pass complete over $TOT runs:"
awk -F'\t' 'NR>1{c[$5]++} END{for(k in c) printf "  %-16s %d\n", k, c[k]}' "$LOG"
printf "  %-16s %d\n" "not attempted" "$NUNATT"
