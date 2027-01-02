"""Builds cv-to-pgvector.pptx (editable text, narration in the speaker notes) from script.json."""
import json, pathlib, re
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
ROOT = pathlib.Path(__file__).parent.parent
S = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
PX = 12192000 // 1920
rgb = RGBColor.from_string
COL = ["22D3EE", "818CF8", "C084FC", "F472B6", "34D399"]
prs = Presentation(); prs.slide_width, prs.slide_height = Emu(1920 * PX), Emu(1080 * PX)
def text(sl, x, y, w, h, s, size, color="EAF0FF", bold=False, mono=False, fill=None, anchor=MSO_ANCHOR.TOP, title=False):
    if title:
        b = sl.shapes.title; b.left, b.top, b.width, b.height = (Emu(v * PX) for v in (x, y, w, h))
    else: b = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, *(Emu(v * PX) for v in (x, y, w, h)))
    if not title:
        b.adjustments[0] = .04; b.shadow.inherit = False
        if fill: b.fill.solid(); b.fill.fore_color.rgb = rgb(fill); b.line.color.rgb = rgb("33407A")
        else: b.fill.background(); b.line.fill.background()
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for i, line in enumerate(s.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = 1
        for part in re.split(r"(\*\*.+?\*\*|\[\[.+?\]\]|`.+?`)", line):
            if not part: continue
            r = p.add_run(); r.font.size = Pt(size); r.font.name = "Consolas" if mono or part[0] == "`" else "Segoe UI"
            hl = part.startswith("[["); r.font.bold = bold or part.startswith("**")
            r.font.color.rgb = rgb("22D3EE" if hl else color); r.text = re.sub(r"^(\*\*|\[\[|`)|(\*\*|\]\]|`)$", "", part)
for sc in S["scenes"]:
    sl = prs.slides.add_slide(prs.slide_layouts[5]); sl.background.fill.solid(); sl.background.fill.fore_color.rgb = rgb("0A0F24")
    sl.notes_slide.notes_text_frame.text = "\n".join(l["say"] for l in sc["lines"])
    t = sc["type"]; mid = MSO_ANCHOR.MIDDLE
    if t in ("title", "outro"):
        text(sl, 200, 340, 1520, 260, sc["title"], 46, bold=True, title=True)
        text(sl, 200, 620, 1520, 110, sc["subtitle"], 24, "B4C0E4")
        text(sl, 200, 250, 1520, 70, sc.get("kicker", "Zero Cost AI"), 20, "818CF8"); continue
    if sc.get("kicker"): text(sl, 130, 50, 1400, 60, sc["kicker"], 16, "818CF8")
    text(sl, 130, 120, 1660, 120, sc["heading"], 38, bold=True, title=True, anchor=mid)
    if t == "bullets":
        for i, it in enumerate(sc["items"]): text(sl, 130, 290 + i * 130, 840, 124, f"{i+1}.  {it}", 20, anchor=mid)
        text(sl, 1010, 290, 780, 620, sc["card"]["title"] + "\n\n" + sc["card"]["code"], 17, mono=True, fill="121A3C")
    elif t == "compare":
        for k, x in (("left", 130), ("right", 1010)):
            text(sl, x, 290, 780, 90, sc[k]["title"], 24, "22D3EE", True, anchor=mid); text(sl, x, 390, 780, 480, sc[k]["body"], 24, fill="121A3C")
    elif t == "rows":
        for i, r in enumerate(sc["rows"]): text(sl, 130, 290 + i * 190, 1660, 165, f"**{r['label']}**\n{r['text']}", 24, fill="121A3C", anchor=mid)
        if sc.get("banner"): text(sl, 130, 880, 1660, 100, sc["banner"], 24, "34D399", True, anchor=mid)
    elif t == "cards":
        for i, c in enumerate(sc["cards"]): text(sl, 130 + i % 2 * 850, 290 + i // 2 * 320, 810, 280, f"**{i+1}. {c['title']}**\n{c['text']}", 24, fill="121A3C", anchor=mid)
    elif t == "checks":
        for i, it in enumerate(sc["items"]): text(sl, 130, 310 + i * 190, 1660, 160, f"✓  {it}", 28, fill="121A3C", anchor=mid)
    elif t == "shot": sl.shapes.add_picture(str(ROOT / sc["img"]), Emu(140 * PX), Emu(280 * PX), width=Emu(1640 * PX))
prs.core_properties.title = "How a CV becomes searchable by meaning"; prs.core_properties.author = prs.core_properties.last_modified_by = "Zero Cost AI"
out = ROOT / "cv-to-pgvector.pptx"; prs.save(out); print(out, len(prs.slides), "slides")
