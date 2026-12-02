#!/bin/bash
# S6: download the assemblies of records whose archive species name falls
# outside the KpSC, then genotype them. Run from ncbi_check/.
# Needs: datasets CLI, and the 'kleb' conda env for the Kleborate step.
set -u
cd "$(dirname "$0")"

IN=s6_to_download.tsv
OUT=s6_asm
mkdir -p "$OUT" logs

if [ ! -s "$IN" ]; then
  echo "no $IN - run the partition step first"; exit 1
fi

cut -f2 "$IN" | tail -n +2 | sort -u > logs/s6_accessions.txt
N=$(wc -l < logs/s6_accessions.txt)
echo "[$(date +%H:%M:%S)] $N accessions to fetch"

# One call, one zip. datasets batches internally and resumes poorly, so
# fetch in chunks of 50 and keep each chunk's zip until it is extracted.
split -l 50 logs/s6_accessions.txt logs/chunk_
for C in logs/chunk_*; do
  Z="$OUT/$(basename "$C").zip"
  if [ -s "$Z" ]; then echo "  $(basename "$C") already fetched"; continue; fi
  echo "[$(date +%H:%M:%S)] fetching $(basename "$C") ($(wc -l < "$C") accessions)"
  datasets download genome accession --inputfile "$C" \
      --include genome --filename "$Z" --no-progressbar \
      || { echo "  FAILED $(basename "$C")"; rm -f "$Z"; continue; }
done

echo "[$(date +%H:%M:%S)] extracting"
for Z in "$OUT"/chunk_*.zip; do
  [ -s "$Z" ] || continue
  unzip -oq "$Z" -d "$OUT/extract" "ncbi_dataset/data/*/*.fna" 2>/dev/null
done

find "$OUT/extract" -name "*.fna" -exec mv -n {} "$OUT"/ \; 2>/dev/null
rm -rf "$OUT/extract"
echo "[$(date +%H:%M:%S)] assemblies on disk: $(ls "$OUT"/*.fna 2>/dev/null | wc -l) of $N"
