#!/usr/bin/env python3
"""Final-exam practice generator: 10 practice finals in the format of the ENGG 140 final.

A practice set = the whole final, one slide per question (part):
  Part 1, theory on paper (60 min, 100 marks + 10 bonus)
    Theory Q1     counting work (kind "parts")                       20 marks
    Theory Q2(a)  exact output of a program, lines (i)-(v) ("predict") 20 marks
    Theory Q2(b)  write a complete program ("exam", no functions)     25 marks
    Theory Q3     design an algorithm ("design": 2 slides, (a) and (b)) 35 marks
    Bonus         essay ("essay")                                    +10 marks
  Part 2, coding on the computer
    Coding Q1     search + sort with required functions ("exam")     50 marks
    Coding Q2     switch calling tool functions with loops ("exam")  50 marks

The banks live in tools/final_*.py (each defines register(add) and adds exactly 10 questions).
Every answer that can be run is checked by compiling and running C++ before slides are written.

    python3 tools/build_final.py                        # writes decks/set-XX.qmd, decks/q-*.qmd, index.qmd
    python3 tools/build_final.py --check final_bonus    # checks one bank only
"""
import html
import importlib
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
_fake = types.ModuleType("exercises"); _fake.EX = []; _fake.DECKS = []
sys.modules.setdefault("exercises", _fake)          # the old midterm bank is not needed here
import build_slides as B                             # noqa: E402  (shared checking helpers)
from runlib import run                               # noqa: E402

QUESTIONS = [  # id, label, bank module, description, marks, part of the exam
    ("theory-q1", "Theory Q1", "final_theory_q1", "Counting work: nested loops, doubling and halving loops", "20 marks", "Part 1 · Theory"),
    ("theory-q2a", "Theory Q2(a)", "final_theory_q2a", "C++ on paper: write the exact output (i) to (v)", "20 marks", "Part 1 · Theory"),
    ("theory-q2b", "Theory Q2(b)", "final_theory_q2b", "C++ on paper: write a complete program", "25 marks", "Part 1 · Theory"),
    ("theory-q3", "Theory Q3", "final_theory_q3", "Design an algorithm: pseudocode, flowchart and trace", "35 marks", "Part 1 · Theory"),
    ("bonus", "Bonus", "final_bonus", "Essay about programming (optional)", "+10 marks", "Part 1 · Theory"),
    ("coding-q1", "Coding Q1", "final_coding_q1", "Search and sort an array with required functions", "50 marks", "Part 2 · Coding"),
    ("coding-q2", "Coding Q2", "final_coding_q2", "A switch that calls tool functions with loops", "50 marks", "Part 2 · Coding"),
]
NSETS = 10
BUTTONS = ('```{=html}\n<div class="qbar"><button class="show-sol">👁 Show solution</button>'
           '<button class="another" title="The same question in another practice set">🎲 Another version</button></div>\n```')


def tags(kind_label, kind_cls, e):
    return f"[{kind_label}]{{.tag .k-{kind_cls}}} [{e['level']}]{{.tag .lvl .lvl-{e['level']}}}"


def header(qlabel, title, marks, cls):
    m = f" · {marks}" if marks else ""
    return f"\n## [{qlabel}]{{.num}} [{title}{m}]{{.ttl}} {{.ex .fx {cls}}}\n"


def two_cols(left, right, lw="50%", rw="50%"):  # noqa: E302
    return f"""
:::: {{.columns}}
::: {{.column .qcol width="{lw}"}}
{left}
:::
::: {{.column .fragment .answer .acol width="{rw}"}}
{right}
:::
::::
"""


# ---------------------------------------------------------------------------- loading and checks
def load(modname):
    items = []

    def add(qid, kind, title, level, **k):
        items.append(dict(deck=qid, kind=kind, title=title, level=level, **k))
    importlib.import_module(modname).register(add)
    for e in items:                     # "(i) ..." at the start of a paragraph would become a numbered list
        if str(e.get("why", "")).startswith("("):
            e["why"] = "\\" + e["why"]
    return items


def transcript(code, inputs):
    """Console transcript with typed input in bold; values typed one after another (no output in
    between) are shown on one line, as a student types them: "Enter the scores: 70 95 82"."""
    out = run(code, inputs).rstrip("\n")
    while "\x02\n\x01" in out:
        out = out.replace("\x02\n\x01", "\x02 \x01")
    t = html.escape(out).replace("\x01", "<strong>").replace("\x02", "</strong>")
    return f'<pre class="run">{t}</pre>'


def plain_run(code, inputs):
    return run(code, inputs).replace("\x01", "").replace("\x02", "")


