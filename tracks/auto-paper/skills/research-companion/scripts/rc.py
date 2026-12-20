#!/usr/bin/env python3
"""research-companion helper.

  rc.py init   [--dir PATH] [--project NAME]   create missing record files (never overwrites)
  rc.py status [--dir PATH]                    summary: anchor, gaps, pending decisions, drift, export staleness
  rc.py export [--dir PATH] [--src FILE] [--out FILE] [--pdf]   living_deck.md -> .pptx (+ optional PDF)
  rc.py stamp  [--dir PATH]                    set last_session in research_state.md to today
  rc.py next-id [--dir PATH] {D|U|E}           next free Decision/Understanding/Experiment id

Run from the project (repo) root. Record dir resolution: --dir, else the path in
./.research_companion_path, else ./research_companion.
"""
import argparse, datetime, os, re, shutil, subprocess, sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL / "templates"
FILES = ["research_anchor.md", "research_state.md", "living_deck.md", "research_history.md",
         "decision_log.md", "understanding_tracker.md", "advisor_questions.md", "sources.md"]
TODAY = datetime.date.today().isoformat()


def rec_dir(arg):
    if arg:
        return Path(arg)
    p = Path(".research_companion_path")
    if p.exists():
        return Path(p.read_text(encoding="utf-8").strip())
    return Path("research_companion")


def read(p):
    return p.read_text(encoding="utf-8") if p.exists() else ""


# ---------------------------------------------------------------- init
def cmd_init(a):
    d = rec_dir(a.dir)
    project = a.project or Path.cwd().name
    d.mkdir(parents=True, exist_ok=True)
    (d / "figures").mkdir(exist_ok=True)
    (d / "archive").mkdir(exist_ok=True)
    created, kept = [], []
    for f in FILES:
        t = d / f
        if t.exists():
            kept.append(f)
            continue
        txt = read(TEMPLATES / f).replace("{{DATE}}", TODAY).replace("{{PROJECT}}", project)
        t.write_text(txt, encoding="utf-8")
        created.append(f)
    if a.dir and str(Path(a.dir)) != "research_companion":
        Path(".research_companion_path").write_text(str(Path(a.dir)), encoding="utf-8")
    print(f"record dir: {d.resolve()}")
    print("created:", ", ".join(created) or "-")
    print("kept existing (untouched):", ", ".join(kept) or "-")


