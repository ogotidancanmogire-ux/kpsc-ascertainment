import sys
from pathlib import Path

def stats(path):
    lens, cur, gc, n = [], 0, 0, 0
    with open(path) as f:
        for line in f:
            if line.startswith(">"):
                if cur: lens.append(cur)
                cur = 0
            else:
                s = line.strip()
                cur += len(s)
                gc += s.count("G")+s.count("C")+s.count("g")+s.count("c")
                n  += s.count("N")+s.count("n")
    if cur: lens.append(cur)
    total = sum(lens)
    lens.sort(reverse=True)
    acc, n50 = 0, 0
    for L in lens:
        acc += L
        if acc >= total/2:
            n50 = L; break
    return len(lens), total, n50, round(100*gc/total, 2) if total else 0, n

print("accession\tcontigs\ttotal_bp\tN50\tGC_pct\tNs")
for p in open(sys.argv[1]):
    p = p.strip()
    if not p: continue
    c, t, n50, gc, ns = stats(p)
    print(f"{Path(p).parent.name}\t{c}\t{t}\t{n50}\t{gc}\t{ns}")