def check_exam(e):
    code = e["full"]
    for f in e.get("functions", []):
        if f.replace(" ", "") not in code.replace(" ", ""):
            raise SystemExit(f"[{e['deck']}] {e['title']}: required function `{f}` not found in the solution")
    if len(e["expect"]) != len(e["tests"]):
        raise SystemExit(f"[{e['deck']}] {e['title']}: give one expect entry per test")
    for (label, level, marks, inputs), want in zip(e["tests"], e["expect"]):
        out = plain_run(code, inputs)
        for w in ([want] if isinstance(want, str) else want):
            if w and w not in out:
                raise SystemExit(f"\nWRONG ANSWER in [{e['deck']}] {e['title']} test '{label}'\n"
                                 f"expected to contain: {w!r}\nactual output:\n{out}")


def check_parts(e):
    for p in e["parts"]:
        if p.get("check_body"):
            B.check(e, f"part {p['label']}", B.run_plain(B.wrap(p["check_body"])), p["expect"])


def trace_rows(e):
    out = B.run_plain(B.wrap(e["trace_body"])).rstrip("\n").split("\n")
    rows = [ln.split("\t") for ln in out]
    final = [r for r in rows if r and r[0] == "output"]
    rows = [r for r in rows if not (r and r[0] == "output")]
    return rows, (final[0][1] if final else None)


def check_design(e):
    rows, final = trace_rows(e)
    if not rows:
        raise SystemExit(f"[theory-q3] {e['title']}: the trace printed no rows")
    if e.get("expect_output") is not None:
        B.check(e, "trace final output", final or "", e["expect_output"])


def check_item(e):
    k = e["kind"]
    if k == "exam":
        check_exam(e)
    elif k == "parts":
        check_parts(e)
    elif k == "design":
        check_design(e)
    elif k == "essay":
        for f in ("statement", "points", "model", "marking"):
            if not e.get(f):
                raise SystemExit(f"[bonus] {e['title']}: missing {f}")
    else:
        B.answer_side(e)            # predict / trace / bug: compiled, run and checked


# ---------------------------------------------------------------------------- slides
def exam_slide(e, qlabel, marks):
    tests = "".join(f'<div class="test-label">{html.escape(lb)} <span>({lv}, {mk} marks)</span></div>'
                    + transcript(e["full"], inputs) for (lb, lv, mk, inputs) in e["tests"])
    funcs = ""
    if e.get("functions"):
        lis = "".join(f"<li><code>{html.escape(f)}</code></li>" for f in e["functions"])
        funcs = f'<div class="req"><b>Required functions</b> (exact names, parameters and return types):<ul>{lis}</ul></div>'
    label = "Published tests" if e.get("functions") else "Example runs"
    left = (f"{e['task'].strip()}\n\n```{{=html}}\n{funcs}<div class=\"tests\"><b>{label}</b> "
            f"<span class=\"hint\">(bold = typed by the user; each one is a separate run)</span>{tests}</div>\n```")
    right = f"**A full-mark solution**\n\n{B.cpp_block(e['full'], 'code-a')}\n\n{e.get('why', '')}"
    return (header(qlabel, e["title"], marks, ".exam") + "\n" + tags("Write the program", "write", e) + "\n\n"
            + BUTTONS + two_cols(left, right) + "\n::: {.notes}\n" +
            e.get("why", "Required functions with the exact headers, no input/output inside them, and comments: "
                         "purpose header, variables, main steps.") + "\n:::\n")


def parts_slide(e, qlabel, marks):
    left = e["intro"].strip() + "\n\n" + "\n\n".join(
        f"**{p['label']}** {p['text'].strip()} *({p['marks']} marks)*" for p in e["parts"])
    right = "\n\n".join(f"**{p['label']}** {p['answer'].strip()}" for p in e["parts"])
    return (header(qlabel, e["title"], marks, ".exam") + "\n" + tags("Counting work", "count", e) + "\n\n"
            + BUTTONS + two_cols(left, right) + "\n::: {.notes}\n" + e.get("why", "Write the values the loop variable takes, then count them.") + "\n:::\n")


def predict_slide(e, qlabel, marks):
    s = B.slide(e, "X")
    body = s[s.index("\n", s.index("## ")):]
    body = body.replace(":::: {.columns}", BUTTONS + "\n\n:::: {.columns}", 1)
    body = body.replace("::: {.column width=", "::: {.column .qcol width=", 1)
    body = body.replace("::: {.column .fragment .answer width=", "::: {.column .fragment .answer .acol width=", 1)
    return header(qlabel, e["title"], marks, ".exam") + body


