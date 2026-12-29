#!/usr/bin/env bash
# Median read length for every run whose reads are on disk.
# Platform is not a field in the ENA query used to build this corpus, so a
# long-read deposit is indistinguishable from a short-read one at retrieval.
# It only reveals itself when the assembler aborts.
cd "$(dirname "$0")" || exit 1
JOBS=../subset_jobs.tsv
N=2000      # reads sampled per file

printf "%-14s %-10s %-22s %8s %8s  %s\n" RUN COUNTRY DESIGN READS MEDIAN PLATFORM
printf "%-14s %-10s %-22s %8s %8s  %s\n" ------ ------- ------ ----- ------ --------
for D in fastq/*/; do
  [ -d "$D" ] || continue
  R=$(basename "$D")
  F=$(ls "$D"*.fastq.gz 2>/dev/null | head -1); [ -n "$F" ] || continue
  gzip -t "$F" 2>/dev/null || { printf "%-14s %-10s %-22s %8s %8s  %s\n" "$R" "?" "?" "-" "-" "CORRUPT"; continue; }

  MED=$(zcat "$F" 2>/dev/null | head -n $((N*4)) \
        | awk 'NR%4==2{print length($0)}' | sort -n \
        | awk '{a[NR]=$1} END{if(NR)print (NR%2? a[(NR+1)/2] : int((a[NR/2]+a[NR/2+1])/2))}')
  [ -n "$MED" ] || MED=0
  NR_=$(zcat "$F" 2>/dev/null | wc -l); NR_=$((NR_/4))

  INFO=$(awk -F'\t' -v r="$R" '$1==r{print $5"\t"$6; exit}' "$JOBS" 2>/dev/null)
  C=$(echo "$INFO" | cut -f1); G=$(echo "$INFO" | cut -f2)

  if   [ "$MED" -ge 1000 ]; then P="LONG READ - not assemblable by this pipeline"
  elif [ "$MED" -ge 400 ];  then P="unusual - check"
  elif [ "$MED" -ge 70 ];   then P="Illumina"
  else                           P="very short - check"
  fi
  printf "%-14s %-10s %-22s %8d %8d  %s\n" "$R" "${C:-?}" "${G:-?}" "$NR_" "$MED" "$P"
done
