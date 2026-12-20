#!/usr/bin/env python3
"""Build an editable 16:9 academic .pptx from a JSON deck spec.

Usage:
    python build_pptx.py deck.json out.pptx [--force]

Spec (UTF-8 JSON):
{
  "meta": {"title": "...", "subtitle": "...", "authors": "...", "venue": "...",
           "date": "2026-11-23", "target_minutes": 8, "lang_slides": "en",
           "stage": "in_progress|completed", "theme": "light|dark", "accent": "#1F5AA6",
           "font": "Calibri", "footer": "short paper name"},
  "slides": [
    {"type": "title"},                                      # uses meta
    {"type": "section", "title": "...", "subtitle": "..."},
    {"type": "bullets", "title": "Takeaway headline", "bullets": ["a", ["sub1","sub2"], "b"],
     "callout": "optional key message box"},
    {"type": "figure", "title": "...", "image": "path.png", "caption": "Source: ... n=..",
     "bullets": ["optional side bullets"], "callout": "..."},
    {"type": "two_figures", "title": "...", "images": ["a.png","b.png"], "captions": ["..",".."]},
    {"type": "table", "title": "...", "columns": ["Method","Acc"], "rows": [["A","0.81 ± 0.02"]],
     "highlight_rows": [1], "caption": "...", "callout": "..."},
    {"type": "two_column", "title": "...", "left_title": "...", "left": [..], "right_title": "...", "right": [..]},
    {"type": "diagram", "title": "...", "steps": ["Data","Model","Eval"], "caption": "..."},
    {"type": "stat", "title": "...", "stats": [{"value": "+4.1 pp", "label": "accuracy (95% CI 2.0-6.2)"}],
     "caption": "..."},
    {"type": "equation", "title": "...", "equation": "plain-text or unicode eq", "image": "optional rendered eq png",
     "bullets": ["where ..."]},
    {"type": "closing", "title": "Takeaways", "bullets": [...], "contact": "..."}
  ]
}
Every slide may also carry: "notes" (speaker script -> speaker notes), "seconds" (int),
"label" ("PRELIMINARY" etc. badge), "sources" (ignored by builder, used for traceability).
Relative image paths resolve against the spec file's directory.
"""
import json, os, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

W, H = Inches(13.333), Inches(7.5)
MARGIN = Inches(0.6)


def rgb(hexs):
    hexs = hexs.lstrip("#")
    return RGBColor(int(hexs[0:2], 16), int(hexs[2:4], 16), int(hexs[4:6], 16))


class Theme:
    def __init__(self, meta):
        dark = meta.get("theme", "light") == "dark"
        self.bg = rgb("16202E" if dark else "FFFFFF")
        self.fg = rgb("F2F4F7" if dark else "1D2433")
        self.muted = rgb("A9B3C1" if dark else "5B6475")
        self.accent = rgb(meta.get("accent", "#1F5AA6"))
        self.soft = rgb("22324A" if dark else "EEF3FA")
        self.warn = rgb("C2410C")
        self.font = meta.get("font", "Calibri")


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def textbox(slide, x, y, w, h, T, text="", size=20, bold=False, color=None, align=PP_ALIGN.LEFT,
            anchor=MSO_ANCHOR.TOP, italic=False):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right"):
        setattr(tf, m, Inches(0.05))
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    f = r.font
    f.size, f.bold, f.italic, f.name = Pt(size), bold, italic, T.font
    f.color.rgb = color or T.fg
    return tb


def add_bullets(slide, x, y, w, h, T, bullets, size=22):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    first = True

    def para(text, level):
        nonlocal first
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.level = level
        p.space_after = Pt(10 if level == 0 else 4)
        r = p.add_run()
        r.text = ("•  " if level == 0 else "–  ") + str(text)
        r.font.size = Pt(size if level == 0 else size - 4)
        r.font.name = T.font
        r.font.color.rgb = T.fg if level == 0 else T.muted

    for b in bullets or []:
        if isinstance(b, list):
            for s in b:
                para(s, 1)
        else:
            para(b, 0)
    return tb


