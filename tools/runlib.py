import subprocess, hashlib, os, html, re
BUILD = "/tmp/sitebuild"; os.makedirs(BUILD, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))

def compile_cpp(code, echo=True):
    h = hashlib.md5((code + str(echo)).encode()).hexdigest()[:12]
    src, exe = f"{BUILD}/{h}.cpp", f"{BUILD}/{h}"
    if not os.path.exists(exe):
        open(src, "w").write(code)
        cmd = ["g++", "-std=c++17", "-Wall", "-o", exe, src]
        if echo: cmd[1:1] = ["-include", f"{HERE}/echo.h"]
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode != 0:
            raise SystemExit(f"COMPILE ERROR\n{code}\n{p.stderr}")
        if "warning" in p.stderr and "unused" not in p.stderr:
            print("WARNING:", p.stderr[:400])
    return exe

def run(code, inputs=(), echo=True):
    exe = compile_cpp(code, echo)
    stdin = "\n".join(str(x) for x in inputs) + ("\n" if inputs else "")
    p = subprocess.run([exe], input=stdin, capture_output=True, text=True, timeout=5)
    out = p.stdout
    if echo:
        # a token echoed after the program ended without reading it never happens; strip markers at end
        out = out.replace("\x01\x02", "")
    return out

def transcript_html(out):
    t = html.escape(out.rstrip("\n"))
    t = t.replace("\x01", "<strong>").replace("\x02", "</strong>")
    return f'<pre class="run">{t}</pre>'

def plain(out):
    return out.replace("\x01", "").replace("\x02", "")
