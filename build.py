#!/usr/bin/env python3
"""Builds index.html from content.md. No installs needed.

    python3 build.py

What you can write in content.md
  # Section title            a new section (gets a nav link)
  # Title | Label            same, with a small label above the title
  ## Subheading / ### Small heading
  plain paragraphs           blank line between them
  **bold**, *italic*, `code`, [link text](https://...)
  - list item / 1. numbered item
  ![alt text](assets/photos/name.jpg "caption")   a figure. If the file isn't there yet,
                                                  the page shows a dashed "photo to add" box.
  ::: grid                   start a grid of figures (2 or 3 across); end with :::
  ::: wide                   a full-width figure block; end with :::
  > WRITE: note to self      a dashed writing slot. Delete it once you've written that part.
  <!-- comment -->           hidden note, not shown on the page

If a .webp with the same name sits next to a .jpg or .png, the page serves the .webp.
After replacing a photo, remake its .webp (or delete it):

    cwebp -q 80 -m 6 -sharp_yuv assets/photos/name.jpg -o assets/photos/name.webp

The build prints a word count per section (writing slots and captions don't count).
"""
import hashlib
import html, os, re, struct, sys, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "content.md")
OUT = os.path.join(ROOT, "index.html")
TPL = os.path.join(ROOT, "template.html")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
               lambda m: f'<a href="{m.group(2)}"' + (' rel="noopener"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    return s


missing = []


def has_audio(path):
    """True if the video has a sound track (needs ffprobe; without it, assume silent)."""
    import shutil, subprocess
    if not shutil.which("ffprobe"):
        return False
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                        "stream=index", "-of", "csv=p=0", path], capture_output=True, text=True)
    return bool(r.stdout.strip())


def image_size(path):
    """(width, height) as displayed, read from a PNG, GIF, JPEG or WebP header; None if unknown."""
    try:
        with open(path, "rb") as f:
            head = f.read(30)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                w, h = struct.unpack(">II", head[16:24])
            elif head[:6] in (b"GIF87a", b"GIF89a"):
                w, h = struct.unpack("<HH", head[6:10])
            elif head[:4] == b"RIFF" and head[8:16] == b"WEBPVP8 ":    # lossy
                w, h = (n & 0x3fff for n in struct.unpack("<HH", head[26:30]))
            elif head[:4] == b"RIFF" and head[8:16] == b"WEBPVP8L":    # lossless
                bits = struct.unpack("<I", head[21:25])[0]
                w, h = (bits & 0x3fff) + 1, (bits >> 14 & 0x3fff) + 1
            elif head[:4] == b"RIFF" and head[8:16] == b"WEBPVP8X":    # extended
                w, h = (int.from_bytes(head[i:i + 3], "little") + 1 for i in (24, 27))
            elif head[:2] == b"\xff\xd8":
                f.seek(2)
                turned = False
                while True:
                    ff, marker, n = struct.unpack(">BBH", f.read(4))
                    if ff != 0xFF or n < 2:
                        return None
                    data = f.read(n - 2)
                    if marker == 0xE1 and data[:6] == b"Exif\0\0":
                        t = data[6:]
                        e = "<" if t[:2] == b"II" else ">"
                        ifd = struct.unpack_from(e + "I", t, 4)[0]
                        for i in range(struct.unpack_from(e + "H", t, ifd)[0]):
                            tag, _, _, value = struct.unpack_from(e + "HHIH", t, ifd + 2 + 12 * i)
                            if tag == 0x112:
                                turned = value in (5, 6, 7, 8)   # phone photo stored sideways
                    elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                        h, w = struct.unpack(">HH", data[1:5])
                        if turned:
                            w, h = h, w
                        break
            else:
                return None
        return (w, h) if w and h else None
    except (OSError, struct.error):
        return None


def web_copy(path):
    """The .webp next to a .jpg or .png if there is one, else the path unchanged."""
    webp = os.path.splitext(path)[0] + ".webp"
    return webp if path.endswith((".jpg", ".png")) and os.path.exists(os.path.join(ROOT, webp)) else path