def header(slide, T, title, meta, idx, total, label=None):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.18), H)
    bar.fill.solid(); bar.fill.fore_color.rgb = T.accent; bar.line.fill.background()
    textbox(slide, MARGIN, Inches(0.35), W - 2 * MARGIN - Inches(2.2), Inches(1.0), T, title,
            size=30, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if label:
        b = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, W - MARGIN - Inches(2.1), Inches(0.55),
                                   Inches(2.1), Inches(0.5))
        b.fill.solid(); b.fill.fore_color.rgb = T.warn; b.line.fill.background()
        tf = b.text_frame; tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        r = tf.paragraphs[0].add_run(); r.text = label
        r.font.size, r.font.bold, r.font.name = Pt(13), True, T.font
        r.font.color.rgb = RGBColor(255, 255, 255)
    foot = meta.get("footer") or meta.get("title", "")
    textbox(slide, MARGIN, H - Inches(0.5), Inches(9), Inches(0.35), T, foot, size=11, color=T.muted)
    textbox(slide, W - MARGIN - Inches(1.2), H - Inches(0.5), Inches(1.2), Inches(0.35), T,
            f"{idx}/{total}", size=11, color=T.muted, align=PP_ALIGN.RIGHT)


BODY_Y = Inches(1.5)
BODY_H = H - BODY_Y - Inches(0.75)


def callout(slide, T, text, y=None, h=Inches(0.85)):
    y = y if y is not None else H - Inches(0.75) - h
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN, y, W - 2 * MARGIN, h)
    box.fill.solid(); box.fill.fore_color.rgb = T.soft; box.line.color.rgb = T.accent
    tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text
    r.font.size, r.font.bold, r.font.name = Pt(20), True, T.font
    r.font.color.rgb = T.fg
    return h


