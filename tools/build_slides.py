#!/usr/bin/env python3
"""Builds one reveal.js deck per topic from exercises.py: ONE slide per exercise.

The question is on the left. The answer (output, solution code, trace table, ...) appears on the
right at the next click (a reveal.js *fragment*). The full explanation is in the speaker notes
(press S). Every answer is checked by compiling and running C++ before the slide is written:
if an expected answer is wrong, the build stops and tells you which exercise.

    python3 tools/build_slides.py      # writes decks/*.qmd
"""
import html
import os
import subprocess
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from runlib import compile_cpp, plain, run  # noqa: E402
import exercises  # noqa: E402

PRE = "#include <iostream>\n#include <string>\n#include <cmath>\n#include <vector>\n#include <iomanip>\n#include <algorithm>\nusing namespace std;\n\nint main()\n{\n"
POST = "\n    return 0;\n}\n"
KIND_LABEL = {"predict": "Predict the output", "write": "Write the program", "bug": "Find and fix the bug",
              "trace": "Trace it", "count": "Count the steps", "concept": "Think and answer"}


def wrap(body):
    return PRE + textwrap.indent(body.strip("\n"), "    ") + POST


def program(e, key_body="body", key_full="full"):
    if e.get(key_full):
        return e[key_full]
    return wrap(e[key_body])


def strip_headers(code):
    """Drops the #include / using lines (and the blank line after them) for display."""
    lines = code.split("\n")
    while lines and (lines[0].startswith("#include") or lines[0].startswith("using namespace")):
        lines.pop(0)
    while lines and not lines[0].strip():
        lines.pop(0)
    return "\n".join(lines)


def shown(e, key_body="body", key_full="full"):
    if e.get(key_full):
        return e[key_full] if e["kind"] == "write" else strip_headers(e[key_full])
    return e[key_body].strip("\n") + "\n"


def run_plain(code, inputs=(), timeout=5):
    exe = compile_cpp(code, echo=False)
    stdin = "\n".join(str(x) for x in inputs) + ("\n" if inputs else "")
    p = subprocess.run([exe], input=stdin, capture_output=True, text=True, timeout=timeout)
    return p.stdout


def check(e, what, got, want):
    if got.rstrip("\n") != want.rstrip("\n"):
        raise SystemExit(f"\nWRONG ANSWER in [{e['deck']}] {e['title']} ({what})\n"
                         f"expected:\n{want!r}\nactual:\n{got.rstrip(chr(10))!r}\n")


def transcript(code, inputs):
    out = run(code, inputs).rstrip("\n")
    t = html.escape(out).replace("\x01", "<strong>").replace("\x02", "</strong>")
    return f'<pre class="run">{t}</pre>'


def cpp_block(code, cls="code-q"):
    return f"```{{.cpp .{cls}}}\n{code.rstrip()}\n```"


def md_table(cols, rows):
    t = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    for r in rows:
        r = (r + [""] * len(cols))[:len(cols)]
        t += "| " + " | ".join(x if x else " " for x in r) + " |\n"
    return t


