"""Convergence under three published definitions, with components.

master_table_v5 carries only `conv`, the narrowest definition, so the
three are computed here from their component genes and reported with
numerators, the shared denominator, and exact intervals.
Run from 01_studies/.
"""
import pandas as pd
from scipy.stats import beta

DEFS = [
    ("D1", "(ESBL or carbapenemase) and any of ybt, clb, iuc, rmp",
     lambda d: (d.esbl | d.carb) & (d.ybt | d.clb | d.iuc | d.rmp)),
    ("D2", "(ESBL or carbapenemase) and (iuc or rmpADC)",
     lambda d: (d.esbl | d.carb) & (d.iuc | d.rmp)),
    ("D3", "carbapenemase and (iuc or rmpADC)",
     lambda d: d.carb & (d.iuc | d.rmp)),
]
COMPONENTS = ["esbl", "carb", "ybt", "clb", "iuc", "rmp"]


def ci(k, n):
    lo = beta.ppf(0.025, k, n - k + 1) if k else 0.0
    hi = beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return 100.0 * lo, 100.0 * hi


def load_bool(path="master_table_v5.tsv"):
    m = pd.read_csv(path, sep="\t", low_memory=False)
    for c in COMPONENTS:
        m[c] = m[c].fillna(0).astype(float).astype(bool)
    return m


if __name__ == "__main__":
    m = load_bool()
    n = len(m)
    print("Denominator: %d assembly-available union genomes\n" % n)
    print("Components")
    for c in COMPONENTS:
        k = int(m[c].sum())
        lo, hi = ci(k, n)
        print("  %-6s k=%5d  %6.2f%%  (CI %.2f-%.2f)"
              % (c, k, 100.0 * k / n, lo, hi))
    print("\nConvergence definitions")
    ks = []
    for tag, desc, fn in DEFS:
        k = int(fn(m).sum())
        ks.append(k)
        lo, hi = ci(k, n)
        print("  %s  k=%5d / %d = %6.3f%%  (CI %.3f-%.3f)"
              % (tag, k, n, 100.0 * k / n, lo, hi))
        print("      %s" % desc)
    if ks[0] and ks[-1]:
        print("\nSpan D1/D3: %.0f-fold" % (ks[0] / ks[-1]))
    if ks[0] and ks[1]:
        print("Span D1/D2: %.0f-fold  (the step from dropping ybt and clb)"
              % (ks[0] / ks[1]))
    print("\nThese are three published readings of the same genomes, not")
    print("three estimates of one quantity. No definition is canonical.")
