"""Build narrated MP4 video lectures from lecture content modules.

Usage: python build.py lecture1 [lecture2 ...]
Each lectureN.py defines TITLE (str) and SLIDES (list of dicts):
  title     - slide heading
  bullets   - list of strings (optional)
  box       - (label, [lines]) highlighted example box (optional)
  code      - [lines] monospace box (optional)
  table     - [[header...], [row...], ...] (optional)
  say       - narration text (required)
"""
import asyncio, importlib, os, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont
import edge_tts

W, H = 1280, 720
F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
T_FONT = font("segoeuib.ttf", 40)
B_FONT = font("segoeui.ttf", 27)
BOX_LBL = font("segoeuib.ttf", 22)
BOX_FONT = font("segoeui.ttf", 24)
CODE_FONT = font("consola.ttf", 22)
TAB_FONT = font("segoeui.ttf", 21)
TAB_BOLD = font("segoeuib.ttf", 21)
FOOT = font("segoeui.ttf", 17)

NAVY = (24, 42, 74); ACCENT = (232, 145, 40); INK = (30, 30, 30)
BOXBG = (255, 244, 225); CODEBG = (236, 240, 246); GRID = (180, 186, 196)
VOICE = "en-US-AndrewNeural"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines


def render(slide, idx, total, lec_title, path):
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.rectangle([0, 92, W, 98], fill=ACCENT)
    title = slide["title"]
    tf = T_FONT
    while d.textlength(title, font=tf) > W - 80 and tf.size > 26:
        tf = font("segoeuib.ttf", tf.size - 2)
    d.text((40, 46), title, font=tf, fill="white", anchor="lm")
    y, x, maxw = 122, 50, W - 100

    for b in slide.get("bullets", []):
        sub = b.startswith("-")
        txt = b.lstrip("- ")
        ind = 40 if sub else 0
        lines = wrap(d, txt, B_FONT, maxw - 30 - ind)
        r = 5 if not sub else 4
        cy = y + 19
        if sub:
            d.ellipse([x + ind + 4 - r, cy - r, x + ind + 4 + r, cy + r], outline=NAVY, width=2)
        else:
            d.ellipse([x + 4 - r, cy - r, x + 4 + r, cy + r], fill=ACCENT)
        for ln in lines:
            d.text((x + 24 + ind, y), ln, font=B_FONT, fill=INK)
            y += 37
        y += 6

    if "table" in slide:
        rows = slide["table"]
        ncol = len(rows[0])
        colw = [maxw / ncol] * ncol
        if "colw" in slide:
            s = sum(slide["colw"]); colw = [maxw * c / s for c in slide["colw"]]
        y += 4
        for ri, row in enumerate(rows):
            cells = [wrap(d, str(c), TAB_BOLD if ri == 0 else TAB_FONT, colw[i] - 20) for i, c in enumerate(row)]
            rh = max(len(c) for c in cells) * 28 + 14
            cx = x
            for i, c in enumerate(cells):
                fill = NAVY if ri == 0 else ((246, 247, 250) if ri % 2 else "white")
                d.rectangle([cx, y, cx + colw[i], y + rh], fill=fill, outline=GRID)
                ty = y + 7
                for ln in c:
                    d.text((cx + 10, ty), ln, font=TAB_BOLD if ri == 0 else TAB_FONT,
                           fill="white" if ri == 0 else INK)
                    ty += 28
                cx += colw[i]
            y += rh
        y += 14

    if "code" in slide:
        lines = slide["code"]
        h = len(lines) * 31 + 22
        d.rounded_rectangle([x, y, x + maxw, y + h], radius=10, fill=CODEBG, outline=GRID)
        ty = y + 11
        for ln in lines:
            d.text((x + 18, ty), ln, font=CODE_FONT, fill=(20, 40, 90))
            ty += 31
        y += h + 14

    if "box" in slide:
        label, lines = slide["box"]
        wrapped = []
        for ln in lines:
            wrapped += wrap(d, ln, BOX_FONT, maxw - 40) or [""]
        h = 44 + len(wrapped) * 33 + 10
        d.rounded_rectangle([x, y, x + maxw, y + h], radius=10, fill=BOXBG, outline=ACCENT, width=2)
        d.text((x + 18, y + 10), label.upper(), font=BOX_LBL, fill=(180, 95, 10))
        ty = y + 44
        for ln in wrapped:
            d.text((x + 18, ty), ln, font=BOX_FONT, fill=INK)
            ty += 33
        y += h

    if y > H - 40:
        print(f"  WARNING: slide {idx} '{title}' overflows ({y}px)")
    d.line([40, H - 38, W - 40, H - 38], fill=GRID)
    d.text((40, H - 20), lec_title, font=FOOT, fill=(110, 110, 110), anchor="lm")
    d.text((W - 40, H - 20), f"{idx} / {total}", font=FOOT, fill=(110, 110, 110), anchor="rm")
    im.save(path)


async def tts(text, path, voice=VOICE):
    for attempt in range(15):
        try:
            await asyncio.wait_for(
                edge_tts.Communicate(text, voice, rate="-5%").save(path), timeout=120)
            if os.path.getsize(path) > 0:
                return
        except Exception as e:
            print("  tts retry", attempt, str(e)[:80])
            if os.path.exists(path):
                os.remove(path)
        await asyncio.sleep(10 + attempt * 5)
    raise RuntimeError("tts failed")


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def build(modname, lang="en"):
    mod = importlib.import_module(modname)
    voice, outname = VOICE, mod.FILENAME
    if lang == "hi":
        says = importlib.import_module(modname + "_hi").SAY
        assert len(says) == len(mod.SLIDES), (len(says), len(mod.SLIDES))
        for sl, t in zip(mod.SLIDES, says):
            sl["say"] = t
        voice = "hi-IN-MadhurNeural"
        outname = mod.FILENAME.replace(".mp4", " (Hindi).mp4")
    work = os.path.join(HERE, "_work", modname + ("_" + lang if lang != "en" else ""))
    os.makedirs(work, exist_ok=True)
    total = len(mod.SLIDES)
    segs = []
    for i, s in enumerate(mod.SLIDES, 1):
        png, mp3, mp4 = (os.path.join(work, f"s{i:02d}.{e}") for e in ("png", "mp3", "mp4"))
        render(s, i, total, mod.TITLE, png)
        if not os.path.exists(mp3) or os.path.getsize(mp3) == 0 or s.get("_force"):
            asyncio.run(tts(s["say"], mp3, voice))
        run(["ffmpeg", "-y", "-loop", "1", "-framerate", "2", "-i", png, "-i", mp3,
             "-af", "apad=pad_dur=0.8", "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
             "-r", "24", "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", mp4])
        segs.append(mp4)
        print(f"  slide {i}/{total} done")
    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p.replace(os.sep, '/')}'\n" for p in segs)
    out = os.path.join(OUT, outname)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", out],
                         capture_output=True, text=True).stdout
    print(modname, "->", out, round(float(json.loads(dur)["format"]["duration"]) / 60, 1), "min")


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    for m in sys.argv[1:]:
        build(*m.split(":"))
