"""Attach FASTQ paths to the sampled read-only records.

reads_*.tsv was retrieved without fastq_ftp, so this queries ENA's
filereport endpoint once per study accession (far fewer calls than one
per run) and writes the job list the assembly pipeline consumes.
Run from the repository root, after subset_design.py.
"""
import io
import sys
import time
import urllib.request

import pandas as pd

URL = ("https://www.ebi.ac.uk/ena/portal/api/filereport"
       "?accession=%s&result=read_run"
       "&fields=run_accession,fastq_ftp,fastq_bytes,library_layout,"
       "base_count&format=tsv")
SRC = "subset_sample.tsv"


def fetch(acc, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(URL % acc, timeout=60) as r:
                return pd.read_csv(io.StringIO(r.read().decode()), sep="\t",
                                   dtype=str)
        except Exception as e:                      # noqa: BLE001
            if i == tries - 1:
                print("  %s failed: %s" % (acc, e))
                return None
            time.sleep(2 * (i + 1))


try:
    s = pd.read_csv(SRC, sep="\t", dtype=str)
except OSError:
    sys.exit("no %s - run subset_design.py first" % SRC)

studies = sorted(set(s.study_accession.dropna().astype(str)))
print("fetching FASTQ paths for %d study accessions covering %d runs"
      % (len(studies), len(s)))

parts = []
for i, acc in enumerate(studies, 1):
    d = fetch(acc)
    if d is not None and "run_accession" in d.columns:
        parts.append(d)
    print("  [%2d/%2d] %-14s %s" % (i, len(studies), acc,
                                    "ok" if d is not None else "FAILED"))
    time.sleep(0.3)

if not parts:
    sys.exit("no study returned any runs")

ftp = pd.concat(parts, ignore_index=True).drop_duplicates("run_accession")
j = s.merge(ftp, on="run_accession", how="left")
have = j.fastq_ftp.notna() & (j.fastq_ftp.astype(str).str.strip() != "")
print("\nruns with a FASTQ path: %d of %d" % (int(have.sum()), len(j)))
if (~have).any():
    print("runs with none (report as 'not attempted'):")
    print(j[~have].groupby(["ctry", "design"]).size().to_string())

j = j.rename(columns={"library_layout_y": "library_layout"})
jobs = j[have][["run_accession", "sample_accession", "fastq_ftp",
                "library_layout", "ctry", "design"]].copy()
jobs.columns = ["run", "sample", "ftp", "layout", "ctry", "design"]
jobs.to_csv("subset_jobs.tsv", sep="\t", index=False)
print("\nwrote subset_jobs.tsv: %d runs" % len(jobs))

if "base_count" in j.columns:
    gb = pd.to_numeric(j.loc[have, "base_count"], errors="coerce").sum() / 1e9
    print("total bases: %.1f Gbp" % gb)
if "fastq_bytes" in j.columns:
    b = (j.loc[have, "fastq_bytes"].astype(str).str.split(";")
         .apply(lambda xs: sum(int(x) for x in xs if x.isdigit())).sum())
    print("total download: %.1f GB" % (b / 1e9))
    print("at 1 MB/s that is %.1f hours; at 10 KB/s, %.0f days"
          % (b / 1e6 / 3600, b / 1e4 / 86400))
