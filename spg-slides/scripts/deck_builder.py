"""Build one of Simone's decks on the LBL-ATLAS templates with python-pptx.

Three templates share the same layouts and geometry and differ only in theme
colours, so everything below refers to theme colours and works on both:

    assets/template-pc.pptx        teal, Physics Coordination and reports
    assets/template-research.pptx    navy + amber, internal reports on other research
    assets/template-conference.pptx  ATLAS blue + orange, conferences and seminars

Typical use:

    from deck_builder import Deck
    d = Deck("research", footer="S. Pagan Griso", event="LBL-ATLAS Weekly Meeting",
             date="3 February 2027")
    d.title_slide("Soft Unclustered\\nEnergy Patterns", ["Simone PAGAN GRISO"])
    s = d.content("Signature in ATLAS", credit="A. Person")
    d.text(s, [(0, "Large number of prompt decays to **soft** muons"),
               (1, "trigger on p_{T} > 4 GeV"), (2, "see [paper](https://...)")],
           0.2, 0.85, 4.4, 3.5)
    d.picture(s, "fig.png", 4.8, 0.9, 5.0, 3.9)
    d.takeaway(s, "No significant excess, but lots of space left to explore!")
    d.backup()
    for w in d.lint(): print(w)
    d.save("deck.pptx")

Inline markup in every text argument:
    **bold**   *italic*   ==accent colour, bold==   __underline__
    _{sub}   ^{sup}   [link text](https://url)
A literal * or _ needs a backslash (\\*).

Units are inches on the 10 x 5.625 page. The usable area of a content slide
is x 0.2-9.8, y 0.85-5.25; the footer band starts at 5.38.
"""
import copy
import os
import re

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
TEMPLATES = {"pc": "template-pc.pptx", "research": "template-research.pptx",
             "conference": "template-conference.pptx"}
FONT = "Helvetica Neue"
LEFT, CENTER, RIGHT = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT

# Theme roles, identical in all templates. Use dk/lt names, not tx/bg: the
# templates' colour map swaps tx2 and bg2.
DARK = TC.DARK_2          # titles
MAIN = TC.LIGHT_2         # rules, footer band, links, emphasis
PALE = TC.ACCENT_1        # card fill, title-slide background
GREY = TC.ACCENT_2        # captions, credits
WHITE = TC.LIGHT_1
BLACK = TC.DARK_1
# Accents differ by template: pc = green/purple/burgundy,
# research = amber/sky/coral, conference = orange/light blue/red.
ACC1, ACC2, ACC3 = TC.ACCENT_4, TC.ACCENT_5, TC.ACCENT_6

# Layout order in the .pptx exports.
L_TITLE, L_ALT_TITLE, L_SECTION, L_CONTENT, L_BULLETS, L_BLANK = range(6)

# Helvetica advance widths (1/1000 em) for ASCII 32-126, used by lint().
_HELV = [
    278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333,
    278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278,
    584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278,
    500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944,
    667, 667, 611, 278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556,
    278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500,
    278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]
_HELV_BOLD = [
    278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333,
    278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 333, 333,
    584, 584, 584, 611, 975, 722, 722, 722, 722, 667, 611, 778, 722, 278,
    556, 722, 611, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944,
    667, 667, 611, 333, 278, 333, 584, 556, 333, 556, 611, 556, 611, 556,
    333, 611, 611, 278, 278, 556, 278, 889, 611, 611, 611, 611, 389, 556,
    333, 611, 556, 778, 556, 556, 500, 389, 280, 389, 584]

_TOK = re.compile(
    r"(?<!\\)(\*\*.+?\*\*|==.+?==|__.+?__|\*[^*\s][^*]*?(?<!\\)\*|_\{[^}]*\}|\^\{[^}]*\}"
    r"|\[[^\]]+\]\([^)\s]+\))")


def _color(font_or_fill, c):
    if isinstance(c, str):
        font_or_fill.rgb = RGBColor.from_string(c)
    else:
        font_or_fill.theme_color = c


