#!/usr/bin/env python3
"""Make downloads survive a slow, rate-limited connection.

Three faults, visible in a manual aria2c run on 29 December:
  1. Four parallel streams per file draw "Connection refused" from ENA after
     sustained use. Two streams are gentler and in practice no slower here.
  2. aria2c preallocates the whole file, so `du -sb` reports the full size the
     moment a transfer starts. Byte and rate accounting were measuring
     preallocation, not transfer. --file-allocation=none fixes the accounting
     and avoids writing hundreds of MB of zeroes on every attempt.
  3. A 638 MiB file at ~200 KiB/s needs about an hour. Nothing should give up
     while bytes are still moving; --lowest-speed-limit ends only a transfer
     that has genuinely stalled.
"""
import pathlib, shutil, sys, datetime, re

p = pathlib.Path("subset_run.sh")
if not p.exists():
    sys.exit("run this from ~/inventory/04_reads")
t = p.read_text()
if "--file-allocation=none" in t:
    sys.exit("already patched - nothing to do")

m = re.search(r'aria2c[^\n]*-x4[^\n]*', t)
if not m:
    cands = [l.strip() for l in t.splitlines() if "aria2c" in l]
    sys.exit("could not find the aria2c call. Candidate lines:\n  " + "\n  ".join(cands))

old = m.group(0)
new = (old
       .replace("-x4 -s4", "-x2 -s2")
       .replace("--timeout=300",
                "--timeout=300 --file-allocation=none "
                "--lowest-speed-limit=10K --retry-wait=60"))
if "--file-allocation=none" not in new:
    sys.exit("the aria2c line did not contain --timeout=300; send Claude this line:\n  " + old)
new = new.replace("--retry-wait=30 ", "")      # superseded by the 60 s wait

shutil.copy(p, f"subset_run.sh.bak_{datetime.datetime.now():%Y%m%d_%H%M%S}")
p.write_text(t.replace(old, new, 1))
print("patched the aria2c call:")
print("  before:", old.strip()[:120])
print("  after :", new.strip()[:120])