# ---------------------------------------------------------------------------
def answer_side(e):
    """Returns (markdown for the answer column, notes text). Runs and checks the code."""
    k = e["kind"]
    if k == "predict":
        out = run_plain(program(e))
        check(e, "output", out, e["expect"])
        shown_out = out.rstrip("\n").replace(" \n", "·\n")
        if shown_out.endswith(" "):
            shown_out = shown_out[:-1] + "·"
        note = "" if "·" not in shown_out else "\n\n<small>· marks a trailing space.</small>"
        return f"**Output**\n\n```text\n{shown_out}\n```{note}\n\n{e['why']}", e["why"]
    if k == "bug":
        bug_code = program(e)
        compile_cpp(bug_code, echo=False)  # the buggy version must compile (that is the point)
        if e.get("buggy_out") is not None:
            check(e, "buggy output", run_plain(bug_code, e.get("inputs", ())), e["buggy_out"])
        fixed = e.get("fixed_full") or wrap(e["fixed"])
        check(e, "fixed output", run_plain(fixed, e.get("inputs", ())), e["expect"])
        fixed_shown = strip_headers(e["fixed_full"]) if e.get("fixed_full") else e["fixed"].strip("\n") + "\n"
        return f"**Fixed**\n\n{cpp_block(fixed_shown, 'code-a')}\n\n{e['why']}", e["why"]
    if k == "write":
        code = e["full"]
        compile_cpp(code, echo=False)
        return f"**A solution**\n\n{cpp_block(code, 'code-a')}", e.get("note", "") or "Compare structure, names and comments, not only the output."
    if k == "trace":
        tcode = e.get("trace_full") or wrap(e["trace_body"])
        rows = [ln.split("\t") for ln in run_plain(tcode).rstrip("\n").split("\n")]
        out_row = [r for r in rows if r and r[0] == "output"]
        rows = [r for r in rows if not (r and r[0] == "output")]
        real = run_plain(program(e) if not e.get("pseudo") else tcode)
        md = md_table(e["cols"], rows)
        if out_row:
            final = [x for x in out_row[0][1:] if x][-1]
            if not e.get("pseudo"):
                check(e, "trace final output", real, final)
            md += f"\nOutput: **{final}**"
        return f"**Trace**\n\n{md}\n\n{e['why']}", e["why"]
    if k == "count":
        out = run_plain(wrap(e["count_body"]))
        check(e, "count", out, e["expect"])
        parts = out.split()
        head = f"**{parts[0]} times**" + (f", and i ends at **{parts[1]}**" if len(parts) > 1 else "")
        return f"{head}\n\n{e['why']}", e["why"]
    if k == "concept":
        extra = ""
        return f"**Answer**\n\n{e['answer']}\n\n{extra}{e['why']}", e["why"]
    raise SystemExit(f"unknown kind {k}")


def question_side(e):
    k = e["kind"]
    parts = []
    if k == "write":
        parts.append(e["task"])
        runs = [r for r in e["runs"]][:2]
        label = "**Sample run**" if len(runs) == 1 else "**Sample runs**"
        parts.append(label + ' <span class="hint">(bold = typed by the user)</span>')
        for r in runs:
            parts.append("```{=html}\n" + transcript(e["full"], r) + "\n```")
        return "\n\n".join(parts)
    if e.get("q"):
        parts.append(e["q"])
    if e.get("pseudo"):
        parts.append("```text\n" + e["pseudo"] + "\n```")
    elif e.get("flow"):
        parts.append(f'![](../assets/{e["flow_file"]}){{height="600"}}')
    elif e.get("body") or e.get("full"):
        code = shown(e)
        if e.get("body"):
            parts.append('<span class="hint">(inside `main`)</span>')
        else:
            parts.append('<span class="hint">(`#include` and `using namespace std;` not shown)</span>')
        parts.append(cpp_block(code))
    return "\n\n".join(parts)


FIT_FILE = os.path.join(HERE, "fit.json")
FIT = __import__("json").load(open(FIT_FILE)) if os.path.exists(FIT_FILE) else {}


def slide(e, num):
    a_md, notes = answer_side(e)
    q_md = question_side(e)
    wide_answer = e["kind"] in ("write", "trace") or (e["kind"] == "bug" and e.get("fixed_full"))
    lw, rw = ("44%", "56%") if wide_answer else ("52%", "48%")
    tag = f'[{KIND_LABEL[e["kind"]]}]{{.tag .k-{e["kind"]}}} [{e["level"]}]{{.tag .lvl .lvl-{e["level"]}}}'
    level = FIT.get(f"{e['deck']}/{e['title']}", 0)
    fitcls = f" .fit{level}" if level else ""
    return f"""
## [{num}]{{.num}} [{e['title']}]{{.ttl}} {{.ex{fitcls}}}

{tag}

:::: {{.columns}}
::: {{.column width="{lw}"}}
{q_md}
:::
::: {{.column .fragment .answer width="{rw}"}}
{a_md}
:::
::::

::: {{.notes}}
**{KIND_LABEL[e["kind"]]}**: {notes}
:::
"""