def figure(alt, src, cap, hero=False):
    alt_e = html.escape(alt)
    cap_html = f"<figcaption>{inline(cap)}</figcaption>" if cap else ""
    if src.endswith(".mp4") and os.path.exists(os.path.join(ROOT, src)):
        # poster = assets/photos/<same name>.jpg if it exists
        stem = os.path.splitext(os.path.basename(src))[0]
        poster = f"assets/photos/{stem}.jpg"
        p_attr = f' poster="{web_copy(poster)}"' if os.path.exists(os.path.join(ROOT, poster)) else ""
        mute = "" if has_audio(os.path.join(ROOT, src)) else " muted"   # clips with sound keep it
        video = (f'<video src="{html.escape(src)}"{p_attr} controls{mute} playsinline '
                 f'preload="none" aria-label="{alt_e}"></video>')
        if p_attr:
            # A script in template.html loads the poster when the clip gets near the screen.
            # Without JavaScript the <noscript> copy shows instead.
            video = video.replace(" poster=", " data-poster=") + f"<noscript>{video}</noscript>"
        return f'<figure class="clip">{video}{cap_html}</figure>'
    if src.startswith("http") or os.path.exists(os.path.join(ROOT, src)):
        if not src.startswith("http"):
            src = web_copy(src)
        # width/height reserve the space, so lazy images really wait until you scroll to them
        size = None if src.startswith("http") else image_size(os.path.join(ROOT, src))
        dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
        load = 'fetchpriority="high"' if hero else 'loading="lazy" decoding="async"'
        return f'<figure><img src="{html.escape(src)}" alt="{alt_e}"{dims} {load}>{cap_html}</figure>'
    missing.append(src)
    return (f'<figure class="todo-photo"><div class="ph"><span>Photo to add</span>'
            f'<code>{html.escape(src)}</code><span>{alt_e}</span></div>{cap_html}</figure>')