def add_runs(par, text, size=None, color=None, bold=None, italic=None,
             underline=None, baseline=0, link=None):
    """Append marked-up text to a paragraph. Markers nest."""
    for part in _TOK.split(text):
        if not part:
            continue
        kw = dict(size=size, color=color, bold=bold, italic=italic,
                  underline=underline, baseline=baseline, link=link)
        if _TOK.fullmatch(part):
            if part.startswith("**"):
                add_runs(par, part[2:-2], **{**kw, "bold": True})
            elif part.startswith("=="):
                add_runs(par, part[2:-2], **{**kw, "bold": True, "color": MAIN})
            elif part.startswith("__"):
                add_runs(par, part[2:-2], **{**kw, "underline": True})
            elif part.startswith("_{"):
                add_runs(par, part[2:-1], **{**kw, "baseline": -25000})
            elif part.startswith("^{"):
                add_runs(par, part[2:-1], **{**kw, "baseline": 30000})
            elif part.startswith("["):
                label, url = part[1:-1].split("](", 1)
                add_runs(par, label, **{**kw, "link": url})
            else:
                add_runs(par, part[1:-1], **{**kw, "italic": True})
            continue
        r = par.add_run()
        r.text = part.replace("\\*", "*").replace("\\_", "_")
        f = r.font
        f.name = FONT
        if size:
            f.size = Pt(size)
        if bold is not None:
            f.bold = bold
        if italic is not None:
            f.italic = italic
        if underline:
            f.underline = True
        if color is not None and not link:
            _color(f.color, color)
        if baseline:
            r._r.get_or_add_rPr().set("baseline", str(baseline))
        if link:
            r.hyperlink.address = link


def _plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", text)
    text = re.sub(r"[_^]\{([^}]*)\}", r"\1", text)
    return re.sub(r"\*\*|==|__|(?<!\\)\*", "", text).replace("\\", "")


def _bullet(p, level, color):
    """level 0: plain lead line; 1: filled bullet; 2: open sub-bullet."""
    pPr = p._p.get_or_add_pPr()
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum", "a:buFont", "a:buClr"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    if level == 0:
        pPr.set("marL", "0")
        pPr.set("indent", "0")
        etree.SubElement(pPr, qn("a:buNone"))
        return
    left, hang = {1: (0.38, 0.26), 2: (0.72, 0.26)}[level]
    pPr.set("marL", str(int(left * 914400)))
    pPr.set("indent", str(-int(hang * 914400)))
    if color is not None:
        etree.SubElement(etree.SubElement(pPr, qn("a:buClr")), qn("a:schemeClr"),
                         val=TC.to_xml(color))
    etree.SubElement(pPr, qn("a:buFont"), typeface=FONT)
    etree.SubElement(pPr, qn("a:buChar"), char="●" if level == 1 else "○")