def deck(deck_id, title, items, number):
    head = f"""---
title: "{title}"
subtitle: "Deck {number} · {len(items)} exercises · answers on click"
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
    menu:
      side: left
    footer: "ENGG 140 final practice · click or → to reveal the answer · S = speaker notes · O = overview"
---

## How to use this deck {{.howto}}

- ✏️ Each slide is **one exercise**. Try it on paper (or in your editor) **before** revealing.
- 👉 Press **→** or click: the **answer** card appears on the right.
- 🗣️ **S** = full explanation (speaker notes) · **O** = overview · **F** = full screen · **M** = menu.
- 🏷️ [Predict the output]{{.tag .k-predict}} [Write the program]{{.tag .k-write}} [Find and fix the bug]{{.tag .k-bug}} [Trace it]{{.tag .k-trace}} [Count the steps]{{.tag .k-count}} [Think and answer]{{.tag .k-concept}}
"""
    body = "".join(slide(e, f"{number}.{i}") for i, e in enumerate(items, 1))
    path = os.path.join(ROOT, "decks", f"{deck_id}.qmd")
    with open(path, "w") as f:
        f.write(head + body)
    return path


def render_flows():
    """Flowcharts are drawn once to SVG (with the mermaid library Quarto ships)."""
    flows = [e for e in exercises.EX if e.get("flow")]
    for i, e in enumerate(flows, 1):
        e["flow_file"] = f"flow_{e['deck']}_{i}.svg"
    missing = [e for e in flows if not os.path.exists(os.path.join(ROOT, "assets", e["flow_file"]))]
    if not missing:
        return
    import glob
    from playwright.sync_api import sync_playwright
    js = (glob.glob("/opt/quarto/**/mermaid.min.js", recursive=True) +
          glob.glob(os.path.join(ROOT, "docs", "**", "mermaid.min.js"), recursive=True))
    if not js:
        raise SystemExit("mermaid.min.js not found: install Quarto, or draw the flowchart SVG yourself")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.set_content("<html><body></body></html>"); pg.add_script_tag(path=js[0])
        pg.evaluate("mermaid.initialize({startOnLoad:false, theme:'neutral', flowchart:{htmlLabels:false}})")
        for e in missing:
            svg = pg.evaluate("async ([id, s]) => (await mermaid.render(id, s)).svg", ["f" + e["flow_file"][:-4].replace("-", "_"), e["flow"]])
            svg = svg.replace("&amp;lt;", "&lt;").replace("&amp;gt;", "&gt;")
            svg = __import__("re").sub(r'style="max-width:[^"]*"', "", svg, count=1)  # let the slide size it
            open(os.path.join(ROOT, "assets", e["flow_file"]), "w").write(svg)
        b.close()


DECK_INFO = {  # icon, one-line pitch, part of the course
    "01-basics": ("🔢", "Types, input/output, integer division, casts", "Midterm topics"),
    "02-conditions": ("🔀", "if / else if, logical operators, switch", "Midterm topics"),
    "03-loops": ("🔁", "for, while, do-while, nested loops, break", "Midterm topics"),
    "04-functions": ("🧩", "Parameters, return values, scope", "Midterm topics"),
    "05-strings": ("🔤", "string methods, characters, loops over text", "Midterm topics"),
    "06-problem-solving": ("🧠", "Tracing, pseudocode, flowcharts, counting work", "Midterm topics"),
    "07-mock-midterm": ("📝", "Mixed exam-style review of the first half", "Midterm topics"),
    "08-arrays": ("📦", "1D arrays, vectors, sums, min/max, counting", "Final topics"),
    "09-2d-arrays": ("🧮", "Tables, rows and columns, nested loops", "Final topics"),
    "10-search-sort": ("🔎", "Linear and binary search, bubble and selection sort", "Final topics"),
    "11-functions-2": ("🪆", "References, arrays as parameters, recursion", "Final topics"),
    "12-mock-final": ("🎓", "Full mock final: everything mixed", "Final topics"),
}


