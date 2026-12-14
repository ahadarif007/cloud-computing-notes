"""Minimal diagram-design (blueprint skin) SVG builder for the study notes."""
from __future__ import annotations
import html, math, pathlib

C = dict(
    paper="#f5f5f5", paper2="#ececec", ink="#2d3142", muted="#4f5d75", soft="#5a6580",
    rule="rgba(45,49,66,0.12)", rules="#bfc0c0", accent="#bf4520",
    tint="rgba(191,69,32,0.08)", white="#ffffff",
    warn="#4f5d75", warn_tint="rgba(45,49,66,0.04)",
)
SANS = "'Geist', system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"

KIND = {  # fill, stroke, dash, tag colour
    "focal":    (C["tint"], C["accent"], None, C["accent"]),
    "backend":  (C["white"], C["ink"], None, C["ink"]),
    "store":    ("rgba(45,49,66,0.05)", C["muted"], None, C["muted"]),
    "external": ("rgba(45,49,66,0.03)", "rgba(45,49,66,0.30)", None, C["soft"]),
    "input":    ("rgba(79,93,117,0.10)", C["soft"], None, C["soft"]),
    "optional": ("rgba(45,49,66,0.02)", "rgba(45,49,66,0.20)", "4,3", C["soft"]),
    "security": ("rgba(191,69,32,0.05)", "rgba(191,69,32,0.50)", "4,4", C["accent"]),
    "warn":     (C["warn_tint"], C["warn"], "5,3", C["warn"]),
    "plain":    (C["paper"], C["rules"], None, C["soft"]),
}
ARROW = {"muted": (C["muted"], "arrow", 1.2), "accent": (C["accent"], "arrow-accent", 1.6),
         "soft": (C["soft"], "arrow", 1.0)}

FONT_LINK = ("https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600"
             "&family=Geist+Mono:wght@400;500;600&family=Noto+Serif:ital@0;1&family=Noto+Sans+KR:wght@400;500;600"
             "&family=Noto+Serif+KR:wght@400&family=Noto+Sans+TC:wght@400;500;600&family=Noto+Serif+TC:wght@400&display=swap")

e = lambda s: html.escape(str(s), quote=True)


def mono_w(text, size=8, track=0.06):
    return len(text) * size * (0.62 + track)


def sans_w(text, size=12):
    return len(text) * size * 0.60


class Node:
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    @property
    def cx(self): return self.x + self.w / 2

    @property
    def cy(self): return self.y + self.h / 2

    @property
    def r(self): return self.x + self.w

    @property
    def b(self): return self.y + self.h

    def top(self, k=1, n=1): return (self.x + self.w * k / (n + 1), self.y)
    def bottom(self, k=1, n=1): return (self.x + self.w * k / (n + 1), self.b)
    def left(self, k=1, n=1): return (self.x, self.y + self.h * k / (n + 1))
    def right(self, k=1, n=1): return (self.r, self.y + self.h * k / (n + 1))


