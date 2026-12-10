#!/usr/bin/env python3
"""Checks ONE extra exercise set on its own:  python3 tools/check_set.py ex_arrays
Compiles and runs every exercise in tools/ex_arrays.py and prints each slide's markdown size."""
import os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
fake = types.ModuleType("exercises"); fake.EX = []; fake.DECKS = []
sys.modules["exercises"] = fake                      # do not load the whole bank
import build_slides as B                             # noqa: E402
import importlib                                     # noqa: E402
items = []
importlib.import_module(sys.argv[1]).register(lambda deck, kind, title, level, **k:
    items.append(dict(deck=deck, kind=kind, title=title, level=level, **k)))
for e in items:
    if e.get("flow"):
        sys.exit(f"{e['title']}: flowcharts (flow=) are not allowed in extra sets")
    a, _ = B.answer_side(e); q = B.question_side(e)
    lines = max(a.count("\n"), q.count("\n"))
    print(f"OK  [{e['deck']}] {e['kind']:<8} {e['level']:<7} {e['title']}  (~{lines} lines)")
print(f"{len(items)} exercises, all answers checked")
