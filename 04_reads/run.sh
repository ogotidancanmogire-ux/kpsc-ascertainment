#!/bin/bash
cd ~/inventory/04_reads
while IFS=$'\t' read -r RUN SAMPLE FTP LAYOUT; do
  echo "[$(date +%H:%M:%S)] $RUN"
  [ -f "asm/${RUN}.fna" ] && continue
  grep -qP "^${RUN}\tASSEMBLY_FAILED" logs/failed.tsv 2>/dev/null && continue

  rm -rf fastq/$RUN && mkdir -p fastq/$RUN
  OK=1
  for U in $(echo "$FTP" | tr ';' ' '); do
    wget -q -c -t 3 -T 120 -P fastq/$RUN "https://${U#ftp://}" || OK=0
  done
  if [ $OK -eq 0 ]; then
    printf "%s\t%s\tDOWNLOAD_FAILED\t%s\n" "$RUN" "$SAMPLE" "$(date -Is)" >> logs/failed.tsv
    rm -rf fastq/$RUN; continue
  fi

  R1=$(ls fastq/$RUN/*_1.fastq.gz 2>/dev/null | head -1)
  R2=$(ls fastq/$RUN/*_2.fastq.gz 2>/dev/null | head -1)
  SE=$(ls fastq/$RUN/*.fastq.gz   2>/dev/null | head -1)

  rm -rf asm/$RUN
  if [ -n "$R1" ] && [ -n "$R2" ]; then
    shovill --R1 "$R1" --R2 "$R2" --outdir asm/$RUN --cpus 8 --ram 12 \
            --force > logs/${RUN}.log 2>&1
  else
    shovill --se "$SE" --outdir asm/$RUN --cpus 8 --ram 12 \
            --force > logs/${RUN}.log 2>&1
  fi

  if [ -s "asm/$RUN/contigs.fa" ]; then
    cp "asm/$RUN/contigs.fa" "asm/${RUN}.fna"
    printf "%s\t%s\tOK\t%s\n" "$RUN" "$SAMPLE" "$(date -Is)" >> logs/done.tsv
  else
    printf "%s\t%s\tASSEMBLY_FAILED\t%s\n" "$RUN" "$SAMPLE" "$(date -Is)" >> logs/failed.tsv
  fi
  rm -rf fastq/$RUN asm/$RUN
done < jobs.tsv
echo "PIPELINE COMPLETE $(date -Is)"