def picture_fit(slide, path, x, y, w, h):
    from PIL import Image
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(w / iw, h / ih)
    pw, ph = int(iw * scale), int(ih * scale)
    return slide.shapes.add_picture(path, x + (w - pw) // 2, y + (h - ph) // 2, pw, ph)


def resolve(base, p):
    if not p:
        return None
    q = p if os.path.isabs(p) else os.path.join(base, p)
    if not os.path.exists(q):
        sys.exit(f"ERROR: image not found: {q}")
    return q


def build(spec, base, out):
    meta = spec.get("meta", {})
    T = Theme(meta)
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    blank = prs.slide_layouts[6]
    slides = spec["slides"]
    n = len(slides)
    for i, s in enumerate(slides, 1):
        sl = prs.slides.add_slide(blank)
        set_bg(sl, T.bg)
        t = s.get("type", "bullets")
        body_bottom = H - Inches(0.75)
        if t == "title":
            band = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(2.2), W, Inches(0.08))
            band.fill.solid(); band.fill.fore_color.rgb = T.accent; band.line.fill.background()
            textbox(sl, MARGIN, Inches(2.5), W - 2 * MARGIN, Inches(1.8), T, s.get("title", meta.get("title", "")),
                    size=38, bold=True, anchor=MSO_ANCHOR.TOP)
            if meta.get("subtitle") or s.get("subtitle"):
                textbox(sl, MARGIN, Inches(4.3), W - 2 * MARGIN, Inches(0.8), T,
                        s.get("subtitle", meta.get("subtitle", "")), size=22, color=T.muted)
            info = " · ".join(x for x in [meta.get("authors"), meta.get("venue"), meta.get("date")] if x)
            textbox(sl, MARGIN, Inches(5.4), W - 2 * MARGIN, Inches(0.8), T, info, size=18, color=T.muted)
            if s.get("label"):
                textbox(sl, MARGIN, Inches(1.4), Inches(5), Inches(0.5), T, s["label"], size=14, bold=True, color=T.warn)
        elif t == "section":
            set_bg(sl, T.accent)
            textbox(sl, MARGIN, Inches(2.6), W - 2 * MARGIN, Inches(1.4), T, s.get("title", ""), size=40, bold=True,
                    color=RGBColor(255, 255, 255), anchor=MSO_ANCHOR.MIDDLE)
            if s.get("subtitle"):
                textbox(sl, MARGIN, Inches(4.0), W - 2 * MARGIN, Inches(1), T, s["subtitle"], size=22,
                        color=RGBColor(235, 240, 250))
        else:
            header(sl, T, s.get("title", ""), meta, i, n, s.get("label"))
            if s.get("callout"):
                ch = callout(sl, T, s["callout"])
                body_bottom -= ch + Inches(0.15)
            bh = body_bottom - BODY_Y
            bw = W - 2 * MARGIN
            if t == "bullets" or t == "closing":
                add_bullets(sl, MARGIN, BODY_Y, bw, bh, T, s.get("bullets"), size=s.get("font_size", 24))
                if t == "closing" and s.get("contact"):
                    textbox(sl, MARGIN, body_bottom - Inches(0.5), bw, Inches(0.45), T, s["contact"], size=16,
                            color=T.muted)
            elif t in ("figure", "equation"):
                img = resolve(base, s.get("image"))
                cap_h = Inches(0.45) if s.get("caption") else 0
                side = s.get("bullets")
                fw = int(bw * 0.62) if side else bw
                if t == "equation" and not img:
                    eq = textbox(sl, MARGIN, BODY_Y, bw, Inches(1.4), T, s.get("equation", ""), size=30,
                                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, italic=True)
                    add_bullets(sl, MARGIN, BODY_Y + Inches(1.6), bw, bh - Inches(1.6), T, side or [], size=20)
                else:
                    if img:
                        picture_fit(sl, img, MARGIN, BODY_Y, fw, bh - cap_h)
                    if side:
                        add_bullets(sl, MARGIN + fw + Inches(0.3), BODY_Y, bw - fw - Inches(0.3), bh - cap_h, T,
                                    side, size=s.get("font_size", 19))
                if s.get("caption"):
                    textbox(sl, MARGIN, body_bottom - cap_h, bw, cap_h, T, s["caption"], size=13, color=T.muted,
                            italic=True)
            elif t == "two_figures":
                imgs = [resolve(base, p) for p in s.get("images", [])][:2]
                caps = s.get("captions", ["", ""])
                gw = (bw - Inches(0.4)) // 2
                for k, p in enumerate(imgs):
                    x = MARGIN + k * (gw + Inches(0.4))
                    picture_fit(sl, p, x, BODY_Y, gw, bh - Inches(0.55))
                    if k < len(caps) and caps[k]:
                        textbox(sl, x, body_bottom - Inches(0.5), gw, Inches(0.5), T, caps[k], size=13,
                                color=T.muted, italic=True, align=PP_ALIGN.CENTER)
            elif t == "table":
                cols, rows = s["columns"], s["rows"]
                cap_h = Inches(0.45) if s.get("caption") else 0
                rh = Inches(0.5)
                th = min(bh - cap_h, rh * (len(rows) + 1))
                gt = sl.shapes.add_table(len(rows) + 1, len(cols), MARGIN, BODY_Y, bw, th).table
                hl = set(s.get("highlight_rows", []))
                fs = Pt(s.get("font_size", 18 if len(rows) <= 6 else 14))
                for c, name in enumerate(cols):
                    cell = gt.cell(0, c); cell.text = str(name)
                    cell.fill.solid(); cell.fill.fore_color.rgb = T.accent
                    for p in cell.text_frame.paragraphs:
                        for r in p.runs:
                            r.font.bold, r.font.size, r.font.name = True, fs, T.font
                            r.font.color.rgb = RGBColor(255, 255, 255)
                for ri, row in enumerate(rows, 1):
                    for c, v in enumerate(row):
                        cell = gt.cell(ri, c); cell.text = str(v)
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = T.soft if ri in hl else T.bg
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                r.font.size, r.font.name = fs, T.font
                                r.font.bold = ri in hl
                                r.font.color.rgb = T.fg
                if s.get("caption"):
                    textbox(sl, MARGIN, body_bottom - cap_h, bw, cap_h, T, s["caption"], size=13, color=T.muted,
                            italic=True)
            elif t == "two_column":
                gw = (bw - Inches(0.5)) // 2
                for k, side in enumerate(("left", "right")):
                    x = MARGIN + k * (gw + Inches(0.5))
                    y = BODY_Y
                    if s.get(f"{side}_title"):
                        textbox(sl, x, y, gw, Inches(0.55), T, s[f"{side}_title"], size=22, bold=True, color=T.accent)
                        y += Inches(0.65)
                    add_bullets(sl, x, y, gw, body_bottom - y, T, s.get(side, []), size=s.get("font_size", 20))
            elif t == "diagram":
                steps = s.get("steps", [])
                k = max(len(steps), 1)
                gap = Inches(0.45)
                bwid = (bw - gap * (k - 1)) // k
                y = BODY_Y + Inches(1.0)
                for j, st in enumerate(steps):
                    x = MARGIN + j * (bwid + gap)
                    box = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, bwid, Inches(1.6))
                    box.fill.solid(); box.fill.fore_color.rgb = T.soft; box.line.color.rgb = T.accent
                    tf = box.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
                    r = p.add_run(); r.text = str(st)
                    r.font.size, r.font.name, r.font.color.rgb = Pt(18 if k <= 4 else 15), T.font, T.fg
                    if j < k - 1:
                        a = sl.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + bwid + Inches(0.07), y + Inches(0.6),
                                                gap - Inches(0.14), Inches(0.4))
                        a.fill.solid(); a.fill.fore_color.rgb = T.accent; a.line.fill.background()
                if s.get("bullets"):
                    add_bullets(sl, MARGIN, y + Inches(1.9), bw, body_bottom - y - Inches(1.9), T, s["bullets"], 18)
                if s.get("caption"):
                    textbox(sl, MARGIN, body_bottom - Inches(0.45), bw, Inches(0.45), T, s["caption"], size=13,
                            color=T.muted, italic=True)
            elif t == "stat":
                stats = s.get("stats", [])
                k = max(len(stats), 1)
                gap = Inches(0.4)
                sw = (bw - gap * (k - 1)) // k
                for j, st in enumerate(stats):
                    x = MARGIN + j * (sw + gap)
                    textbox(sl, x, BODY_Y + Inches(0.6), sw, Inches(1.4), T, st.get("value", ""), size=54, bold=True,
                            color=T.accent, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
                    textbox(sl, x, BODY_Y + Inches(2.1), sw, Inches(1.2), T, st.get("label", ""), size=18,
                            color=T.muted, align=PP_ALIGN.CENTER)
                if s.get("caption"):
                    textbox(sl, MARGIN, body_bottom - Inches(0.45), bw, Inches(0.45), T, s["caption"], size=13,
                            color=T.muted, italic=True)
            else:
                sys.exit(f"ERROR: unknown slide type '{t}' on slide {i}")
        if s.get("notes"):
            sl.notes_slide.notes_text_frame.text = s["notes"]
    prs.save(out)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 2:
        sys.exit(__doc__)
    spec_path, out = a
    if os.path.exists(out) and "--force" not in sys.argv:
        sys.exit(f"ERROR: {out} exists; refusing to overwrite (pass --force only with user permission)")
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    build(spec, os.path.dirname(os.path.abspath(spec_path)), out)
    print(f"OK: wrote {out} ({len(spec['slides'])} slides)")


if __name__ == "__main__":
    main()
