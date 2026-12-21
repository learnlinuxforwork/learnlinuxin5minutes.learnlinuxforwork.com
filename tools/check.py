#!/usr/bin/env python3
"""Checks index.html before a push. Run: python3 tools/check.py"""
import re, subprocess, sys, pathlib, html.parser
root = pathlib.Path(__file__).resolve().parent.parent
page = root / "index.html"
src = page.read_text()
errors = []

# 1. Every container tag opens and closes in order.
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr","path","circle","rect","line","polyline","polygon"}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.stack.append((t,s.getpos()[0]))
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.stack: errors.append(f"line {s.getpos()[0]}: </{t}> closes nothing"); return
        o,l=s.stack.pop()
        if o!=t: errors.append(f"line {s.getpos()[0]}: </{t}> closes <{o}> opened on line {l}")
p=P(); p.feed(src)
for t,l in p.stack:
    if t not in ("html","body","head","p","li"): errors.append(f"line {l}: <{t}> is never closed")

# 2. The video box holds only the player.
m = re.search(r'<div class="video">(.*?)</div>\s*</div></section>', src, re.S)
if not m: errors.append("video box not found where expected (end of the hero section)")
else:
    inner = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    leftover = re.sub(r"<iframe\b[^>]*></iframe>", "", inner).strip()
    if leftover and 'class="ph"' not in leftover: errors.append(f"video box has stray content: {leftover[:80]!r}")

# 3. The page's scripts run: render it in headless Chrome and count what JS builds.
chrome = next((c for c in ("google-chrome","chromium","chromium-browser") if subprocess.run(["which",c],capture_output=True).returncode==0), None)
if chrome:
    dom = subprocess.run([chrome,"--headless=new","--no-sandbox","--disable-gpu","--virtual-time-budget=3000","--dump-dom",page.as_uri()],capture_output=True,text=True,timeout=60).stdout
    lessons = len(re.findall(r'<article[^>]*class="[^"]*lesson', dom)) or dom.count('class="lesson')
    chips = len(re.findall(r'<a href="#\w+"', dom.split('id="chips"',1)[-1].split("</div>",1)[0]))
    if lessons < 9: errors.append(f"only {lessons} lessons rendered (expected 9): a script error is likely")
    if chips < 9: errors.append(f"only {chips} chapter chips rendered (expected 9): a script error is likely")
else:
    print("warning: Chrome not found, skipped the script check")

if errors:
    print("index.html check FAILED:"); [print("  -", e) for e in errors]; sys.exit(1)
print("index.html check passed")