IMG = re.compile(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\s*$')


def convert(md):
    """Markdown-ish -> HTML. Each section is split into blocks at subheadings; in a block,
    text goes in the left column and photos/clips in the right (stacked on phones)."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    lines = md.split("\n")
    out, sections, para, lst = [], [], [], None
    counts = {}
    cur = None
    txt, med, head = [], [], None      # current block: text column, media column, its heading
    in_figs = False

    def words(t):
        if cur is not None:
            counts[cur] = counts.get(cur, 0) + len(re.findall(r"[A-Za-z0-9'’]+", t))

    def put(h, media=False, prose=False):
        if media or in_figs: med.append(h)
        else: txt.append(("P" if prose else "") + h)

    def boxed(items):
        """Runs of your own paragraphs/lists/quotes go in one orange-edged text box."""
        out_, run = [], []
        for it in items + [None]:
            if it is not None and it.startswith("P<"):
                run.append(it[1:]); continue
            if run: out_.append('<div class="note">' + "\n".join(run) + "</div>"); run = []
            if it is not None: out_.append(it)
        return out_

    def flush():
        nonlocal para, lst
        if para:
            t = " ".join(para); words(t)
            put(f"<p>{inline(t)}</p>", prose=True); para = []
        if lst:
            tag, items = lst
            for it in items: words(it)
            put(f"<{tag}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>", prose=True)
            lst = None

    def end_block():
        nonlocal txt, med, head
        flush()
        txt = boxed(txt)
        if txt and med:
            cls = "row stack" if any('figs plan' in m for m in med) else "row"
            out.append(f'<div class="{cls}"><div class="txt">' + (head or "") + "\n".join(txt) +
                       '</div><div class="media">' + "\n".join(med) + "</div></div>")
        elif txt:
            words = len(re.sub(r"<[^>]+>", " ", "\n".join(txt)).split())
            out.append(f'<div class="solo{" long" if words > 150 else ""}">' + (head or "") + "\n".join(txt) + "</div>")
        elif med:
            out.append((head or "") + '<div class="media-full">' + "\n".join(med) + "</div>")
        elif head:
            out.append(head)
        txt, med, head = [], [], None

    open_section = False
    in_cols = False
    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            flush(); continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m and not in_figs:
            end_block()
            lvl, title = len(m.group(1)), m.group(2).strip()
            kicker = ""
            if lvl == 1 and " | " in title:
                title, kicker = (x.strip() for x in title.split(" | ", 1))
            if lvl == 1:
                if open_section: out.append("</div></section>")
                cur = title
                counts.setdefault(cur, 0)
                sections.append((slug(title), title))
                kick = f'<p class="kicker">{html.escape(kicker)}</p>' if kicker else ""
                out.append(f'<section id="{slug(title)}"><div class="wrap">{kick}<h2>{inline(title)}</h2>')
                open_section = True
            else:
                head = f"<h{lvl+1}>{inline(title)}</h{lvl+1}>"
            continue
        if line.strip() == "::: cols" and not in_figs:
            end_block(); out.append('<div class="cols">'); in_cols = True; continue
        if line.strip() == ":::" and in_cols and not in_figs:
            end_block(); out.append("</div>"); in_cols = False; continue
        if line.startswith("::: "):
            flush(); kind = line[4:].strip()
            med.append(f'<div class="figs {html.escape(kind)}">'); in_figs = True; continue
        if line.strip() == ":::":
            flush(); med.append("</div>"); in_figs = False; continue
        m = IMG.match(line.strip())
        if m:
            flush(); put(figure(m.group(1), m.group(2), m.group(3) or ""), media=True); continue
        if line.startswith("> WRITE:"):
            flush()
            put(f'<aside class="write"><span>To write</span>{inline(line[8:].strip())}</aside>'); continue
        if line.startswith("> "):
            flush(); t = line[2:]; words(t)
            put(f"<blockquote>{inline(t)}</blockquote>", prose=True); continue
        if line.lstrip().startswith("<"):
            flush(); put(line); continue
        m = re.match(r"^\s*(-|\d+\.)\s+(.*)$", line)
        if m:
            if para: flush()
            tag = "ul" if m.group(1) == "-" else "ol"
            if lst and lst[0] != tag: flush()
            if not lst: lst = (tag, [])
            lst[1].append(m.group(2)); continue
        if lst and raw.startswith("  "):
            lst[1][-1] += " " + line.strip(); continue
        para.append(line.strip())
    end_block()
    if open_section: out.append("</div></section>")
    return "\n".join(out), sections, counts


def main():
    md = open(SRC, encoding="utf-8").read()
    # front matter: key: value lines between --- markers
    meta = {}
    fm = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    if fm:
        for l in fm.group(1).splitlines():
            if ":" in l:
                k, v = l.split(":", 1); meta[k.strip()] = v.strip()
        md = md[fm.end():]
    body, sections, counts = convert(md)
    nav = "".join(f'<a href="#{s}">{html.escape(t)}</a>' for s, t in sections)
    tagline = meta.get("tagline", "")
    tag_html = (f'<p class="lede">{inline(tagline)}</p>' if tagline and not tagline.startswith("WRITE")
                else f'<aside class="write"><span>To write</span>{inline(tagline[6:].strip() if tagline.startswith("WRITE") else "One sentence: what metadata+ is and who it is for.")}</aside>')
    hero_img = meta.get("hero", "")
    page = open(TPL, encoding="utf-8").read()
    page = (page.replace("{{TITLE}}", html.escape(meta.get("title", "metadata+")))
                .replace("{{DESCRIPTION}}", html.escape(meta.get("description", "")))
                .replace("{{AUTHOR}}", html.escape(meta.get("author", "")))
                .replace("{{CONTEXT}}", "<br>".join(inline(p.strip()) for p in meta.get("context", "").split(" | ")))
                .replace("{{TAGLINE}}", tag_html)
                .replace("{{HERO}}", figure(meta.get("hero_alt", ""), hero_img, "", hero=True) if hero_img else "")
                .replace("{{NAV}}", nav)
                .replace("{{BODY}}", body)
                .replace("{{YEAR}}", str(datetime.date.today().year))
                .replace("{{CSSV}}", hashlib.md5(open(os.path.join(ROOT, "style.css"), "rb").read()).hexdigest()[:8]))
    open(OUT, "w", encoding="utf-8").write(page)

    print("Built index.html\n\nWords per section (300+ needed for the graded ones):")
    for t, n in counts.items():
        print(f"  {n:5d}  {t}")
    slots = len(re.findall(r"^> WRITE:", md, re.M))
    print(f"\nWriting slots left: {slots}")
    if missing:
        print(f"Photos still to add ({len(set(missing))}):")
        for m in dict.fromkeys(missing): print("  ", m)


if __name__ == "__main__":
    main()
