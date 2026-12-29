#!/usr/bin/env python3
"""Assemble the manuscript into a single .docx.

Run from the repository root:

    python3 build_manuscript.py            -> kpsc_manuscript.docx

Reads the drafts in 05_manuscript/ and the figures in 01_studies/. A figure
that is not on disk becomes a visible placeholder rather than a silent gap,
so the same script works wherever it is run and the document always says
what is missing.

Needs pandoc.
"""
import pathlib, subprocess, sys, datetime

ROOT = pathlib.Path(__file__).resolve().parent
MS   = ROOT / "05_manuscript"
FIGS = ROOT / "01_studies"
OUT  = ROOT / "kpsc_manuscript.docx"
SUPP = MS / "supplementary_table_S1_classification.tsv"

TITLE = ("How do retrieval strategy and study sampling influence conclusions "
         "drawn from public East African *Klebsiella pneumoniae* species "
         "complex genomes?")
AUTHORS = "Ogoti Duncan Mogire^1^, Gerald Mboowa^2^"
AFFIL = ("^1^ Department of Biological Sciences, University of Kabianga, Kericho, Kenya  \n"
         "^2^ *affiliation to be supplied by GM*  \n\n"
         "Correspondence: Ogoti Duncan Mogire, Department of Biological Sciences, University of Kabianga, Kericho, Kenya")

# section file, heading, and whether to drop a leading italic drafting note
REFS = "__references__"
BIB  = "kpsc_references.bib"

SECTIONS = [
    ("abstract_draft.md",      "Abstract",      True),
    ("introduction_draft.md",  "Introduction",  True),
    ("scope_justification.md", None,            True),   # folds into Introduction
    ("methods_draft.md",       "Methods",       True),
    ("results_draft.md",       "Results",       True),
    # subsection of Results; heading None so its own "## " heading is used
    ("results_subset_attrition.md", None,       True),
    ("discussion_draft.md",    "Discussion",    True),
    ("ethics_statement.md",    "Ethics statement", True),
    (REFS,                     "References",    False),
    ("figure_legends.md",      None,            False),
]

PAGEBREAK = ('```{=openxml}\n'
             '<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n'
             '```')

FIGURES = [(n, FIGS / f"figure{n}.png") for n in range(1, 7)]
FIGURES.append((7, FIGS / "figure7_record_flow.png"))
FIGURES.append((8, FIGS / "figure8_subset_attrition.png"))



def supplementary_table():
    """Render Supplementary Table S1 as a compact markdown table.

    The full table, including the selection statement quoted from each
    source and the per-group evidence and notes, is the TSV; those fields
    are prose and do not fit a page. What goes in the document is the
    classification itself plus how it was established.
    """
    import csv
    if not SUPP.exists():
        return [f"> *[{SUPP.name} not found - supplementary table omitted]*", ""]

    CC = {"Kenya": "KE", "Ethiopia": "ET", "Tanzania": "TZ",
          "Uganda": "UG", "Rwanda": "RW"}
    BASIS = {"methods read in full": "R",
             "inferred from BioProject description": "I",
             "no source identified": "N"}

    rows = list(csv.DictReader(SUPP.open(), delimiter="\t"))
    for r in rows:
        # a merged group can hold "a | b"; a bare pipe would split the row
        for k, v in list(r.items()):
            if isinstance(v, str) and "|" in v:
                r[k] = v.replace(" | ", "; ").replace("|", "; ")
        r["_n"] = int(r["genomes_in_assembly_corpus"] or 0)
        c = r["countries"] or ""
        r["_c"] = ("\u2014" if (not c or c.startswith("read-only"))
                   else ",".join(CC.get(x.strip(), x.strip()[:2].upper())
                                 for x in c.split(",")))
        r["_b"] = BASIS.get(r["basis_of_classification"], "?")
        d = (r["source_publication_doi"] or "").split(";")[0].strip()
        r["_d"] = d or "\u2014"

    out = ["# Supplementary Table S1", "",
           "**Classification of every study group, and the basis on which it was "
           "established.** One row per study group. *n* is genomes contributing to "
           "the assembly corpus; groups with n = 0 are present as read-only "
           "deposits. Basis: **R** methods read in full, **I** inferred from the "
           "BioProject description, **N** no publication citing the queried "
           "accessions identified using the documented search strategy. Where a "
           "group has more than one source publication only the first is shown. "
           "The selection criterion quoted from each source, the evidence and the "
           "per-group notes are in "
           "`supplementary_table_S1_classification.tsv`.", "",
           "| Study group | Ctry | n | Design | Selection | B | Source DOI |",
           "|" + "-"*19 + "|" + "-"*9 + "|" + "-"*6 + ":|"
               + "-"*17 + "|" + "-"*17 + "|:" + "-"*3 + ":|" + "-"*22 + "|"]
    order = {"R": 0, "I": 1, "N": 2}
    for r in sorted(rows, key=lambda r: (order.get(r["_b"], 9), -r["_n"])):
        des = (r["sampling_design"] or "").replace("_", " ")
        sel = (r["isolate_selection"] or "").replace("_", " ")
        out.append(f"| {r['study_group'].replace('_', ' ')} | {r['_c']} | {r['_n']} "
                   f"| {des} | {sel} | {r['_b']} | {r['_d']} |")
    out.append("")
    return out


