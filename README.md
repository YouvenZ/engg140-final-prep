# ENGG 140 Final Exam Practice (Quarto + reveal.js)

**Live site: https://youvenz.github.io/engg140-final-prep/**

10 practice finals in the exact format of the ENGG 140 final, **one slide per question**, the solution
behind a **Show solution** button and a **🎲 Another version** button that opens the same question in another set.
Every program, output and trace was checked by compiling and running the C++.

| Part | Question | Marks |
|---|---|---|
| 1 · Theory | Q1 Counting work (nested loops, doubling/halving loops) | 20 |
| 1 · Theory | Q2(a) Exact output (i)-(v) · Q2(b) Write a complete program | 20 + 25 |
| 1 · Theory | Q3 Design an algorithm: (a) pseudocode + flowchart, (b) trace | 25 + 10 |
| 1 · Theory | Bonus essay (optional) | +10 |
| 2 · Coding | Q1 Search and sort with required functions | 50 |
| 2 · Coding | Q2 Switch calling tool functions with loops | 50 |

Each question has 10 versions: `decks/set-01` ... `set-10` are full practice finals, `decks/q-*` drill one question.

**Read [GUIDE.md](GUIDE.md)**: how to run it, how a slide is built, how to add exercises, how to publish it.

Quick start:

```bash
quarto preview                    # run it on your computer (live reload)
python3 tools/build_final.py                       # check every answer, write the decks and index.qmd
python3 tools/build_final.py --check final_bonus   # check one question bank
quarto render                     # build the site into docs/ for GitHub Pages
```

The site is served by GitHub Pages from `main` → `/docs`: push and it updates within a minute.
