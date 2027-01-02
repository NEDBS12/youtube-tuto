"""Draws the three diagrams used in the slides (slides/*.png)."""
import pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(__file__).parent
CSS = """<style>*{box-sizing:border-box}body{margin:0;width:1640px;height:740px;background:transparent;font-family:Inter,'Segoe UI',Arial;color:#EAF0FF;position:relative}
.b{position:absolute;background:#121A3C;border:2px solid #33407A;border-radius:20px;padding:22px 24px}
.t{font-weight:700;font-size:38px}.s{font-size:30px;color:#B4C0E4;line-height:1.4;margin-top:10px}.m{font-family:Consolas,monospace;font-size:28px}
.a{position:absolute;font-size:56px;color:#818CF8}.o{background:#5B4310;color:#FFD97A;border-radius:6px;padding:2px 4px}</style>"""
def box(x, y, w, h, t, s, c): return f'<div class="b" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{c}"><div class="t" style="color:{c}">{t}</div><div class="s">{s}</div></div>'
C, I, P, M, G = "#22D3EE", "#818CF8", "#C084FC", "#F472B6", "#34D399"
stages = [("1 · Read", "Tika turns the PDF into plain text", "sample-cv.pdf<br>→ text", C), ("2 · Split", "The splitter cuts the text into chunks", "300 tokens max<br>50 shared", I),
          ("3 · Embed", "bge-m3 turns each chunk into numbers", "1,024 numbers<br>per chunk", P), ("4 · Save", "pgvector stores one row per chunk", "text + numbers<br>+ label", G)]
pipe = "".join(box(i * 420, 150, 370, 440, t, f'{s}<br><br><span class="m" style="color:#fff">{m}</span>', c) + (f'<div class="a" style="left:{i*420+364}px;top:320px">➜</div>' if i < 3 else "") for i, (t, s, m, c) in enumerate(stages))
ov1 = "Lab CI, moving from one release a month to several releases a week…"
ov2 = "improvements. I review their changes… Languages: Java, SQL…"
chunks = (box(0, 40, 510, 640, "Chunk 1", f'Alex Martin<br>Java Backend Developer<br><br>Profile…<br>Northwind Bank…<br>Green Basket Retail…<br><br><span class="o">{ov1}</span>', C)
  + box(565, 40, 510, 640, "Chunk 2", f'<span class="o">{ov1}</span><br><br>Blue Harbor Logistics…<br>Claims Portal…<br>Energy Dashboard…<br><br><span class="o">{ov2}</span>', I)
  + box(1130, 40, 510, 640, "Chunk 3", f'<span class="o">{ov2}</span><br><br>Education…<br>Certifications…<br>Volunteering: I teach programming to teenagers…<br>Interests…', G))
def dot(x, y, t, c, q=False): return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:30px;height:30px;border-radius:50%;background:{c};{"outline:5px solid #fff;" if q else ""}"></div>'
  f'<div style="position:absolute;left:{x+46}px;top:{y-4}px;font-size:29px;white-space:nowrap;color:{c};font-weight:{700 if q else 500}">{t}</div>')
def ring(x, y, w, h, c): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:3px dashed {c};border-radius:50%;opacity:.6"></div>'
vmap = ('<div class="b" style="left:0;top:0;width:1640px;height:740px"></div>' + ring(50, 50, 760, 300, G) + dot(190, 130, "“helps young people learn”", "#FFFFFF", True) + dot(230, 225, "“teach programming to teenagers”", G)
  + ring(820, 370, 770, 300, C) + dot(960, 450, "“event streaming”", "#FFFFFF", True) + dot(1000, 545, "“two million messages a day, Kafka”", C)
  + dot(200, 570, "“trail running, board games”", P) + '<div style="position:absolute;right:36px;top:28px;font-size:24px;color:#B4C0E4">Simplified to 2 dimensions</div>')
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); g = b.new_page(viewport={"width": 1640, "height": 740}, device_scale_factor=1.5)
    for n, h in (("pipeline", pipe), ("chunks", chunks), ("map", vmap)):
        g.set_content(CSS + h); g.screenshot(path=str(OUT / f"{n}.png"), omit_background=True)
    b.close()