def strip_note(text):
    """Drop a leading '# Heading', '---' rules and an italic drafting note.

    The note can run over several lines, so once one is opened with a single
    '*' we skip until the line that closes it. Only leading material is
    removed; once real body text is seen nothing further is touched.
    """
    out, seen_body, in_note = [], False, False
    for ln in text.splitlines():
        s = ln.strip()
        if not seen_body:
            if in_note:
                if s.endswith("*"):
                    in_note = False
                continue
            if s.startswith("# ") or s == "" or s == "---":
                continue
            if s.startswith("*") and not s.startswith("**"):
                in_note = not s.endswith("*") or s == "*"
                continue
            seen_body = True
        out.append(ln)
    return "\n".join(out).strip()


def main():
    if not MS.is_dir():
        sys.exit(f"{MS} not found - run this from the repository root")

    parts = [
        f"% {TITLE}",
        f"% {AUTHORS}",
        f"% {datetime.date.today():%d %B %Y}",
        "",
        AFFIL,
        "",
    ]
    missing = []
    for fname, heading, strip in SECTIONS:
        if fname == REFS:
            parts += [f"# {heading}", "", "::: {#refs}", ":::", ""]
            continue
        p = MS / fname
        if not p.exists():
            missing.append(fname)
            continue
        body = p.read_text()
        if strip:
            body = strip_note(body)
        if heading:
            parts += [f"# {heading}", ""]
        parts += [body, ""]

    parts += [PAGEBREAK, "", "# Figures", ""]
    absent = []
    for n, path in FIGURES:
        parts += [f"**Figure {n}**", ""]
        if path.exists():
            parts += ["![](" + path.as_posix() + "){width=6in}", ""]
        else:
            absent.append(path.name)
            parts += [f"> *[Figure {n} not found at {path.relative_to(ROOT)} - "
                      f"insert before submission]*", ""]
        parts += [PAGEBREAK, ""]

    parts += supplementary_table()

    combined = ROOT / "_manuscript_combined.md"
    combined.write_text("\n".join(parts))

    bib = MS / BIB
    cmd = ["pandoc", str(combined), "-o", str(OUT), "--standalone"]
    if bib.exists():
        cmd += ["--citeproc", "--bibliography", str(bib)]
    else:
        print(f"WARNING: {bib.name} not found - citations will not resolve")
    cmd += ["--resource-path", f"{ROOT}:{FIGS}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("pandoc failed:\n" + r.stderr)
    combined.unlink()

    words = len(" ".join(parts).split())
    print(f"wrote {OUT.name}  ({words} words including legends)")
    if missing:
        print("MISSING SECTIONS :", ", ".join(missing))
    if absent:
        print("MISSING FIGURES  :", ", ".join(absent))
        print("  placeholders inserted; rerun once the PNGs are present")
    else:
        print(f"all {len(FIGURES)} figures embedded")


if __name__ == "__main__":
    main()