def design_slides(e, qlabel, marks):
    rows, final = trace_rows(e)
    table = B.md_table(e["cols"], rows)
    if final:
        table += f"\nResult: **{final}**"
    problem = e["problem"].strip()
    a = (header(f"{qlabel}(a)", e["title"], "25 marks", ".exam .v-start") + "\n" + tags("Design an algorithm", "concept", e)
         + "\n\n" + BUTTONS + two_cols(
             f"{problem}\n\n**(a)** {e['part_a'].strip()} *(25 marks: pseudocode 15, flowchart 10)*",
             f"::: {{.dual}}\n::: {{.d1}}\n**Pseudocode**\n\n```text\n{e['pseudocode'].strip()}\n```\n:::\n"
             f"::: {{.d2}}\n**Flowchart**\n\n```{{mermaid}}\n{e['flow'].strip()}\n```\n:::\n:::", lw="36%", rw="64%")
         + "\n::: {.notes}\n" + e.get("why", "") + "\n:::\n")
    b = (header(f"{qlabel}(b)", e["title"], "10 marks", ".exam .v-cont") + "\n" + tags("Trace it", "trace", e)
         + "\n\n" + BUTTONS + two_cols(
             f"{problem}\n\n**(b)** {e['part_b'].strip()} *(10 marks)*",
             f"**Trace**\n\n{table}\n\n{e.get('why', '')}")
         + "\n::: {.notes}\n" + e.get("why", "") + "\n:::\n")
    return a + b


def essay_slide(e, qlabel, marks):
    points = "\n".join(f"- {p}" for p in e["points"])
    left = (f"*Optional: its marks are added on top of the 100 marks of the paper.* Write an essay of about 10 to 12 "
            f"sentences on this statement:\n\n> {e['statement'].strip()}\n\nYour essay should:\n\n{points}\n\n"
            "Write in continuous prose, not a bullet list.")
    marking = "\n".join(f"- {m}" for m in e["marking"])
    right = f"**A model essay**\n\n{e['model'].strip()}\n\n**What earns the marks**\n\n{marking}"
    return (header(qlabel, e["title"], marks, ".exam .essay") + "\n" + tags("Essay", "concept", e) + "\n\n"
            + BUTTONS + two_cols(left, right) + "\n::: {.notes}\nPlan 5 short paragraphs, one per bullet, each with a concrete example.\n:::\n")


def make_slides(e, qlabel, marks):
    k = e["kind"]
    if k == "exam":
        return exam_slide(e, qlabel, marks)
    if k == "parts":
        return parts_slide(e, qlabel, marks)
    if k == "design":
        return design_slides(e, qlabel, marks)
    if k == "essay":
        return essay_slide(e, qlabel, marks)
    return predict_slide(e, qlabel, marks)


def front(title, subtitle):
    return f"""---
title: "{title}"
subtitle: "{subtitle}"
title-slide-attributes:
  data-background-gradient: "linear-gradient(135deg, #0b1530 0%, #14213d 45%, #1d4ed8 100%)"
format:
  revealjs:
    theme: [simple, ../assets/slides.scss]
    width: 1600
    height: 900
    margin: 0.04
    slide-number: c/t
    hash-type: number
    transition: none
    highlight-style: github
    code-line-numbers: false
    html-math-method: plain
    include-after-body: ../assets/buttons.html
    menu:
      side: left
    footer: "ENGG 140 final practice · 👁 Show solution (or →) · 🎲 Another version · S = notes · O = overview"
---

## How to use this deck {{.howto}}

- ✏️ One slide = one exam question. Answer it **first**: on paper for Part 1 (theory), in your editor for Part 2 (coding).
- 👁 **Show solution** (or →) reveals the answer; press it again to hide it.
- 🎲 **Another version** opens the same question in another practice set: same skills, new problem.
- ⏱ Real exam: Part 1 is 60 min for 100 marks (+10 bonus essay). Part 2: Coding Q1 ≈ 20 min, Q2 ≈ 15 min, with **5 marks per coding question for comments**.
- 🖊 Read the verb: *write an algorithm* = pseudocode / flowchart, *write a program* = C++.
"""


def write(path, text):
    with open(os.path.join(ROOT, path), "w") as f:
        f.write(text)


def build():
    banks = {}
    for qid, qlabel, mod, _, _, _ in QUESTIONS:
        items = load(mod)
        if len(items) != NSETS:
            raise SystemExit(f"{mod}: {len(items)} questions, expected {NSETS}")
        for e in items:
            check_item(e)
        banks[qid] = items
        print(f"{qlabel:<13} {len(items)} versions, all answers checked")
    os.makedirs(os.path.join(ROOT, "decks"), exist_ok=True)
    for s in range(1, NSETS + 1):
        body = "".join(make_slides(banks[q][s - 1], ql, mk) for q, ql, _, _, mk, _ in QUESTIONS)
        write(f"decks/set-{s:02d}.qmd", front(f"Practice final · Set {s}",
                                              "Part 1: Theory Q1-Q3 + bonus essay · Part 2: Coding Q1-Q2") + body)
    for q, ql, _, desc, mk, _ in QUESTIONS:
        body = "".join(make_slides(e, f"{ql} · v{i}" if q != "theory-q3" else f"v{i} · {ql}", mk)
                       for i, e in enumerate(banks[q], 1))
        write(f"decks/q-{q}.qmd", front(f"{ql}: 10 versions", desc) + body)
    write_index(banks)
    print(f"{NSETS} practice sets written, plus one drill deck per question")