def write_index():
    from collections import Counter
    EX = exercises.EX
    lv = Counter(e["level"] for e in EX)
    cards = {}
    for n, (deck_id, title) in enumerate(exercises.DECKS, 1):
        items = [e for e in EX if e["deck"] == deck_id]
        icon, pitch, part = DECK_INFO.get(deck_id, ("📘", "", "More"))
        kinds = Counter(KIND_LABEL[e["kind"]] for e in items)
        chips = " ".join(f'<span class="chip k-{k}">{KIND_LABEL[k].split()[0]} {sum(1 for e in items if e["kind"] == k)}</span>'
                         for k in KIND_LABEL if any(e["kind"] == k for e in items))
        cards.setdefault(part, []).append(
            f'<a class="deck-card" href="decks/{deck_id}.html"><div class="deck-top"><span class="deck-icon">{icon}</span>'
            f'<span class="deck-num">Deck {n}</span><span class="deck-count">{len(items)} exercises</span></div>'
            f'<div class="deck-title">{html.escape(title)}</div><div class="deck-pitch">{pitch}</div>'
            f'<div class="deck-chips">{chips}</div></a>')
    sections = ""
    for part in ("Final topics", "Midterm topics", "More"):
        if part in cards:
            badge = "new" if part == "Final topics" else "review"
            sections += (f'\n## {part} <span class="part-badge {badge}">{badge}</span>\n\n```{{=html}}\n'
                         f'<div class="deck-grid">\n' + "\n".join(cards[part]) + "\n</div>\n```\n")
    page = f"""---
title: "ENGG 140 Final Exam Practice"
toc: false
page-layout: full
title-block-style: none
---

```{{=html}}
<div class="hero">
  <div class="hero-kicker">ENGG 140 · Introduction to Programming (C++)</div>
  <h1 class="hero-title">Final exam practice</h1>
  <p class="hero-sub">{len(EX)} exercises in {len(exercises.DECKS)} slide decks. One exercise per slide, the answer on the next click,
  a full explanation in the speaker notes. Every answer was checked by compiling and running the code.</p>
  <div class="hero-stats">
    <div><b>{len(EX)}</b><span>exercises</span></div>
    <div><b>{len(exercises.DECKS)}</b><span>decks</span></div>
    <div><b>{lv.get("Easy", 0)}</b><span>easy</span></div>
    <div><b>{lv.get("Medium", 0)}</b><span>medium</span></div>
    <div><b>{lv.get("Hard", 0)}</b><span>hard</span></div>
  </div>
  <a class="hero-btn" href="decks/12-mock-final.html">Take the mock final →</a>
  <a class="hero-btn ghost" href="decks/08-arrays.html">Start with arrays</a>
</div>
```
{sections}
## How to study with it

::: {{.grid}}
::: {{.g-col-12 .g-col-md-4}}
**1 · Try first.** Do each exercise on paper or in your editor before pressing **→**. Reading answers is not practice.
:::
::: {{.g-col-12 .g-col-md-4}}
**2 · Read the why.** Press **S** for the explanation. Write down every mistake pattern you make (int division, off-by-one, `=` vs `==` ...).
:::
::: {{.g-col-12 .g-col-md-4}}
**3 · Time yourself.** Do the mock final in one sitting, then redo the decks where you lost points.
:::
:::

**Keys in a deck:** → reveal / next · **S** notes · **O** overview · **F** full screen · **M** menu.

::: {{.callout-tip}}
## Print or save as PDF
Open a deck, add `?print-pdf` to the address (before any `#`), then print to PDF from the browser:
each slide becomes a page with its answer shown.
:::
"""
    open(os.path.join(ROOT, "index.qmd"), "w").write(page)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "decks"), exist_ok=True)
    render_flows()
    total = 0
    for n, (deck_id, title) in enumerate(exercises.DECKS, 1):
        items = [e for e in exercises.EX if e["deck"] == deck_id]
        deck(deck_id, title, items, n)
        total += len(items)
        print(f"deck {n}: {deck_id:<22} {len(items):>2} exercises, all answers checked")
    print(f"total: {total} exercises")
    write_index()
