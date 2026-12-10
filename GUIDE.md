This guide explains how the midterm practice app is built, how to run it on your computer, how to add or change exercises, and how to put it online for your students.

## 1. What is in the folder

```text
engg140-midterm-prep/
├── _quarto.yml            the project settings (pages, menu, output folder)
├── index.qmd              the home page that lists the decks
├── guide.qmd              this guide as a web page (it includes GUIDE.md)
├── template.qmd           a demo deck of every slide feature used, to copy from
├── decks/                 the 7 exercise decks, one slide per exercise (generated)
├── assets/slides.scss     the look of the slides (fonts, colours, tags)
├── tools/exercises.py     THE EXERCISES: edit this file to add or change exercises
├── tools/build_slides.py  turns exercises.py into decks/*.qmd and checks every answer
├── tools/fit_slides.py    gives long slides a smaller text size so everything fits (tools/fit.json)
├── docs/                  the finished website, ready to publish
└── .github/workflows/     optional automatic publishing on GitHub
```

**Quarto** turns plain-text `.qmd` files (Markdown) into web pages. With `format: revealjs`, a `.qmd` file becomes a **reveal.js** slide deck that runs in any browser: no PowerPoint, nothing for students to install.

## 2. Install the tools (once)

| Tool | Needed for | Get it |
|---|---|---|
| Quarto | previewing and building the site | <https://quarto.org/docs/get-started/> (installer for Windows, Mac, Linux) |
| VS Code + the **Quarto** extension | editing with live preview (optional) | <https://code.visualstudio.com>, then Extensions → "Quarto" |
| Python 3 | regenerating the decks from `exercises.py` | <https://www.python.org/downloads/> |
| g++ | checking the answers by running the C++ code | Windows: MSYS2/MinGW (`pacman -S mingw-w64-ucrt-x86_64-gcc`); Mac: `xcode-select --install` |
| Playwright (Python) | only to redraw a **flowchart** exercise | `pip install playwright` then `playwright install chromium` |

Check Quarto works: open a terminal and type `quarto --version`.

## 3. See it running on your computer

Open a terminal **in the project folder** and run:

```bash
quarto preview
```

Your browser opens the home page. Click a deck. Every time you save a `.qmd` file, the page reloads by itself. Stop the preview with **Ctrl+C**.

To build the whole site into `docs/` (what you publish), run `quarto render`.

## 4. How a deck is made

### The header (front matter)

Every deck starts with settings between `---` lines:

```yaml
---
title: "Loops: for, while, do-while, nested loops"
format:
  revealjs:
    theme: [simple, ../assets/slides.scss]   # built-in theme + our own styles
    width: 1600                              # slide size; reveal.js scales it to the screen
    height: 900
    slide-number: c/t                        # "current/total" in the corner
    footer: "ENGG 140 midterm practice"
---
```

### One exercise = one slide

This is exactly the pattern of every exercise slide (open `template.qmd` to see it live):

````markdown
## 3.1 · A for loop that adds {.ex}                  <- "##" starts a new slide

[Predict the output]{.tag .k-predict} [Easy]{.tag .lvl}   <- the coloured labels

:::: {.columns}                                       <- two columns
::: {.column width="52%"}                             <- left: the question
What does this print?

```{.cpp}
int sum = 0;
for (int i = 1; i <= 5; i++) sum += i * 2;
cout << sum << endl;
```
:::
::: {.column .fragment .answer width="48%"}           <- right: hidden until the next click
**Output**

```text
30
```
:::
::::

::: {.notes}                                          <- speaker notes (press S)
It adds 2 + 4 + 6 + 8 + 10.
:::
````

The three ideas to remember:

- `## Title` starts a slide.
- `.fragment` makes a block appear **on the next click**: that is how the answer stays hidden.
- `::: {.notes}` holds notes that only the presenter sees (speaker view, key **S**).

## 5. Add or change an exercise

### The recommended way: edit `tools/exercises.py`

Each exercise is one `add(...)` call. The kind decides which fields you give:

| Kind | Fields | What the build checks |
|---|---|---|
| `predict` | `q`, `body` (or `full`), `expect`, `why` | the code prints exactly `expect` |
| `write` | `task`, `runs` (inputs of each sample run), `full` (the solution), `note` | the solution compiles; sample runs are produced by running it |
| `bug` | `q`, `body`/`full` (buggy), `fixed`/`fixed_full`, `buggy_out`, `expect`, `why` | the buggy code compiles, prints `buggy_out`; the fixed code prints `expect` |
| `trace` | `q`, `body`/`full`/`pseudo`, `cols`, `trace_body`/`trace_full`, `why` | the table rows are printed by `trace_body` (a copy of the code with `cout` lines) |
| `count` | `q`, `body`, `count_body`, `expect`, `why` | `count_body` prints `expect` |
| `concept` | `q`, `answer`, `why` (optional `flow`: a Mermaid flowchart) | nothing to run |

`body` is code that goes **inside** `main()` (the slide shows it without the wrapper); `full` is a complete program.

Example: add a new "predict" exercise to the loops deck:

```python
add("03-loops", "predict", "Counting down", "Easy",
    q="What does this print?",
    body='''for (int i = 10; i > 0; i -= 3)
    cout << i << " ";
cout << endl;''',
    expect="10 7 4 1 ",
    why="i takes 10, 7, 4, 1; at -2 the test i > 0 fails.")
```

Then rebuild and look at it:

```bash
python3 tools/build_slides.py    # writes decks/*.qmd and checks every answer
python3 tools/fit_slides.py      # optional: makes long slides fit (needs Playwright)
quarto preview
```

If an expected answer is wrong, the build **stops** and shows the expected and the real output, so a mistake can never reach your students.

### The quick way: write a slide by hand

Open a deck in `decks/`, copy an exercise slide, and change it. Note: running `build_slides.py` again **rewrites** the decks, so hand-made slides are lost. Keep them in a separate deck that is not generated (for example `decks/extra.qmd`), which Quarto renders automatically.

### A new deck

Add a line to `DECKS` at the top of `exercises.py`, for example `("08-arrays", "Arrays")`, and use `"08-arrays"` in your `add(...)` calls. Add the deck to the table in `index.qmd`.

## 6. Change the look

Edit `assets/slides.scss`. The top part sets Quarto variables:

```scss
$presentation-font-size-root: 34px;   // all text
$code-block-font-size: 0.62em;        // code
```

The bottom part is normal CSS (tag colours, the answer column border, and so on). Other built-in themes: `moon`, `night`, `serif`, `solarized`, `dark`: change `simple` in the deck header.

If one slide is too long, add the class `.smaller` to its title (`## 3.4 · Title {.ex .smaller}`) or split the exercise.

## 7. Present it

| Key | Action |
|---|---|
| → or space | next click: reveals the answer, then the next slide |
| S | speaker view: notes, next slide, timer |
| O or Esc | overview of all slides |
| F | full screen |
| B | black screen |
| Alt + click | zoom in |

**PDF for printing:** open a deck, add `?print-pdf` to the address (for example `.../decks/03-loops.html?print-pdf`), then print to PDF in Chrome. Each exercise is a page with its answer.

## 8. Put it online (GitHub Pages)

**Option A: publish the ready-made `docs/` folder (no tools needed)**

1. On github.com click **New repository**, name it, choose **Public**, **Create repository**.
2. Upload the project. The easiest is **GitHub Desktop** (*File → Add local repository*, then *Publish*). The web uploader takes 100 files at a time, so with it upload `docs` separately.
3. **Settings → Pages** → *Deploy from a branch* → branch **main**, folder **/docs** → **Save**.
4. After a minute: `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`.

After changing exercises: run `python3 tools/build_slides.py` (and `python3 tools/fit_slides.py`), then `quarto render`, then push again.

**Option B: let GitHub build it**

Run the workflow in `.github/workflows/publish.yml` from the **Actions** tab (*Render and publish → Run workflow*), then set Pages to branch **gh-pages**, folder **/ (root)**. GitHub then rebuilds the site from the `.qmd` files (it does not run the C++ checks: do those on your computer).

## 9. Troubleshooting

| Problem | Fix |
|---|---|
| `quarto: command not found` | Install Quarto, then open a **new** terminal. |
| The answer shows before the click | The answer column needs the class `.fragment`. |
| A slide is cut at the bottom | Run `python3 tools/fit_slides.py`, or add `.smaller` to its title, or shorten the code. |
| `build_slides.py` says WRONG ANSWER | Your `expect` differs from what the code really prints: fix `expect` (or the code). |
| `g++` not found when building | Install a C++ compiler (section 2) or only edit `.qmd` files by hand. |
| The GitHub page shows 404 | Wait a minute; check Pages uses the **/docs** folder of the **main** branch. |