def write_index(banks):
    sets = "\n".join(
        f'<a class="deck-card" href="decks/set-{s:02d}.html"><div class="deck-top"><span class="deck-icon">📝</span>'
        f'<span class="deck-num">Practice final {s}</span><span class="deck-count">8 slides</span></div>'
        f'<div class="deck-title">{html.escape(banks["theory-q3"][s - 1]["title"])}</div>'
        f'<div class="deck-pitch">Coding: {html.escape(banks["coding-q1"][s - 1]["title"])} · '
        f'{html.escape(banks["coding-q2"][s - 1]["title"])}</div></a>'
        for s in range(1, NSETS + 1))
    icons = {"theory-q1": "🔢", "theory-q2a": "🧠", "theory-q2b": "✍️", "theory-q3": "🧭", "bonus": "⭐",
             "coding-q1": "🔎", "coding-q2": "🧰"}
    drills = {}
    for q, ql, _, desc, mk, part in QUESTIONS:
        drills.setdefault(part, []).append(
            f'<a class="deck-card" href="decks/q-{q}.html"><div class="deck-top"><span class="deck-icon">{icons[q]}</span>'
            f'<span class="deck-num">{ql}</span><span class="deck-count">{mk}</span></div>'
            f'<div class="deck-title">{desc}</div><div class="deck-pitch">10 versions</div></a>')
    drill_html = "".join(f'\n### {part}\n\n```{{=html}}\n<div class="deck-grid">\n' + "\n".join(c) + "\n</div>\n```\n"
                         for part, c in drills.items())
    page = f"""---
title: "ENGG 140 Final Exam Practice"
toc: false
page-layout: full
title-block-style: none
---

```{{=html}}
<div class="hero">
  <div class="hero-kicker">ENGG 140 · Introduction to Programming · Final exam</div>
  <h1 class="hero-title">Final exam practice</h1>
  <p class="hero-sub">10 practice finals in the exact format of the final: Part 1 on paper (counting work, C++ on paper,
  designing an algorithm, bonus essay) and Part 2 on the computer (two coding questions with required functions).
  One question per slide, the solution behind a button. Every program and every trace was compiled and run.</p>
  <div class="hero-stats">
    <div><b>10</b><span>practice finals</span></div>
    <div><b>70</b><span>questions</span></div>
    <div><b>100</b><span>theory marks</span></div>
    <div><b>+10</b><span>bonus essay</span></div>
    <div><b>100</b><span>coding marks</span></div>
  </div>
  <a class="hero-btn" href="decks/set-01.html">Start practice final 1 →</a>
  <a class="hero-btn ghost" id="random-set" href="decks/set-01.html">🎲 Random practice final</a>
</div>
<script>document.getElementById('random-set').href = 'decks/set-' + String(1 + Math.floor(Math.random() * {NSETS})).padStart(2, '0') + '.html';</script>
```

## Full practice finals <span class="part-badge new">one set = the whole exam</span>

```{{=html}}
<div class="deck-grid">
{sets}
</div>
```

## Drill one question <span class="part-badge review">10 versions each</span>
{drill_html}
## How the final works

::: {{.grid}}
::: {{.g-col-12 .g-col-md-4}}
**Part 1 · Theory (60 min, 100 marks).** Q1 counting work (20), Q2 C++ on paper (45), Q3 design an algorithm (35), plus an optional essay (+10). Closed book, in pen. Show your working: no reasoning, no method marks.
:::
::: {{.g-col-12 .g-col-md-4}}
**Read the verb.** *Write an algorithm* means pseudocode (and a flowchart if asked); *write a program* means C++. A trace table lists every check of the loop, not only the result.
:::
::: {{.g-col-12 .g-col-md-4}}
**Part 2 · Coding.** Use the required functions with the exact names, parameters and return types: the code is tested automatically. Results must be computed from the input. 5 marks per question for comments.
:::
:::

**Keys in a deck:** 👁 or → = solution · 🎲 = another version · **S** notes · **O** overview · **F** full screen.
"""
    write("index.qmd", page)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--check":
        items = load(sys.argv[2])
        for e in items:
            check_item(e)
            print(f"OK  {e['deck']:<11} {e['kind']:<8} {e['level']:<7} {e['title']}")
        print(f"{len(items)} questions, all answers checked")
    else:
        build()
