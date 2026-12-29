#!/usr/bin/env bash
# Free disk by removing FASTQ for runs that already assembled successfully.
# Once asm/<RUN>.fna exists and is non-trivial, the reads are no longer needed:
# the subset test measures whether a run CAN be assembled, not the reads themselves.
# Default is a dry run. Pass --delete to actually remove.
cd "$(dirname "$0")" || exit 1
MODE="${1:-dry}"
MINFNA=1000000          # an .fna under ~1 MB is not a Klebsiella assembly

echo "=== disk ==="
df -h . | awk 'NR==1 || NR==2'
echo
echo "=== space in use here ==="
du -sh fastq asm 2>/dev/null
echo

TOTAL=0; N=0
echo "=== runs whose reads can go ==="
for F in asm/*.fna; do
  [ -e "$F" ] || continue
  SZ=$(stat -c %s "$F" 2>/dev/null || echo 0)
  [ "$SZ" -lt "$MINFNA" ] && continue
  RUN=$(basename "$F" .fna)
  [ -d "fastq/$RUN" ] || continue
  B=$(du -sb "fastq/$RUN" 2>/dev/null | cut -f1); B=${B:-0}
  [ "$B" -eq 0 ] && continue
  printf "  %-14s assembly %6.2f MB   reads %7.2f MB\n" \
         "$RUN" "$(echo "$SZ" | awk '{print $1/1048576}')" \
         "$(echo "$B" | awk '{print $1/1048576}')"
  TOTAL=$((TOTAL + B)); N=$((N + 1))
  if [ "$MODE" = "--delete" ]; then rm -rf "fastq/$RUN"; fi
done

printf "\n%d runs, %.2f GB of reads%s\n" "$N" \
       "$(echo "$TOTAL" | awk '{print $1/1073741824}')" \
       "$([ "$MODE" = "--delete" ] && echo ' REMOVED' || echo ' could be freed (dry run)')"
[ "$MODE" != "--delete" ] && echo "run again with --delete to free it"
# never touch reads for runs that failed: they may need a retry
exit 0
