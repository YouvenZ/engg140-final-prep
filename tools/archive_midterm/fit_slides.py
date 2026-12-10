#!/usr/bin/env python3
"""Makes every exercise slide fit: renders the decks, measures each slide with its answer shown,
and gives slides that overflow a smaller size step (.fit1 ... .fit4), saved in tools/fit.json.
Needs Quarto and Playwright. Run it after adding exercises:  python3 tools/fit_slides.py"""
import functools, http.server, json, os, subprocess, sys, threading
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import exercises  # noqa: E402

MEASURE = """() => { const s = Reveal.getCurrentSlide();
  const f = document.querySelector('.footer'); const limit = f ? f.getBoundingClientRect().top : innerHeight;
  let m = 0; s.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.height > 0 && r.bottom > m) m = r.bottom; });
  let wide = 0; s.querySelectorAll('pre').forEach(p => { if (p.scrollWidth > p.clientWidth + 2) wide = 1; });
  return [(s.querySelector('h2 .ttl') || s.querySelector('h2') || {}).textContent || '', m - limit, wide]; }"""


def measure():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=os.path.join(ROOT, "docs")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    over = {}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1600, "height": 900})
        for deck_id, _ in exercises.DECKS:
            pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/decks/{deck_id}.html"); pg.wait_for_timeout(1200)
            for i in range(pg.evaluate("Reveal.getTotalSlides()")):
                pg.evaluate(f"Reveal.slide({i}); Reveal.getCurrentSlide().querySelectorAll('.fragment').forEach(f => f.classList.add('visible'))")
                pg.wait_for_timeout(100)
                title, o, wide = pg.evaluate(MEASURE)
                if o > 0 or wide:
                    name = title.strip()
                    over[f"{deck_id}/{name}"] = (round(o), wide)
        b.close()
    srv.shutdown()
    return over


def build():
    subprocess.run([os.environ.get('BUILD_PY', 'python3'), os.path.join(HERE, 'build_slides.py')], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["quarto", "render"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    path = os.path.join(HERE, "fit.json")
    fit = json.load(open(path)) if os.path.exists(path) else {}
    for rnd in range(1, 6):
        build()
        over = measure()
        print(f"round {rnd}: {len(over)} slide(s) too big", ", ".join(over) if over else "")
        if not over:
            break
        for key in over:
            fit[key] = min(fit.get(key, 0) + 1, 4)
        json.dump(fit, open(path, "w"), indent=1, sort_keys=True)
    else:
        sys.exit("Some slides still do not fit at the smallest size: shorten them or split the exercise.")
    print("all slides fit")
