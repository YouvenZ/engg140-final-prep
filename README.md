# ENGG 140 Final Exam Practice (Quarto + reveal.js)

**Live site: https://youvenz.github.io/engg140-final-prep/**

149 C++ exercises in 12 slide decks, **one slide per exercise**. The question is on the left;
the answer card (output, solution, fixed code, trace table) appears on the next click; the full
explanation is in the speaker notes (press **S**). Every answer was checked by compiling and running the code.

| Deck | Topic | |
|---|---|---|
| 1 | Basics: variables, input/output, arithmetic | review |
| 2 | Conditions: if, else, logical operators, switch | review |
| 3 | Loops: for, while, do-while, nested loops | review |
| 4 | Functions | review |
| 5 | Strings and characters | review |
| 6 | Problem solving: trace, pseudocode, flowcharts, loop work | review |
| 7 | Mock midterm: mixed exercises | review |
| 8 | Arrays and vectors | **final** |
| 9 | 2D arrays and tables | **final** |
| 10 | Searching and sorting | **final** |
| 11 | Functions II: references, arrays as parameters, recursion | **final** |
| 12 | Mock final: mixed exercises | **final** |

**Read [GUIDE.md](GUIDE.md)**: how to run it, how a slide is built, how to add exercises, how to publish it.

Quick start:

```bash
quarto preview                    # run it on your computer (live reload)
python3 tools/build_slides.py     # after editing tools/exercises.py or tools/ex_*.py (also rewrites index.qmd)
python3 tools/check_set.py ex_arrays   # check one exercise set on its own
python3 tools/fit_slides.py       # shrink slides that overflow (needs Playwright)
quarto render                     # build the site into docs/ for GitHub Pages
```

The site is served by GitHub Pages from `main` → `/docs`: push and it updates within a minute.