class D:
    def __init__(self, slug, title, desc, w=960, h=600, eyebrow="Diagram", dots=True):
        self.slug, self.title, self.desc, self.w, self.h = slug, title, desc, w, h
        self.eyebrow, self.dots = eyebrow, dots
        self.zones, self.arrows, self.labels, self.nodes, self.over = [], [], [], [], []

    # ---------- text ----------
    def text(self, x, y, s, size=10, color=None, anchor="start", weight=400, family=SANS,
             italic=False, track=None, layer="over", opacity=None):
        color = color or C["muted"]
        attrs = f'x="{x:g}" y="{y:g}" fill="{color}" font-size="{size}" font-family="{e(family)}"'
        if weight != 400: attrs += f' font-weight="{weight}"'
        if anchor != "start": attrs += f' text-anchor="{anchor}"'
        if italic: attrs += ' font-style="italic"'
        if track: attrs += f' letter-spacing="{track}em"'
        if opacity is not None: attrs += f' opacity="{opacity}"'
        getattr(self, layer).append(f"<text {attrs}>{e(s)}</text>")

    def eyebrow_txt(self, x, y, s, color=None, anchor="start", layer="over", size=8):
        self.text(x, y, s.upper(), size=size, color=color or C["soft"], anchor=anchor, weight=500,
                  family=MONO, track=0.16, layer=layer)

    # ---------- zones ----------
    def zone(self, x, y, w, h, label=None, kind="plain", label_color=None, dashed=False, fill=None):
        fill = fill or ("rgba(45,49,66,0.025)" if kind == "plain" else KIND[kind][0])
        stroke = "rgba(45,49,66,0.16)" if kind == "plain" else KIND[kind][1]
        dash = ' stroke-dasharray="5,4"' if dashed or KIND[kind][2] else ""
        self.zones.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" '
                          f'stroke="{stroke}" stroke-width="0.9"{dash}/>')
        if label:
            lw = mono_w(label, 8, 0.16) + 12
            self.zones.append(f'<rect x="{x + 12}" y="{y - 6}" width="{lw:.0f}" height="12" rx="2" fill="{C["paper"]}"/>')
            self.text(x + 18, y + 3, label.upper(), size=8, color=label_color or C["soft"], weight=500,
                      family=MONO, track=0.16, layer="zones")

    # ---------- nodes ----------
    def node(self, x, y, w, h, name=None, sub=None, tag=None, kind="backend", lines=None,
             align="center", name_size=13, sub_size=10, line_size=10.5, num=None, line_color=None):
        fill, stroke, dash, tagc = KIND[kind]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{C["paper"]}"/>',
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"{d}/>']
        top = y
        if tag:
            tw = max(28, mono_w(tag, 7, 0.08) + 10)
            out.append(f'<rect x="{x + 8}" y="{y + 7}" width="{tw:.0f}" height="12" rx="2" fill="none" '
                       f'stroke="{tagc}" stroke-opacity="0.45" stroke-width="0.8"/>')
            out.append(f'<text x="{x + 8 + tw / 2:.1f}" y="{y + 16}" fill="{tagc}" font-size="7" font-family="{e(MONO)}" '
                       f'text-anchor="middle" letter-spacing="0.08em">{e(tag)}</text>')
            top = y + 18
        if num is not None:
            out.append(f'<text x="{x + w - 8}" y="{y + 18}" fill="{tagc}" fill-opacity="0.55" font-size="10" '
                       f'font-weight="600" font-family="{e(MONO)}" text-anchor="end">{e(num)}</text>')
        items = []
        if name: items.append((name, name_size, 600, SANS, C["ink"]))
        if sub: items.append((sub, sub_size, 400, MONO, C["muted"]))
        for ln in (lines or []):
            items.append((ln, line_size, 400, SANS, line_color or C["muted"]))
        gaps = [s * 1.45 for _, s, *_ in items]
        block = sum(gaps) - (gaps[-1] - items[-1][1] * 0.75) if items else 0
        avail_top, avail_h = top, (y + h) - top
        cur = avail_top + (avail_h - block) / 2 + (items[0][1] * 0.75 if items else 0)
        for i, (t, s, wt, fam, col) in enumerate(items):
            if align == "center":
                tx, anc = x + w / 2, ' text-anchor="middle"'
            else:
                tx, anc = x + 14, ""
            wa = f' font-weight="{wt}"' if wt != 400 else ""
            out.append(f'<text x="{tx:g}" y="{cur:.1f}" fill="{col}" font-size="{s}"{wa} font-family="{e(fam)}"{anc}>{e(t)}</text>')
            cur += gaps[i]
        self.nodes.append("\n".join(out))
        return Node(x, y, w, h)

    def raw(self, s, layer="nodes"):
        getattr(self, layer).append(s)

    # ---------- arrows ----------
    def arrow(self, pts, kind="muted", dashed=False, head=True, r=8, both=False):
        col, mk, sw = ARROW[kind]
        d = _round_path(pts, r)
        dash = ' stroke-dasharray="5,4"' if dashed else ""
        me = f' marker-end="url(#{mk})"' if head else ""
        ms = f' marker-start="url(#{mk}-start)"' if both else ""
        self.arrows.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{dash}{me}{ms}/>')

    def label(self, cx, cy, s, color=None):
        w = mono_w(s, 8, 0.06) + 10
        w = math.ceil(w / 2) * 2
        self.labels.append(f'<rect x="{cx - w / 2:.1f}" y="{cy - 6:.1f}" width="{w}" height="12" rx="2" fill="{C["paper"]}"/>')
        self.labels.append(f'<text x="{cx:g}" y="{cy + 3:.1f}" fill="{color or C["soft"]}" font-size="8" '
                           f'font-family="{e(MONO)}" text-anchor="middle" letter-spacing="0.06em">{e(s)}</text>')

    def label_h(self, x1, x2, y, s, color=None, below=False):
        """Label centred above (or below) a horizontal segment, 8px gap."""
        self.label((x1 + x2) / 2, y + 14 if below else y - 14, s, color)

    def label_v(self, x, y1, y2, s, color=None, side="right"):
        w = math.ceil((mono_w(s, 8, 0.06) + 10) / 2) * 2
        cx = x + 8 + w / 2 if side == "right" else x - 8 - w / 2
        self.label(cx, (y1 + y2) / 2, s, color)

    # ---------- legend ----------
    def legend(self, items, y=None, x=40):
        y = y if y is not None else self.h - 44
        self.over.append(f'<line x1="40" y1="{y}" x2="{self.w - 40}" y2="{y}" stroke="{C["rule"]}" stroke-width="0.8"/>')
        self.text(40, y + 18, "LEGEND", size=8, color=C["soft"], family=MONO, track=0.18, weight=500)
        cx = x + 64
        for it in items:
            kind, lab = it[0], it[1]
            if kind in KIND:
                fill, stroke, dash, _ = KIND[kind]
                d = f' stroke-dasharray="{dash}"' if dash else ""
                self.over.append(f'<rect x="{cx}" y="{y + 9}" width="14" height="10" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1"{d}/>')
                self.text(cx + 20, y + 17.5, lab, size=9, color=C["muted"])
                cx += 20 + sans_w(lab, 9) + 24
            else:
                dashed = kind.endswith("-dashed")
                k = kind.replace("-dashed", "")
                col, mk, sw = ARROW[k]
                dd = ' stroke-dasharray="5,4"' if dashed else ""
                self.over.append(f'<line x1="{cx}" y1="{y + 14}" x2="{cx + 26}" y2="{y + 14}" stroke="{col}" stroke-width="{sw}"{dd} marker-end="url(#{mk})"/>')
                self.text(cx + 34, y + 17.5, lab, size=9, color=C["muted"])
                cx += 34 + sans_w(lab, 9) + 24

    # ---------- output ----------
    def svg(self):
        s = self.slug
        defs = [
            f'<marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{C["muted"]}"/></marker>',
            f'<marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{C["accent"]}"/></marker>',
            f'<marker id="arrow-start" markerWidth="8" markerHeight="6" refX="1" refY="3" orient="auto"><polygon points="8 0, 0 3, 8 6" fill="{C["muted"]}"/></marker>',
            f'<marker id="arrow-accent-start" markerWidth="8" markerHeight="6" refX="1" refY="3" orient="auto"><polygon points="8 0, 0 3, 8 6" fill="{C["accent"]}"/></marker>',
            '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.9" fill="rgba(45,49,66,0.10)"/></pattern>',
        ]
        body = [f'<rect width="100%" height="100%" fill="{C["paper"]}"/>']
        if self.dots:
            body.append('<rect width="100%" height="100%" fill="url(#dots)" opacity="0.5"/>')
        body += self.zones + self.arrows + self.labels + self.nodes + self.over
        return (f'<svg viewBox="0 0 {self.w} {self.h}" xmlns="http://www.w3.org/2000/svg" role="img" '
                f'aria-labelledby="{s}-title {s}-desc">\n<title id="{s}-title">{e(self.title)}</title>\n'
                f'<desc id="{s}-desc">{e(self.desc)}</desc>\n<defs>\n' + "\n".join(defs) + "\n</defs>\n"
                + "\n".join(body) + "\n</svg>")

    def html(self):
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(self.title)}</title>
  <link href="{e(FONT_LINK)}" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Geist', system-ui, sans-serif; background: {C['paper']}; color: {C['ink']};
           min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 3rem 2rem; }}
    .frame {{ max-width: 1240px; width: 100%; }}
    .diagram-container {{ width: 100%; overflow-x: auto; }}
    .eyebrow {{ font-family: 'Geist Mono', monospace; font-size: 0.66rem; font-weight: 500; letter-spacing: 0.18em;
               text-transform: uppercase; color: {C['muted']}; margin-bottom: 0.5rem; }}
    h1 {{ font-family: 'Geist', system-ui, sans-serif; font-size: 1.75rem; font-weight: 400; letter-spacing: -0.02em;
         line-height: 1.15; color: {C['ink']}; margin-bottom: 1.5rem; }}
    svg {{ width: 100%; min-width: {self.w}px; display: block; }}
    @media print {{ .diagram-container {{ overflow-x: visible; }} svg {{ min-width: 0; }} }}
  </style>
