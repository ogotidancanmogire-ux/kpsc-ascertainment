#!/usr/bin/env bash
# Clean up after an unclean shutdown, then report what is safe to resume.
# An abrupt power loss can leave: a truncated last line in the outcomes log,
# a FASTQ cut mid-write but already recorded as DOWNLOADED, an assembly
# abandoned halfway, and scratch in .asmtmp. None of these announce
# themselves - a truncated gzip reads as a normal file until a tool opens it.
cd "$(dirname "$0")" || exit 1
LOG=logs/subset_outcomes.tsv
STAMP=$(date +%Y%m%d_%H%M%S)
echo "=== recovery $STAMP ==="

[ -s "$LOG" ] && cp "$LOG" "logs/subset_outcomes_PRE_RECOVERY_$STAMP.tsv"

# 1. a last line cut off mid-write
if [ -s "$LOG" ]; then
  if [ -n "$(tail -c 1 "$LOG")" ]; then
    echo "[1] last line had no newline - truncated by the shutdown; dropping it"
    sed -i '$d' "$LOG"
  else
    NF=$(head -1 "$LOG" | awk -F'\t' '{print NF}')
    BAD=$(awk -F'\t' -v n="$NF" 'NF && NF!=n' "$LOG" | wc -l)
    if [ "$BAD" -gt 0 ]; then
      echo "[1] dropping $BAD malformed row(s)"
      awk -F'\t' -v n="$NF" 'NF==n' "$LOG" > /tmp/clean.$$ && mv /tmp/clean.$$ "$LOG"
    else
      echo "[1] outcomes log intact"
    fi
  fi
fi

# 2. scratch and abandoned assemblies
N=$(ls -d asm/tmp_* 2>/dev/null | wc -l)
[ "$N" -gt 0 ] && echo "[2] removing $N abandoned assembly dir(s)" && rm -rf asm/tmp_*
rm -rf .asmtmp/* 2>/dev/null
echo "[2] scratch cleared"

# 3. assemblies that are too small to be real (cut off mid-write)
SMALL=0
for F in asm/*.fna; do
  [ -e "$F" ] || continue
  SZ=$(stat -c %s "$F" 2>/dev/null || echo 0)
  if [ "$SZ" -lt 1000000 ]; then
    R=$(basename "$F" .fna); echo "    partial assembly: $R ($SZ B) - removing"
    rm -f "$F"; grep -v -E "^$R	" "$LOG" > /tmp/o.$$ && mv /tmp/o.$$ "$LOG"
    SMALL=$((SMALL+1))
  fi
done
echo "[3] $SMALL partial assembly/assemblies removed"

# 4. FASTQ truncated mid-write. gzip -t is the only reliable test.
BAD=0
for D in fastq/*/; do
  [ -d "$D" ] || continue
  R=$(basename "$D"); DIRTY=0
  for F in "$D"*.fastq.gz; do
    [ -e "$F" ] || continue
    gzip -t "$F" 2>/dev/null || { echo "    corrupt: $F"; rm -f "$F" "$F.aria2"; DIRTY=1; }
  done
  if [ "$DIRTY" -eq 1 ]; then
    grep -v -E "^$R	" "$LOG" > /tmp/o.$$ && mv /tmp/o.$$ "$LOG"
    BAD=$((BAD+1))
  fi
done
echo "[4] $BAD run(s) had a truncated FASTQ - cleared, they will refetch"

# 5. part-files left by an interrupted download resume automatically
P=$(ls fastq/*/*.aria2 2>/dev/null | wc -l)
echo "[5] $P partial download(s) will resume where they stopped"

echo
bash subset_status.sh
echo
echo "if the above looks right, restart with:"
echo "  (setsid bash subset_loop.sh &)"