class Deck:
    def __init__(self, template="research", footer="Simone Pagan Griso",
                 event=None, date=None):
        """event and date are mandatory: they fill the footer of every slide
        and, by default, the title slide. Write date as "28 July 2026". If
        one is unknown pass "TODO event" / "TODO date", so that it shows."""
        if not event or not date:
            raise ValueError("event and date are needed for the footer")
        self.event, self.date = event, date
        path = template if os.path.exists(template) else os.path.join(ASSETS, TEMPLATES[template])
        self.prs = Presentation(path)
        self.warnings = []
        self._boxes = []      # (slide, x, y, w, h, height needed, label)
        ids = self.prs.slides._sldIdLst
        for sldId in list(ids):          # the template's sample slides
            self.prs.part.drop_rel(sldId.rId)
            ids.remove(sldId)
        self._set_footer((footer, event, date))
        for v in (event, date):
            if "TODO" in v:
                self.warnings.append(f"footer: {v!r} still to be filled in")

    # -- set-up ----------------------------------------------------------
    def _set_footer(self, new):
        """Footer text lives in boxes on the master AND on each content
        layout (the layout hides the master's), so replace it on all."""
        found = 0
        for part in [self.prs.slide_master, *self.prs.slide_layouts]:
            boxes = sorted((sh for sh in part.shapes
                            if sh.has_text_frame and not sh.is_placeholder
                            and sh.top > Inches(5.2) and sh.text_frame.text.strip()),
                           key=lambda sh: sh.left)
            if not boxes:
                continue               # title and section layouts: band only
            if len(boxes) != 3:
                raise ValueError(f"{part.name}: expected 3 footer boxes, found {len(boxes)}")
            found += 1
            for sh, text in zip(boxes, new):
                runs = sh.text_frame.paragraphs[0].runs
                runs[0].text = text
                for r in runs[1:]:
                    r.text = ""
        if found < 4:                  # master + three content layouts
            raise ValueError("footer boxes missing from the template")
        for text, room, what in zip(new, (2.6, 3.5, 2.8), ("footer name", "event", "date")):
            if text and self._width(text, 12) > room - 0.2:
                self.warnings.append(f"footer: {what} too long: {text!r}")

    def _new(self, layout):
        lay = self.prs.slide_layouts[layout]
        s = self.prs.slides.add_slide(lay)
        for sp in lay.placeholders:      # python-pptx does not inherit it
            if sp.placeholder_format.idx == 12:
                s.shapes._spTree.append(copy.deepcopy(sp._element))
        return s

    @staticmethod
    def _ph(slide, idx):
        return next((s for s in slide.placeholders
                     if s.placeholder_format.idx == idx), None)

    @staticmethod
    def _drop(shape):
        if shape is not None:
            shape._element.getparent().remove(shape._element)

    # -- text measuring --------------------------------------------------
    @staticmethod
    def _width(text, size, bold=False):
        table = _HELV_BOLD if bold else _HELV
        units = sum(table[ord(c) - 32] if 32 <= ord(c) < 127 else 600 for c in text)
        return units * size / 72000

    def _height(self, items, size, w, space):
        total = 0
        for level, text in items:
            sz = size - (1 if level == 2 else 0)
            room = w - 0.2 - {0: 0, 1: 0.38, 2: 0.72}[level]
            lines, cur = 1, ""
            for word in _plain(text).split(" "):
                trial = (cur + " " + word).strip()
                if cur and self._width(trial, sz, text.startswith(("**", "=="))) > room:
                    lines, cur = lines + 1, word
                else:
                    cur = trial
            total += lines * sz * 1.2 / 72 + space / 72
        return total + 0.1

    def _log(self, slide, x, y, w, h, need, label):
        self._boxes.append((slide, x, y, w, h, need, label))

    # -- structural slides ------------------------------------------------
    def _long_date(self):
        """"28 July 2026" -> "July 28th, 2026", as on his title slides."""
        m = re.fullmatch(r"(\d{1,2}) (\w+) (\d{4})", self.date)
        if not m:
            return self.date
        n = int(m[1])
        suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
        return f"{m[2]} {n}{suf}, {m[3]}"

    def title_slide(self, title, authors, details=None, alt=False, atlas_logo=True,
                    size=None):
        """authors/details: lists of lines; details defaults to the date and
        event given to Deck, so title and footer agree. alt=True leaves the right-hand
        panel (x 5.9-10, y 0-4.5) free for a picture. Set atlas_logo=False
        for work that is not ATLAS (e.g. muon collider)."""
        details = details or [self._long_date(), self.event]
        s = self._new(L_ALT_TITLE if alt else L_TITLE)
        if not atlas_logo:
            self._hide_atlas_logo(s.slide_layout)
        t = self._ph(s, 0)
        n = title.count("\n") + 1
        room = 5.3 if alt else 9.3
        size = size or 29
        while size > 20 and any(self._width(l, size, True) > room for l in title.split("\n")):
            size -= 1
        self._set(t.text_frame, title.split("\n"), size=size)
        # The title is bottom-anchored on the rule at y = 2.74.
        h = max(0.75, n * size * 1.25 / 72 + 0.1)
        t.left, t.width = Inches(0.14), Inches(5.6 if alt else 9.58)
        t.top, t.height = Inches(2.72 - h), Inches(h)
        t.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
        a, d = self._ph(s, 1), self._ph(s, 2)
        self._set(a.text_frame, authors)
        self._set(d.text_frame, details)
        extra = 0.28 * (len(authors) - 1)
        if extra:
            left, width, top = a.left, a.width, a.top
            a.left, a.width, a.top, a.height = left, width, top, Inches(0.49 + extra)
            left, width, top, hh = d.left, d.width, d.top, d.height
            d.left, d.width, d.top, d.height = left, width, top + Inches(extra), hh
        return s

    @staticmethod
    def _hide_atlas_logo(layout):
        pics = [sh for sh in layout.shapes if sh.shape_type == 13]
        for sh in pics:
            if sh.left > Inches(5):
                sh._element.getparent().remove(sh._element)

    def section(self, title, subtitle=None):
        s = self._new(L_SECTION)
        self._set(self._ph(s, 0).text_frame, [title])
        sub = self._ph(s, 1)
        if subtitle:
            self._set(sub.text_frame, [subtitle])
        else:
            self._drop(sub)
        return s

    def backup(self):
        return self.section("Backup")

    def outline(self, sections, current=None, title="Outline"):
        """Seminar outline. Repeat it before each part with current=index;
        the active part is highlighted and the others are greyed."""
        s = self.content(title)
        step = min(0.85, 3.8 / len(sections))
        y = 0.95 + (4.2 - step * len(sections)) / 2
        for i, name in enumerate(sections):
            on = current is None or i == current
            box = self._box(s, 0.6, y, 8.8, step * 0.72,
                            fill=PALE if i == current else None)
            self._set(box.text_frame, [name], size=20,
                      color=DARK if on else GREY, bold=(i == current), align=LEFT)
            box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            y += step
        return s

    def parts(self, sections, current=None, icons=None, title=None):
        """Seminar navigation as a row of icons ("Why", "How", "When, Where").
        Show it once with current=None, then again before each part with
        current=index, which frames that part. icons: image paths; numbers
        are drawn if omitted. Best with 3-4 very short names."""
        s = self.content(title) if title else self._new(L_BLANK)
        if not title:
            self._drop(self._ph(s, 1))
        n, gap = len(sections), 0.35
        w = (9.0 - gap * (n - 1)) / n
        for i, name in enumerate(sections):
            x, on = 0.5 + i * (w + gap), current is None or i == current
            if i == current:
                self._box(s, x, 1.15, w, 3.5, fill=PALE, line=MAIN, rounded=True, weight=2)
            if icons:
                self.picture(s, icons[i], x + w / 2 - 0.75, 1.4, 1.5, 1.6)
            else:
                c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + w / 2 - 0.6), Inches(1.6),
                                       Inches(1.2), Inches(1.2))
                c._element.remove(c._element.find(qn("p:style")))
                c.fill.solid()
                _color(c.fill.fore_color, MAIN if on else TC.ACCENT_3)
                c.line.fill.background()
                self._set(c.text_frame, [str(i + 1)], size=32, color=WHITE, bold=True, align=CENTER)
                c.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            box = self._box(s, x, 3.2, w, 1.2)
            self._set(box.text_frame, name.split("\n"), size=24, bold=True, align=CENTER,
                      color=DARK if on else GREY)
        return s

    def conclusions(self, points, closing=None, icons=None, title="Conclusions"):
        """3-5 full statements; icons (one per point) echo those of parts().
        closing: the boxed, upbeat last line."""
        s = self.content(title)
        room = 3.55 if closing else 4.3
        step = room / len(points)
        for i, pt in enumerate(points):
            y, x = 0.9 + i * step, 0.3
            if icons:
                self.picture(s, icons[i], 0.4, y, 0.8, step - 0.15)
                x = 1.4
            box = self.text(s, [(0, pt)] if isinstance(pt, str) else pt,
                            x, y, 9.7 - x, step - 0.05, size=18)
            box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        if closing:
            self.takeaway(s, closing, y=4.6, h=0.6, size=17, boxed=True)
        return s

    def content(self, title, credit=None, ref=None, size=None):
        """A title-only slide; add text(), picture(), card()... to it.

        credit: name(s) shown top right ("A. Tarabini", "Carl, Tao, ...").
        ref: small linked reference next to it, markup allowed.
        """
        s = self._new(L_CONTENT)
        self._drop(self._ph(s, 1))
        room = 9.6 - (2.6 if credit or ref else 0)
        size = size or 26
        while size > 20 and self._width(_plain(title), size, True) > room:
            size -= 1
        if self._width(_plain(title), size, True) > room:
            self.warnings.append(f"title too long: {title!r}")
        tf = self._ph(s, 0).text_frame
        self._set(tf, [title], size=size)
        if credit or ref:
            lines = [x for x in (credit, ref) if x]
            tb = self._box(s, 7.2, 0.12, 2.65, 0.52)
            self._set(tb.text_frame, lines, size=11, color=GREY, align=RIGHT)
            tb.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        return s

    # -- content ----------------------------------------------------------
    def _set(self, tf, lines, align=None, **kw):
        tf.clear()
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            if align is not None:
                p.alignment = align
            add_runs(p, line, **kw)

    def _box(self, slide, x, y, w, h, fill=None, line=None, rounded=False,
             weight=1.5, margin=0.1):
        kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
        sh = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        if rounded:
            sh.adjustments[0] = min(0.5, 0.12 / min(w, h))
        style = sh._element.find(qn("p:style"))    # drops theme shadow/outline
        if style is not None:
            sh._element.remove(style)
        if fill is None:
            sh.fill.background()
        else:
            sh.fill.solid()
            _color(sh.fill.fore_color, fill)
        if line is None:
            sh.line.fill.background()
        else:
            _color(sh.line.color, line)
            sh.line.width = Pt(weight)
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.TOP
        tf.margin_left = tf.margin_right = Inches(margin)
        tf.margin_top = tf.margin_bottom = Inches(0.05)
        return sh

    def _fill(self, tf, items, size, space, color=None, align=None):
        tf.clear()
        for i, (level, text) in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align if align is not None else LEFT
            p.space_after = Pt(space)
            _bullet(p, level, color)
            add_runs(p, text, size=size - (1 if level == 2 else 0), color=color)

    def text(self, slide, items, x, y, w, h, size=16, space=4):
        """Main text. items: (level, text); 0 = un-bulleted lead line,
        1 = bullet, 2 = sub-bullet. An empty (0, "") adds a blank line."""
        box = self._box(slide, x, y, w, h)
        self._fill(box.text_frame, items, size, space, color=BLACK)
        self._log(slide, x, y, w, h, self._height(items, size, w, space), "text")
        return box

    def card(self, slide, x, y, w, h, title=None, items=(), size=13,
             style="pale", align=None, accent=None):
        """Rounded card. style: "pale" (tinted), "solid" (main colour, white
        text), "outline" (white with a coloured border; accent sets it)."""
        fill, line, tcol, bcol = {
            "pale": (PALE, None, DARK, BLACK),
            "solid": (MAIN, None, WHITE, WHITE),
            "outline": (WHITE, accent or MAIN, accent or MAIN, BLACK)}[style]
        box = self._box(slide, x, y, w, h, fill=fill, line=line, rounded=True, margin=0.12)
        rows = ([(0, f"**{title}**")] if title else []) + list(items)
        self._fill(box.text_frame, rows, size, 3, color=bcol, align=align)
        if title:
            for r in box.text_frame.paragraphs[0].runs:
                r.font.size = Pt(size + 1)
                _color(r.font.color, tcol)
        self._log(slide, x, y, w, h, self._height(rows, size, w, 3), f"card {title or ''}")
        return box

    def cards(self, slide, specs, y, h, x=0.3, w=9.4, gap=0.2, **kw):
        """A row of equal cards. specs: [(title, items), ...] or
        [(title, items, {"style": "solid"}), ...]. Returns the shapes."""
        each = (w - gap * (len(specs) - 1)) / len(specs)
        out = []
        for i, sp in enumerate(specs):
            opts = {**kw, **(sp[2] if len(sp) > 2 else {})}
            out.append(self.card(slide, x + i * (each + gap), y, each, h, sp[0], sp[1], **opts))
        return out

    def picture(self, slide, path, x, y, w, h, credit=None, frame=False):
        """Fit an image in a box, centred, aspect preserved. Returns
        (x, y, w, h) actually used."""
        W, H = Image.open(path).size
        room = h - (0.24 if credit else 0)
        k = min(w / W, room / H)
        pw, ph = W * k, H * k
        px, py = x + (w - pw) / 2, y + (room - ph) / 2
        pic = slide.shapes.add_picture(path, Inches(px), Inches(py), Inches(pw), Inches(ph))
        if frame:
            _color(pic.line.color, MAIN)
            pic.line.width = Pt(1)
        if W / pw < 110:
            self.warnings.append(f"{os.path.basename(path)}: only {W / pw:.0f} px/in on the slide")
        if credit:
            tb = self._box(slide, x, y + room, w, 0.24, margin=0.02)
            self._set(tb.text_frame, [credit], size=10, color=GREY, align=CENTER)
            tb.text_frame.margin_top = tb.text_frame.margin_bottom = 0
        self._log(slide, px, py, pw, ph, ph, "picture")
        return px, py, pw, ph

    def missing_figure(self, slide, what, x, y, w, h):
        """Visible placeholder for a plot Simone still has to supply."""
        box = self._box(slide, x, y, w, h, line=ACC3, weight=1.5)
        box.line.dash_style = 4
        self._set(box.text_frame, [f"**TODO figure:** {what}"], size=13, color=ACC3, align=CENTER)
        box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        self._log(slide, x, y, w, h, 0.3, "todo figure")
        return box

    def label(self, slide, text, x, y, w=None, style="outline", size=12):
        """Small tag on or next to a figure ("NEW", "Last two bins")."""
        w = w or self._width(_plain(text), size, True) + 0.3
        fill, line, col = {"outline": (WHITE, MAIN, MAIN), "solid": (MAIN, None, WHITE),
                           "accent": (ACC1, None, BLACK)}[style]
        box = self._box(slide, x, y, w, 0.3, fill=fill, line=line, weight=1, rounded=True, margin=0.05)
        self._set(box.text_frame, [text], size=size, color=col, bold=True, align=CENTER)
        box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        return box

    def highlight(self, slide, x, y, w, h, color=ACC3):
        """Empty box drawn over a figure or table to point at something."""
        return self._box(slide, x, y, w, h, line=color, weight=2.25)

    def takeaway(self, slide, text, y=4.72, h=0.55, size=15, boxed=False):
        """One centred closing line in the main colour. boxed=True frames it
        (used for the very last message of a talk)."""
        box = self._box(slide, 0.5, y, 9.0, h, line=MAIN if boxed else None, rounded=boxed)
        self._set(box.text_frame, [text], size=size, color=MAIN, bold=True, align=CENTER)
        box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        self._log(slide, 0.5, y, 9.0, h, self._height([(0, "**" + text)], size, 9.0, 0), "takeaway")
        return box

    def arrow(self, slide, x1, y1, x2, y2, color=MAIN, weight=2, both=False):
        c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                       Inches(x2), Inches(y2))
        style = c._element.find(qn("p:style"))
        if style is not None:
            c._element.remove(style)
        _color(c.line.color, color)
        c.line.width = Pt(weight)
        ln = c.line._get_or_add_ln()
        if both:
            etree.SubElement(ln, qn("a:headEnd"), type="triangle")
        etree.SubElement(ln, qn("a:tailEnd"), type="triangle")
        return c

    def flow(self, slide, steps, y, h, x=0.3, w=9.4, gap=0.35, active=(), size=12):
        """Boxes joined by arrows. steps: [(title, items), ...]; indices in
        active are drawn solid."""
        each = (w - gap * (len(steps) - 1)) / len(steps)
        for i, (title, items) in enumerate(steps):
            bx = x + i * (each + gap)
            self.card(slide, bx, y, each, h, title, items, size=size, align=CENTER,
                      style="solid" if i in active else "pale")
            if i:
                self.arrow(slide, bx - gap + 0.03, y + h / 2, bx - 0.03, y + h / 2)

    def table(self, slide, rows, x, y, widths, size=12, row_h=0.32,
              align=None, highlight=None):
        """rows[0] is the header. highlight: index of the row that matters.
        align: per-column list, e.g. [LEFT, RIGHT, RIGHT]."""
        nr, nc = len(rows), len(rows[0])
        gs = slide.shapes.add_table(nr, nc, Inches(x), Inches(y),
                                    Inches(sum(widths)), Inches(row_h * nr))
        tbl = gs.table
        pr = tbl._tbl.tblPr
        for a in ("firstRow", "bandRow"):
            pr.set(a, "0")
        sid = pr.find(qn("a:tableStyleId"))
        if sid is not None:
            sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"   # no style, no grid
        for j, wd in enumerate(widths):
            tbl.columns[j].width = Inches(wd)
        need = 0
        for i, row in enumerate(rows):
            tbl.rows[i].height = Inches(row_h)
            need += max(row_h, max(self._height([(0, str(v))], size, widths[j] + 0.04, 0)
                                   for j, v in enumerate(row)))
            for j, val in enumerate(row):
                c = tbl.cell(i, j)
                c.margin_left = c.margin_right = Inches(0.08)
                c.margin_top = c.margin_bottom = Inches(0.03)
                c.vertical_anchor = MSO_ANCHOR.MIDDLE
                c.fill.solid()
                _color(c.fill.fore_color,
                       MAIN if i == 0 else PALE if (i == highlight or (highlight is None and i % 2 == 0)) else WHITE)
                tcPr = c._tc.get_or_add_tcPr()
                fill_el = tcPr[0]
                for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                    ln = etree.Element(qn(tag), w="9525")
                    if tag == "a:lnB":
                        etree.SubElement(etree.SubElement(ln, qn("a:solidFill")),
                                         qn("a:schemeClr"), val="accent3")
                    else:
                        etree.SubElement(ln, qn("a:noFill"))
                    fill_el.addprevious(ln)
                self._set(c.text_frame, [str(val)], size=size,
                          color=WHITE if i == 0 else BLACK,
                          bold=True if i == 0 or j == 0 or i == highlight else None,
                          align=align[j] if align else LEFT)
        self._log(slide, x, y, sum(widths), row_h * nr, need, "table")
        return gs

    def notes(self, slide, text):
        slide.notes_slide.notes_text_frame.text = text

    # -- checks -----------------------------------------------------------
    def lint(self):
        """Problems worth fixing before looking at the render. An estimate:
        it does not replace the visual check."""
        out = list(self.warnings)
        num = {id(s._element): i for i, s in enumerate(self.prs.slides, 1)}
        by = {}
        for slide, x, y, w, h, need, label in self._boxes:
            n = num[id(slide._element)]
            by.setdefault(n, []).append((x, y, w, need if label == "text" else max(h, need) if label == "table" else h, label))
            if need > h + 0.05 and label != "table":
                out.append(f"slide {n}: {label.strip()} needs {need:.2f} in, box is {h:.2f} in")
            bottom = y + max(h if label != "text" else 0, need)
            if bottom > 5.36:
                out.append(f"slide {n}: {label.strip()} reaches y={bottom:.2f}, into the footer")
            if x < 0 or x + w > 10.01:
                out.append(f"slide {n}: {label.strip()} runs off the side")
        for n, boxes in by.items():
            for i, a in enumerate(boxes):
                for b in boxes[i + 1:]:
                    ox = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
                    oy = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
                    if ox > 0.1 and oy > 0.1:
                        out.append(f"slide {n}: {a[4].strip()} overlaps {b[4].strip()}")
        for i, s in enumerate(self.prs.slides, 1):
            words = sum(len(sh.text_frame.text.split()) for sh in s.shapes if sh.has_text_frame)
            if words > 130:
                out.append(f"slide {i}: {words} words; split it or move detail to backup")
        return out

    def save(self, path):
        self.prs.save(path)
        return path
