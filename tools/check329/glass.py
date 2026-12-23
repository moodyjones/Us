#!/usr/bin/env python3
"""Every bottom-sheet pop-up in index.html must be on the one WeDO Glass list (Build 326 rule), or it stays flat black.
Run: python3 tools/check329/glass.py   Prints OK or the names that are missing (exit 1)."""
import re, sys, pathlib
s = (pathlib.Path(__file__).resolve().parents[2] / "index.html").read_text()
lst = re.search(r"html\.b325 :is\(([^)]*)\):not\(#b325z\):not\(#b325y\)\{", s).group(1)
on = {x.strip() for x in lst.split(",")}
miss = set()
for m in re.finditer(r"([^{}\n]{2,200})\{([^{}]*border-radius:\s*\d+px \d+px 0 0[^{}]*)\}", s):
    name = re.findall(r"\.[a-zA-Z][\w-]*", m.group(1).split(",")[0])
    if not name or "::" in m.group(1): continue
    if re.search(r"(sheet|read|pkin)$", name[-1]) and name[-1] not in on: miss.add(name[-1])
print("OK, %d pop-ups on glass" % len(on) if not miss else "NOT ON GLASS: " + ", ".join(sorted(miss)))
sys.exit(1 if miss else 0)
