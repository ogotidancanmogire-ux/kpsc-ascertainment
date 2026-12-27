#!/usr/bin/env python3
"""Wire check_table.check() into _style.py's load().

Idempotent: safe to run more than once. Writes _style.py.bak first.
Run from 01_studies/ :   python3 patch_style.py
"""
import pathlib, re, shutil, sys

p = pathlib.Path("_style.py")
if not p.exists():
    sys.exit("_style.py not found - run this from 01_studies/")

src = p.read_text()
orig = src

# 1. import
if "from check_table import check" not in src:
    lines = src.splitlines(keepends=True)
    last = 0
    for i, ln in enumerate(lines[:60]):
        if re.match(r"\s*(import |from )\S", ln):
            last = i
    lines.insert(last + 1, "from check_table import check\n")
    src = "".join(lines)
    print("added  : from check_table import check")
else:
    print("present: import")

# 2. call inside load()
m = re.search(r"\ndef load\(.*?\n(?=\S|\Z)", src, re.S)
if not m:
    sys.exit("could not find a top-level def load(...) - patch by hand")
block = m.group(0)
if "check(df)" in block:
    print("present: check(df)")
else:
    ret = re.search(r"\n(\s*)return (\w+)\n", block)
    if not ret:
        sys.exit("load() has no simple 'return <name>' - patch by hand")
    indent, var = ret.group(1), ret.group(2)
    new = block.replace(ret.group(0), f"\n{indent}check({var})\n{ret.group(0).lstrip(chr(10))}")
    src = src.replace(block, new)
    print(f"added  : check({var}) before return in load()")

if src == orig:
    print("\nnothing to change.")
else:
    shutil.copy(p, "_style.py.bak")
    p.write_text(src)
    print("\nwritten. backup at _style.py.bak")

print("\n--- load() now reads ---")
print(re.search(r"\ndef load\(.*?\n(?=\S|\Z)", p.read_text(), re.S).group(0).strip())
