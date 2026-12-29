#!/usr/bin/env python3
"""Send assembly scratch to the real disk instead of /tmp.

/tmp on WSL2 is a tmpfs sized at half of RAM (5.4 GB here). SPAdes writes
many GB of k-mer scratch there, fills it, and dies with "No space left on
device" (error 28) while the 1 TB disk is 92% free. Because tmpfs is RAM,
that scratch also competes with shovill's own --ram allocation.
"""
import pathlib, shutil, sys, datetime

p = pathlib.Path("subset_run.sh")
if not p.exists():
    sys.exit("run this from ~/inventory/04_reads")
t = p.read_text()
if "ASMTMP" in t:
    sys.exit("already patched - nothing to do")

problems = []

# 1. define the scratch dir after the PATH export
anchor = 'command -v shovill >/dev/null ||'
if anchor not in t:
    problems.append("could not find the shovill PATH check")
else:
    i = t.index(anchor)
    j = t.index("\n", i) + 1
    t = t[:j] + (
        '\n# Assembly scratch must NOT go to /tmp: on WSL2 that is a tmpfs of\n'
        '# half the RAM, which SPAdes fills and then dies with error 28.\n'
        'ASMTMP="$PWD/.asmtmp"\n'
        'mkdir -p "$ASMTMP"\n'
        'export TMPDIR="$ASMTMP"\n'
    ) + t[j:]

# 2. shovill
old_sh = '--outdir "asm/tmp_$RUN" --ram $RAM --cpus $CPUS --force'
if old_sh in t:
    t = t.replace(old_sh, '--outdir "asm/tmp_$RUN" --ram $RAM --cpus $CPUS \\\n      --tmpdir "$ASMTMP" --force', 1)
else:
    problems.append("could not find the shovill arguments")

# 3. spades
old_sp = '-o "asm/tmp_$RUN" --isolate -t $CPUS -m $RAM'
if old_sp in t:
    t = t.replace(old_sp, '-o "asm/tmp_$RUN" --isolate -t $CPUS -m $RAM --tmp-dir "$ASMTMP"', 1)
else:
    problems.append("could not find the spades arguments")

if problems:
    sys.exit("PATCH NOT APPLIED:\n  " + "\n  ".join(problems)
             + "\nSend these lines to Claude:\n"
             + "\n".join(l for l in p.read_text().splitlines()
                         if "shovill --R1" in l or "spades.py" in l or "command -v shovill" in l))

shutil.copy(p, f"subset_run.sh.bak_{datetime.datetime.now():%Y%m%d_%H%M%S}")
p.write_text(t)
print("patched: assembly scratch now goes to ./.asmtmp on the 1 TB disk")
