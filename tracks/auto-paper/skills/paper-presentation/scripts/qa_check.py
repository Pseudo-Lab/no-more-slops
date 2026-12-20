#!/usr/bin/env python3
"""QA for a generated deck.

Usage:
    python qa_check.py presentation.pptx [--spec deck.json] [--script speaker_script.md]
                       [--minutes 8] [--render OUTDIR]

Checks:
  * file opens with python-pptx; 16:9
  * every shape inside slide bounds; overlapping text boxes / pictures
  * estimated text overflow per text frame (heuristic, chars-per-line by font size)
  * speaker notes present on every slide
  * spec "seconds" sum within +-10% of --minutes
  * speaker_script.md has one '## Slide N' section per slide, and its per-slide
    '(~Ns)' / '[N s]' / 'Duration: Ns' timings sum within +-10%
  * script word count vs. duration at 120-160 wpm (English) - warning only
  * --render: exports PNGs via LibreOffice (soffice) or MS PowerPoint COM (Windows) for visual review
Exit code 1 on any ERROR; warnings do not fail.
"""
import json, os, re, subprocess, sys, shutil
from pptx import Presentation
from pptx.util import Emu

errors, warns = [], []


def E(m): errors.append(m)
def Wn(m): warns.append(m)


def est_overflow(shape):
    if not shape.has_text_frame:
        return None
    tf = shape.text_frame
    w_in = shape.width / 914400 - 0.15
    h_in = shape.height / 914400 - 0.1
    if w_in <= 0 or h_in <= 0:
        return None
    total_h = 0.0
    for p in tf.paragraphs:
        txt = "".join(r.text for r in p.runs)
        size = None
        for r in p.runs:
            if r.font.size:
                size = r.font.size.pt
                break
        size = size or 18
        # CJK glyphs ~1.0em wide, latin ~0.5em
        em = size / 72.0
        width_units = sum(1.0 if ord(c) > 0x2E80 else 0.52 for c in txt) or 0.01
        lines = max(1, -(-int(width_units * em * 100) // int(max(w_in, 0.1) * 100)))
        total_h += lines * em * 1.2 + (p.space_after.pt / 72.0 if p.space_after else 0)
    return total_h, h_in


def check_pptx(path):
    try:
        prs = Presentation(path)
    except Exception as ex:
        E(f"cannot open pptx: {ex}")
        return None
    SW, SH = prs.slide_width, prs.slide_height
    if abs(SW / SH - 16 / 9) > 0.01:
        E(f"aspect ratio is not 16:9 ({SW}x{SH})")
    for i, s in enumerate(prs.slides, 1):
        boxes = []
        for sh in s.shapes:
            if sh.left is None:
                continue
            if sh.left < 0 or sh.top < 0 or sh.left + sh.width > SW + 10 or sh.top + sh.height > SH + 10:
                E(f"slide {i}: shape '{sh.name}' exceeds slide bounds")
            r = est_overflow(sh)
            if r and r[0] > r[1] * 1.05 and "".join(sh.text_frame.text.split()):
                E(f"slide {i}: text likely clipped in '{sh.name}' (needs ~{r[0]:.2f}in, has {r[1]:.2f}in): "
                  f"{sh.text_frame.text[:60]!r}")
            if (sh.has_text_frame and sh.text_frame.text.strip()) or sh.shape_type == 13:
                boxes.append(sh)
        for a in range(len(boxes)):
            for b in range(a + 1, len(boxes)):
                x, y = boxes[a], boxes[b]
                ox = min(x.left + x.width, y.left + y.width) - max(x.left, y.left)
                oy = min(x.top + x.height, y.top + y.height) - max(x.top, y.top)
                if ox > 914400 * 0.1 and oy > 914400 * 0.1:
                    Wn(f"slide {i}: '{x.name}' overlaps '{y.name}'")
        if not (s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()):
            Wn(f"slide {i}: no speaker notes")
    return prs


def check_timing(seconds, minutes, label):
    tot = sum(seconds)
    tgt = minutes * 60
    msg = f"{label}: total {tot}s ({tot/60:.1f} min) vs target {tgt}s"
    if abs(tot - tgt) > 0.10 * tgt:
        E(msg + " -> outside +-10%")
    else:
        print("OK  " + msg)


def check_script(path, nslides, minutes):
    txt = open(path, encoding="utf-8").read()
    secs = re.split(r"(?m)^##\s+Slide\s+(\d+)", txt)
    nums = [int(secs[k]) for k in range(1, len(secs), 2)]
    if nums != list(range(1, nslides + 1)):
        E(f"script slide sections {nums} do not match 1..{nslides}")
    durs = []
    for k in range(1, len(secs), 2):
        head = secs[k + 1].split("\n", 3)
        blob = "\n".join(head[:3])
        m = re.search(r"(\d+)\s*(?:s\b|sec|초)", blob)
        if m:
            durs.append(int(m.group(1)))
        else:
            E(f"script slide {secs[k]}: no duration found in heading/first lines (use e.g. '(~45 s)')")
    if minutes and durs:
        check_timing(durs, minutes, "script")
    words = len(re.findall(r"[A-Za-z']+", txt))
    cjk = len(re.findall(r"[\uac00-\ud7a3\u4e00-\u9fff\u3040-\u30ff]", txt))
    if minutes:
        if cjk > words:  # Korean ~ 300-380 syllables/min spoken
            rate = cjk / minutes
            if not 230 <= rate <= 420:
                Wn(f"script CJK density {rate:.0f} chars/min (typical spoken 280-380)")
        else:
            rate = words / minutes
            if not 110 <= rate <= 175:
                Wn(f"script density {rate:.0f} words/min (natural pace 120-160; includes headings)")


def render(path, outdir):
    os.makedirs(outdir, exist_ok=True)
    path = os.path.abspath(path)
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    for c in [r"C:\Program Files\LibreOffice\program\soffice.exe",
              "/Applications/LibreOffice.app/Contents/MacOS/soffice"]:
        if not soffice and os.path.exists(c):
            soffice = c
    if soffice:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", outdir, path],
                       check=False, capture_output=True, timeout=300)
        pdf = os.path.join(outdir, os.path.splitext(os.path.basename(path))[0] + ".pdf")
        if os.path.exists(pdf) and shutil.which("pdftoppm"):
            subprocess.run(["pdftoppm", "-png", "-r", "60", pdf, os.path.join(outdir, "slide")], check=False)
        print(f"RENDER: LibreOffice -> {outdir}")
        return True
    if os.name == "nt":
        ps = (
            "$ErrorActionPreference='Stop';"
            "$pp=New-Object -ComObject PowerPoint.Application;"
            f"$p=$pp.Presentations.Open('{path}',$true,$false,$false);"
            f"$p.Export('{os.path.abspath(outdir)}','PNG',1280,720);"
            "$p.Close();$pp.Quit()"
        )
        r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True,
                           timeout=300)
        if r.returncode == 0:
            print(f"RENDER: PowerPoint -> {outdir} (open the PNGs to inspect each slide)")
            return True
        Wn(f"PowerPoint render failed: {r.stderr.strip()[:300]}")
    Wn("no renderer available (install LibreOffice) - visual inspection skipped")
    return False


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    path = args[0]
    opt = {}
    k = 1
    while k < len(args):
        opt[args[k].lstrip("-")] = args[k + 1] if k + 1 < len(args) else ""
        k += 2
    minutes = float(opt["minutes"]) if opt.get("minutes") else None
    prs = check_pptx(path)
    n = len(prs.slides) if prs else 0
    print(f"slides: {n}")
    if opt.get("spec"):
        spec = json.load(open(opt["spec"], encoding="utf-8"))
        if len(spec["slides"]) != n:
            E(f"spec has {len(spec['slides'])} slides, pptx has {n}")
        minutes = minutes or spec.get("meta", {}).get("target_minutes")
        secs = [s.get("seconds") for s in spec["slides"]]
        if None in secs:
            E("spec: every slide needs 'seconds'")
        elif minutes:
            check_timing(secs, minutes, "spec")
    if opt.get("script"):
        check_script(opt["script"], n, minutes)
    if opt.get("render"):
        render(path, opt["render"])
    for w in warns:
        print("WARN  " + w)
    for e in errors:
        print("ERROR " + e)
    print("QA:", "FAIL" if errors else "PASS", f"({len(errors)} errors, {len(warns)} warnings)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
