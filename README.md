# ENGG 140 Midterm Practice (Quarto + reveal.js)

74 midterm exercises in 7 slide decks, **one slide per exercise**. The question is on the left;
the answer (output, solution, fixed code, trace table) appears on the next click; the full
explanation is in the speaker notes (press **S**). Every answer was checked by compiling and running the code.

| Deck | Topic |
|---|---|
| 1 | Basics: variables, input/output, arithmetic |
| 2 | Conditions: if, else, logical operators, switch |
| 3 | Loops: for, while, do-while, nested loops |
| 4 | Functions |
| 5 | Strings and characters |
| 6 | Problem solving: trace, pseudocode, flowcharts, loop work |
| 7 | Mock midterm: mixed exercises |

**Read [GUIDE.md](GUIDE.md)**: how to run it, how a slide is built, how to add exercises, how to publish it.

Quick start:

```bash
quarto preview                    # run it on your computer (live reload)
python3 tools/build_slides.py     # after editing tools/exercises.py
quarto render                     # build the site into docs/ for GitHub Pages
```

The finished site is already in `docs/`: to publish, push this folder to GitHub and set
**Settings → Pages → main → /docs**.