# ---------------------------------------------------------------- status
def cmd_status(a):
    d = rec_dir(a.dir)
    if not d.exists():
        print(f"NO RECORD at {d} -> run: rc.py init  (look for existing plan/slides first)")
        return 1
    missing = [f for f in FILES if not (d / f).exists()]
    anchor = read(d / "research_anchor.md")
    nc = lambda t: re.sub(r"<!--.*?-->", "", t, flags=re.S)
    state = nc(read(d / "research_state.md"))
    dec = nc(read(d / "decision_log.md"))
    und = read(d / "understanding_tracker.md")
    print(f"record dir: {d.resolve()}")
    if missing:
        print("missing files:", ", ".join(missing))
    m = re.search(r"Approved by researcher:\s*(\S+)", anchor)
    q = re.search(r"## Original research question\s*\n(.+)", anchor)
    print(f"anchor: approved={m.group(1) if m else '?'}; question={(q.group(1).strip() if q else '?')[:120]}")
    drafts = sum(l.count("[AI-DRAFT") for l in anchor.splitlines() if not l.startswith(">"))
    if drafts:
        print(f"  {drafts} anchor field(s) still AI-DRAFT")
    ls = re.search(r"last_session:\s*(\S+)", state)
    print(f"last_session: {ls.group(1) if ls else '?'}")
    drift = re.findall(r"^- \[OPEN\].*$", state, re.M)
    print(f"open drift flags: {len(drift)}")
    for x in drift:
        print("  ", x[:140])
    blocks = re.split(r"^## (?=D-\d+)", dec, flags=re.M)[1:]
    pend = [b.splitlines()[0] for b in blocks if re.search(r"Approval:\s*AWAITING", b)]
    print(f"decisions: {len(blocks)} total, {len(pend)} awaiting approval")
    for x in pend:
        print("   ", x)
    if blocks:
        print("  latest:", blocks[-1].splitlines()[0])
    rows = [r for r in und.splitlines() if re.match(r"\|\s*U-\d+", r)]
    counts = {}
    gaps = []
    for r in rows:
        c = [x.strip() for x in r.strip("|").split("|")]
        st = c[2] if len(c) > 2 else "?"
        counts[st] = counts.get(st, 0) + 1
        if st != "INDEPENDENTLY_EXPLAINED":
            gaps.append(f"{c[0]} {c[1]} [{st}]")
    print("understanding:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "no entries")
    for g in gaps[:10]:
        print("   gap:", g)
    pc = re.findall(r"^- U-\d+.*$", und.split("## Pending checkpoints")[-1].split("##")[0], re.M) if "## Pending checkpoints" in und else []
    print(f"pending checkpoints: {len(pc)}")
    deck, pptx = d / "living_deck.md", d / "living_deck.pptx"
    if deck.exists():
        n = len(split_slides(read(deck)))
        stale = (not pptx.exists()) or pptx.stat().st_mtime < deck.stat().st_mtime
        print(f"deck: {n} slides; pptx export {'STALE/MISSING' if stale else 'up to date'}")
    return 0


# ---------------------------------------------------------------- stamp / next-id
def cmd_stamp(a):
    p = rec_dir(a.dir) / "research_state.md"
    s = read(p)
    s2, n = re.subn(r"last_session:\s*\S+", f"last_session: {TODAY}", s, count=1)
    if not n:
        s2 = f"last_session: {TODAY}\n\n" + s
    p.write_text(s2, encoding="utf-8")
    print("last_session =", TODAY)


def cmd_next_id(a):
    d = rec_dir(a.dir)
    src = {"D": "decision_log.md", "U": "understanding_tracker.md", "E": "research_state.md"}[a.kind]
    txt = read(d / src)
    nums = [int(x) for x in re.findall(rf"\b{a.kind}-(\d+)", txt)]
    # ignore the template placeholder D-001 inside HTML comments
    txt_nc = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    nums = [int(x) for x in re.findall(rf"\b{a.kind}-(\d+)", txt_nc)]
    w = 2 if a.kind == "E" else 3
    print(f"{a.kind}-{(max(nums) + 1 if nums else 1):0{w}d}")


# ---------------------------------------------------------------- export
def split_slides(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    parts = re.split(r"^\s*---\s*$", md, flags=re.M)
    return [p.strip() for p in parts if p.strip()]


def parse_slide(txt):
    body, notes = txt, ""
    m = re.search(r"^Note:\s*$", txt, re.M)
    if m:
        body, notes = txt[:m.start()], txt[m.end():].strip()
    lines = body.strip().splitlines()
    title = ""
    if lines and lines[0].startswith("#"):
        title = lines[0].lstrip("#").strip()
        lines = lines[1:]
    return title, lines, notes


def strip_md(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"`(.+?)`", r"\1", s)
    return s


def add_runs(par, text, size):
    from pptx.util import Pt
    for i, chunk in enumerate(re.split(r"(\*\*.+?\*\*)", text)):
        if not chunk:
            continue
        r = par.add_run()
        bold = chunk.startswith("**") and chunk.endswith("**")
        r.text = strip_md(chunk[2:-2] if bold else chunk)
        r.font.size = Pt(size)
        r.font.bold = bold


def cmd_export(a):
    try:
        from pptx import Presentation
        from pptx.util import Inches, Pt
    except ImportError:
        print("python-pptx missing: pip install python-pptx")
        return 1
    d = rec_dir(a.dir)
    src = Path(a.src) if a.src else d / "living_deck.md"
    if not src.is_absolute() and not src.exists():
        src = d / src
    out = Path(a.out) if a.out else src.with_suffix(".pptx")
    slides = split_slides(read(src))
    if not slides:
        print("no slides in", src)
        return 1
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    W, H = prs.slide_width, prs.slide_height
    for idx, s in enumerate(slides):
        title, lines, notes = parse_slide(s)
        layout = prs.slide_layouts[0 if idx == 0 else 5]
        sl = prs.slides.add_slide(layout)
        sl.shapes.title.text = strip_md(title)
        for ph in list(sl.placeholders):
            if ph.placeholder_format.idx != 0:
                if idx == 0 and ph.placeholder_format.idx == 1:
                    ph.text = strip_md(" ".join(l for l in lines if l.strip()))
                else:
                    ph._element.getparent().remove(ph._element)
        if idx == 0:
            pass
        else:
            sl.shapes.title.top, sl.shapes.title.left = Inches(0.3), Inches(0.5)
            sl.shapes.title.width, sl.shapes.title.height = W - Inches(1), Inches(1.0)
            for p in sl.shapes.title.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(30)
            y = Inches(1.4)
            bullets, table, images = [], [], []
            for l in lines:
                if re.match(r"^\s*\|", l):
                    if re.match(r"^\s*\|[\s:\-|]+\|\s*$", l):
                        continue
                    table.append([c.strip() for c in l.strip().strip("|").split("|")])
                elif re.match(r"^\s*!\[.*\]\((.+)\)", l):
                    images.append(re.match(r"^\s*!\[.*\]\((.+)\)", l).group(1))
                elif l.strip():
                    bullets.append(l)
            if bullets:
                tb = sl.shapes.add_textbox(Inches(0.6), y, W - Inches(1.2), Inches(0.5) * len(bullets))
                tf = tb.text_frame
                tf.word_wrap = True
                for i, b in enumerate(bullets):
                    par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    lvl = (len(b) - len(b.lstrip())) // 2
                    txt = re.sub(r"^\s*([-*]|\d+\.)\s+", "", b)
                    par.level = min(lvl, 4)
                    add_runs(par, ("• " if re.match(r"^\s*[-*]\s", b) else "") + txt, 20 - 2 * min(lvl, 2))
                y += Inches(0.45) * len(bullets) + Inches(0.2)
            if table:
                ncol = max(len(r) for r in table)
                h = min(Inches(0.4) * len(table), H - y - Inches(0.3))
                gt = sl.shapes.add_table(len(table), ncol, Inches(0.6), y, W - Inches(1.2), h).table
                for ri, row in enumerate(table):
                    for ci in range(ncol):
                        cell = gt.cell(ri, ci)
                        cell.text = strip_md(row[ci]) if ci < len(row) else ""
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                r.font.size = Pt(14)
                y += h + Inches(0.2)
            for im in images:
                ip = (src.parent / im) if not Path(im).is_absolute() else Path(im)
                if ip.exists() and y < H - Inches(1):
                    pic = sl.shapes.add_picture(str(ip), Inches(0.6), y, height=min(Inches(4.5), H - y - Inches(0.3)))
                    y += pic.height + Inches(0.1)
                else:
                    tb = sl.shapes.add_textbox(Inches(0.6), y, Inches(8), Inches(0.4))
                    tb.text_frame.text = f"[missing figure: {im}]"
                    y += Inches(0.5)
        if notes:
            sl.notes_slide.notes_text_frame.text = notes
    prs.save(out)
    print(f"wrote {out} ({len(slides)} slides)")
    if a.pdf:
        pdf = out.with_suffix(".pdf")
        if shutil.which("pandoc"):
          try:
            r = subprocess.run(["pandoc", str(src), "-t", "beamer", "-o", str(pdf),
                                "--resource-path", str(src.parent)], capture_output=True, text=True,
                               timeout=90, stdin=subprocess.DEVNULL)
            print(f"wrote {pdf}" if r.returncode == 0 else f"PDF export failed (pandoc/LaTeX): {r.stderr[:400]}")
          except subprocess.TimeoutExpired:
            print("PDF export timed out (LaTeX may be installing packages); export PDF from the .pptx instead")
        else:
            print("PDF export skipped: pandoc not found (open the .pptx and save as PDF instead)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ["init", "status", "export", "stamp", "next-id"]:
        p = sub.add_parser(name)
        p.add_argument("--dir")
        if name == "init":
            p.add_argument("--project")
        if name == "export":
            p.add_argument("--src"); p.add_argument("--out"); p.add_argument("--pdf", action="store_true")
        if name == "next-id":
            p.add_argument("kind", choices=["D", "U", "E"])
    a = ap.parse_args()
    fn = {"init": cmd_init, "status": cmd_status, "export": cmd_export, "stamp": cmd_stamp, "next-id": cmd_next_id}[a.cmd]
    sys.exit(fn(a) or 0)


if __name__ == "__main__":
    main()