</head>
<body>
  <div class="frame">
    <p class="eyebrow">{e(self.eyebrow)} · Cloud Native Computing</p>
    <h1>{e(self.title)}</h1>
    <div class="diagram-container">
{self.svg()}
    </div>
  </div>
</body>
</html>
"""

    def save(self, outdir):
        p = pathlib.Path(outdir) / f"{self.slug}.html"
        p.write_text(self.html())
        return p


def _round_path(pts, r=8):
    q = []
    for pt in pts:
        if q and abs(pt[0] - q[-1][0]) < 1e-6 and abs(pt[1] - q[-1][1]) < 1e-6:
            continue
        if len(q) >= 2:
            (ax, ay), (bx, by) = q[-2], q[-1]
            if (abs(ax - bx) < 1e-6 and abs(bx - pt[0]) < 1e-6) or (abs(ay - by) < 1e-6 and abs(by - pt[1]) < 1e-6):
                q[-1] = pt
                continue
        q.append(pt)
    pts = q
    if len(pts) == 2:
        (x1, y1), (x2, y2) = pts
        return f"M {x1:g},{y1:g} L {x2:g},{y2:g}"
    d = [f"M {pts[0][0]:g},{pts[0][1]:g}"]
    for i in range(1, len(pts) - 1):
        (px, py), (cx, cy), (nx, ny) = pts[i - 1], pts[i], pts[i + 1]
        l1 = math.hypot(cx - px, cy - py)
        l2 = math.hypot(nx - cx, ny - cy)
        rr = min(r, l1 / 2, l2 / 2)
        ax = cx - (cx - px) / l1 * rr
        ay = cy - (cy - py) / l1 * rr
        bx = cx + (nx - cx) / l2 * rr
        by = cy + (ny - cy) / l2 * rr
        d.append(f"L {ax:g},{ay:g} Q {cx:g},{cy:g} {bx:g},{by:g}")
    d.append(f"L {pts[-1][0]:g},{pts[-1][1]:g}")
    return " ".join(d)
