#!/usr/bin/env python3
"""Route assembly by the files that actually arrived, not the declared layout."""
import pathlib, shutil, sys, datetime

p = pathlib.Path("subset_run.sh")
if not p.exists():
    sys.exit("run this from ~/inventory/04_reads")
t = p.read_text()

if "Route by the files that actually arrived" in t:
    sys.exit("already patched - nothing to do")

COND = '  if [ -n "$R1" ] && [ -n "$R2" ]; then'
if COND not in t:
    cands = [l for l in t.splitlines() if '"$R1"' in l and '"$R2"' in l and l.strip().startswith("if")]
    sys.exit("could not find the assembly branch. Candidate lines:\n  " + "\n  ".join(cands)
             + "\nSend these to Claude rather than editing by hand.")
BLOCK = '''  # --- Route by the files that actually arrived, not the declared layout. ---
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

'''
NEW_COND = '  if [ -f "$R1" ] && [ -f "$R2" ]; then'

shutil.copy(p, f"subset_run.sh.bak_{datetime.datetime.now():%Y%m%d_%H%M%S}")
p.write_text(t.replace(COND, BLOCK + NEW_COND, 1))
print("patched subset_run.sh (backup kept alongside)")
