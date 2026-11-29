#!/usr/bin/env python3
"""Fail on duplicate ids in the data this pack ships.

The game refuses to start on a duplicate ability id ("Can't startup: failed to load
skills/abilities"), and a duplicate object definition silently shadows one object with
another. data/*.xml are the full merged files (vanilla + this pack), so checking them
checks what a client ends up with.

Checks:
  - data/skill_types.xml: every <ability id> unique across the file, every skill <row><ID> unique
  - data/cm_objects.xml: every <object id> >= 2400 (this pack's range) defined once
    (vanilla legitimately repeats some ids for sloped variants, so lower ids are not checked)

Usage: python3 tools/check_data_ids.py [repo-root]   (exit 1 on any duplicate)
"""
import re
import sys
from collections import Counter
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
problems = []

skills = (root / "data/skill_types.xml").read_text(encoding="utf-8", errors="replace")
abilities = Counter(re.findall(r'<ability\b[^>]*\bid="(\d+)"', skills))
rows = Counter(re.findall(r"<row>\s*<ID>(\d+)</ID>", skills))
problems += [f"skill_types.xml: ability id {i} defined {n} times" for i, n in sorted(abilities.items(), key=lambda kv: int(kv[0])) if n > 1]
problems += [f"skill_types.xml: skill ID {i} defined {n} times" for i, n in sorted(rows.items(), key=lambda kv: int(kv[0])) if n > 1]

objects = (root / "data/cm_objects.xml").read_text(encoding="utf-8", errors="replace")
objs = Counter(int(i) for i in re.findall(r'<object id="(\d+)"', objects) if int(i) >= 2400)
problems += [f"cm_objects.xml: object id {i} defined {n} times" for i, n in sorted(objs.items()) if n > 1]

print(f"abilities: {len(abilities)} ids, skills: {len(rows)} ids, pack objects (>=2400): {len(objs)} ids")
for p in problems:
    print("DUPLICATE:", p)
sys.exit(1 if problems else 0)
