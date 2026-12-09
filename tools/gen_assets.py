"""GitHub profile assets, v2.

Rules this follows, learned from v1:
- Content is visible at t=0. Animation is decoration only, CSS-driven, and stops
  under prefers-reduced-motion.
- Nothing relies on being shrunk: wide pieces ship a narrow (phone) variant, and
  repeated pieces (buttons, project cards) have a fixed pixel width so GitHub
  wraps them instead of scaling them down.
- One visual language: the portfolio's rust palette and Instrument Serif headings.

Usage: python gen_v2.py <portfolio-dir> <out-assets-dir>
"""
import base64
import io
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image

PORTFOLIO = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

BG = "#0B0A09"
SURFACE = "#131210"
ELEVATED = "#1A1816"
LINE = "#2A2623"
LINE_STRONG = "#3A3430"
FG = "#EDE9E3"
MUTED = "#A39D95"
SUBTLE = "#7A746C"
ACCENT = "#B4532A"
SOFT = "#D98A66"
WARN = "#E2B48E"

SANS = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Mono', Consolas, 'Liberation Mono', monospace"
SERIF = "IS, Georgia, 'Times New Roman', serif"


def b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


SERIF_REGULAR = (
    "@font-face{font-family:IS;font-style:normal;src:url(data:font/woff2;base64,"
    + b64(PORTFOLIO / "app/fonts/InstrumentSerif-Regular.woff2")
    + ") format('woff2')}"
)
SERIF_ITALIC = (
    "@font-face{font-family:IS;font-style:italic;src:url(data:font/woff2;base64,"
    + b64(PORTFOLIO / "app/fonts/InstrumentSerif-Italic.woff2")
    + ") format('woff2')}"
)

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg(w, h, body, label, style="", serif=False):
    # Embed only the faces the file uses: each one is ~28 KB.
    faces = ""
    if serif:
        faces += SERIF_REGULAR
        if 'font-style="italic"' in body:
            faces += SERIF_ITALIC
    css = faces + style + REDUCED
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(label)}"><style>{css}</style>{body}</svg>\n'
    )


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print(f"{name:28s} {len(content.encode()) / 1024:6.1f} KB")


def t(x, y, s, size, fill=FG, family=SANS, weight=400, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'
    )


def frame(w, h, r=20, glow=(0.85, 0.0)):
    gx, gy = glow
    return (
        f'<defs><clipPath id="clip"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>'
        f'<radialGradient id="glow" cx="{gx}" cy="{gy}" r="0.9"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0.28"/>'
        f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>'
        f'<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#fff" fill-opacity="0.05"/></pattern></defs>'
        f'<g clip-path="url(#clip)"><rect width="{w}" height="{h}" fill="{BG}"/>'
        f'<rect width="{w}" height="{h}" fill="url(#dots)"/>'
        f'<rect class="glow" width="{w}" height="{h}" fill="url(#glow)"/></g>'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r - 0.5}" fill="none" stroke="{LINE}"/>'
    )


GLOW_CSS = ".glow{animation:breathe 7s ease-in-out infinite}@keyframes breathe{50%{opacity:.6}}"
PULSE_CSS = ".pulse{animation:pulse 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}@keyframes pulse{0%{opacity:.9;transform:scale(1)}100%{opacity:0;transform:scale(3.2)}}"

# ------------------------------------------------------------------ hero

def lanes(x, y, w, h, prefix):
    """Three lanes merging into one: the SyncLane idea, as decoration."""
    cy = y + h / 2
    ex = x + w - 34
    paths = [
        f"M{x} {y + 8} C{x + w * 0.45} {y + 8} {x + w * 0.5} {cy} {ex} {cy}",
        f"M{x} {cy} L{ex} {cy}",
        f"M{x} {y + h - 8} C{x + w * 0.45} {y + h - 8} {x + w * 0.5} {cy} {ex} {cy}",
    ]
    out = []
    for i, p in enumerate(paths):
        out.append(f'<path d="{p}" fill="none" stroke="{LINE_STRONG}" stroke-width="1.5"/>')
    out.append(f'<path d="M{ex} {cy} L{x + w} {cy}" stroke="{ACCENT}" stroke-width="2"/>')
    css = []
    for i, p in enumerate(paths):
        for k in range(2):
            cls = f"{prefix}p{i}{k}"
            delay = -(i * 1.3 + k * 2.1)
            css.append(
                f".{cls}{{offset-path:path('{p}');animation:{prefix}run 4.2s cubic-bezier(.5,0,.5,1) {delay:.1f}s infinite}}"
            )
            out.append(f'<circle class="{cls}" r="3.5" fill="{SOFT if i == 1 else ACCENT}"/>')
    css.append(f"@keyframes {prefix}run{{0%{{offset-distance:0%;opacity:0}}12%{{opacity:1}}88%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}")
    out.append(f'<circle cx="{x + w}" cy="{cy}" r="14" fill="{ACCENT}" fill-opacity="0.15" class="pulse"/>')
    out.append(f'<circle cx="{x + w}" cy="{cy}" r="7" fill="{ACCENT}"/>')
    out.append(f'<circle cx="{x + w}" cy="{cy}" r="2.5" fill="{BG}"/>')
    return "".join(out), "".join(css)


def pill(x, y, text, size=12):
    w = 34 + len(text) * size * 0.62
    return (
        f'<rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="{ACCENT}" fill-opacity="0.12" stroke="{ACCENT}" stroke-opacity="0.55"/>'
        f'<circle cx="{x + 15}" cy="{y + 14}" r="3.5" fill="{SOFT}" class="pulse"/><circle cx="{x + 15}" cy="{y + 14}" r="3.5" fill="{SOFT}"/>'
        + t(x + 26, y + 18.5, escape(text), size, SOFT, MONO, extra='letter-spacing="1.4"')
    )


def hero_wide():
    w, h = 840, 300
    lane_svg, lane_css = lanes(560, 92, 230, 120, "w")
    body = (
        frame(w, h)
        + pill(40, 36, "OPEN TO SENIOR ROLES · REMOTE OR RELOCATION")
        + t(38, 132, "Abdulsemed Mussema", 66, FG, SERIF, extra='letter-spacing="-1"')
        + t(40, 170, "Senior Software Engineer · Tech Manager", 20, MUTED, SANS, 500)
        + t(40, 226, 'I build products people <tspan font-style="italic" fill="' + SOFT + '">actually</tspan> use.', 30, FG, SERIF)
        + f'<rect x="40" y="252" width="760" height="1" fill="{LINE}"/>'
        + t(40, 278, "Addis Ababa, Ethiopia · UTC+3", 13, SUBTLE, MONO)
        + t(800, 278, "Flutter · Next.js · Node.js · PostgreSQL", 13, SUBTLE, MONO, anchor="end")
        + lane_svg
    )
    return svg(w, h, body, "Abdulsemed Mussema, Senior Software Engineer and Tech Manager in Addis Ababa. "
               "Open to senior roles, remote or relocation. I build products people actually use.",
               GLOW_CSS + PULSE_CSS + lane_css, serif=True)


def hero_narrow():
    w, h = 400, 430
    lane_svg, lane_css = lanes(28, 300, 330, 70, "n")
    body = (
        frame(w, h, glow=(1, 0))
        + pill(26, 28, "OPEN TO SENIOR ROLES", 12)
        + t(24, 118, "Abdulsemed", 58, FG, SERIF, extra='letter-spacing="-1"')
        + t(24, 170, "Mussema", 58, FG, SERIF, extra='letter-spacing="-1"')
        + t(26, 204, "Senior Software Engineer", 18, MUTED, SANS, 500)
        + t(26, 228, "Tech Manager", 18, MUTED, SANS, 500)
        + t(26, 272, 'I build products people <tspan font-style="italic" fill="' + SOFT + '">actually</tspan> use.', 25, FG, SERIF)
        + lane_svg
        + f'<rect x="26" y="388" width="348" height="1" fill="{LINE}"/>'
        + t(26, 412, "Addis Ababa · UTC+3 · remote or relocation", 13, SUBTLE, MONO)
    )
    return svg(w, h, body, "Abdulsemed Mussema, Senior Software Engineer and Tech Manager. Open to senior roles.",
               GLOW_CSS + PULSE_CSS + lane_css, serif=True)


# ------------------------------------------------------------------ stats

STATS = [
    ("4", "+", "YEARS", "shipping to production"),
    ("17", "", "PRODUCTS", "live for real users"),
    ("70K", "+", "DOWNLOADS", "Google Play & App Store"),
    ("6", "", "PACKAGES", "open source on pub.dev"),
]


def stat_block(x, y, value, suffix, label, note, size=46):
    return (
        t(x, y, f'{value}<tspan fill="{SOFT}">{suffix}</tspan>', size, FG, SERIF)
        + t(x + 2, y + 28, label, 12, SOFT, MONO, extra='letter-spacing="2"')
        + t(x + 2, y + 50, escape(note), 13.5, MUTED, SANS)
    )


def stats_wide():
    w, h = 840, 150
    body = frame(w, h, 18, glow=(0.5, -0.3))
    col = w / 4
    for i, s in enumerate(STATS):
        x = 36 + i * col
        body += stat_block(x, 66, *s)
        if i:
            body += f'<rect x="{i * col:.0f}" y="28" width="1" height="94" fill="{LINE}"/>'
    return svg(w, h, body, "4+ years shipping, 17 products live, 70K+ app downloads, 6 open-source packages on pub.dev", serif=True)


def stats_narrow():
    w, h = 400, 250
    body = frame(w, h, 18, glow=(0.5, -0.3))
    for i, s in enumerate(STATS):
        cx, cy = i % 2, i // 2
        body += stat_block(26 + cx * 200, 70 + cy * 115, *s, size=44)
    body += f'<rect x="200" y="24" width="1" height="202" fill="{LINE}"/><rect x="24" y="125" width="352" height="1" fill="{LINE}"/>'
    return svg(w, h, body, "4+ years, 17 products, 70K+ downloads, 6 pub.dev packages", serif=True)


# ------------------------------------------------------------------ buttons

def button(label, primary=False, arrow=True):
    size = 14
    text = label + ("  ↗" if arrow else "")
    w = int(36 + len(text) * 7.9)
    h = 40
    fill = ACCENT if primary else SURFACE
    stroke = ACCENT if primary else LINE_STRONG
    color = "#FFF7F1" if primary else FG
    body = (
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{(h - 1) / 2}" fill="{fill}" stroke="{stroke}"/>'
        + t(w / 2, 25.5, escape(text), size, color, SANS, 600, "middle")
    )
    return svg(w, h, body, label)


BUTTONS = {
    "btn-portfolio.svg": ("Portfolio", True),
    "btn-resume.svg": ("Résumé (PDF)", False),
    "btn-linkedin.svg": ("LinkedIn", False),
    "btn-email.svg": ("Email me", False),
    "btn-email-primary.svg": ("abdumussema22@gmail.com", True),
    "btn-pubdev.svg": ("pub.dev", True),
    "btn-source.svg": ("Source", False),
    "btn-article.svg": ("Read the write-up · 8 min", False),
}

# ------------------------------------------------------------------ synclane


def synclane_css(axis, a, b, fail, prefix):
    """Packet keyframes along one axis: try, fail, back off, retry, land."""
    prop = "translateX" if axis == "x" else "translateY"
    return (
        f".{prefix}pk{{animation:{prefix}pk 7s ease-in-out infinite}}"
        f"@keyframes {prefix}pk{{0%{{transform:{prop}(0);fill:{ACCENT}}}"
        f"18%{{transform:{prop}({fail}px);fill:{ACCENT}}}20%,36%{{transform:{prop}({fail}px);fill:{WARN}}}"
        f"46%,52%{{transform:{prop}(0);fill:{ACCENT}}}74%,100%{{transform:{prop}({b - a}px);fill:{ACCENT}}}}}"
        f".{prefix}lost{{opacity:0;animation:{prefix}lost 7s infinite}}@keyframes {prefix}lost{{0%,18%,38%,100%{{opacity:0}}20%,36%{{opacity:1}}}}"
        f".{prefix}ok{{opacity:0;animation:{prefix}ok 7s infinite}}@keyframes {prefix}ok{{0%,72%,96%,100%{{opacity:0}}74%,94%{{opacity:1}}}}"
        f".{prefix}idle{{animation:{prefix}idle 7s infinite}}@keyframes {prefix}idle{{0%,16%,40%,70%,98%,100%{{opacity:1}}18%,38%,72%,96%{{opacity:0}}}}"
        f".flow{{animation:flow 1.6s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-24}}}}"
    )


def node(x, y, w, h, title, sub, accent=False):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{SURFACE}" stroke="{ACCENT if accent else LINE_STRONG}"/>'
        + t(x + 18, y + 29, escape(title), 16, FG, SANS, 650)
        + t(x + 18, y + 51, escape(sub), 12.5, MUTED, MONO)
    )


PROOF = [("160/160", "pub points"), ("320", "tests"), ("6", "packages")]


def synclane_wide():
    w, h = 840, 330
    ny, nh = 150, 66
    a, b = (36, 246), (316, 524)
    c = (594, 804)
    wy = ny + nh / 2
    status_x = (b[1] + c[0]) / 2
    body = (
        frame(w, h, 18)
        + f'<rect x="36" y="32" width="104" height="24" rx="12" fill="{ACCENT}"/>'
        + t(88, 48.5, "PUBLISHED", 11, "#FFF7F1", MONO, 600, "middle", 'letter-spacing="1.6"')
        + t(152, 49, "pub.dev · v1.1.0 · stable · MIT", 13, MUTED, MONO)
        + t(34, 100, 'SyncLane<tspan fill="' + ACCENT + '">.</tspan>', 46, FG, SERIF)
        + t(220, 99, "Offline-first sync for Flutter. Keep your database, keep your backend.", 15, MUTED, SANS)
        + f'<path d="M{a[1]} {wy}H{b[0]}" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="4 8" class="flow"/>'
        + f'<path d="M{b[1]} {wy}H{c[0]}" stroke="{LINE_STRONG}" stroke-width="2"/>'
        + node(a[0], ny, a[1] - a[0], nh, "Flutter app", "write + enqueue, 1 txn")
        + node(b[0], ny, b[1] - b[0], nh, "Durable outbox", "leases · retries · order")
        + node(c[0], ny, c[1] - c[0], nh, "Your REST API", "dedupes on idempotency key", True)
        + f'<rect class="wpk" x="{b[1] + 4}" y="{wy - 8}" width="26" height="16" rx="5" fill="{ACCENT}"/>'
        + t(status_x, ny - 14, "at-least-once delivery", 12.5, SUBTLE, MONO, anchor="middle", extra='class="widle"')
        + t(status_x, ny - 14, "connection lost · retry in 2.4s", 12.5, WARN, MONO, anchor="middle", extra='class="wlost"')
        + t(status_x, ny - 14, "201 Created · same key, no duplicate", 12.5, SOFT, MONO, anchor="middle", extra='class="wok"')
        + f'<rect x="36" y="252" width="768" height="1" fill="{LINE}"/>'
    )
    x = 36
    for v, l in PROOF:
        body += t(x, 288, f'{v}<tspan fill="{MUTED}" font-weight="400"> {l}</tspan>', 15, FG, MONO, 700)
        x += 40 + (len(v) + len(l) + 1) * 9.2
    body += t(804, 288, "github.com/AbdulsemedM/synclane", 13, SUBTLE, MONO, anchor="end")
    css = synclane_css("x", b[1] + 4, c[0] - 30, 40, "w") + GLOW_CSS
    return svg(w, h, body, "SyncLane, an offline-first sync engine for Flutter on pub.dev. Local writes go into a durable "
               "outbox and reach your REST API with leases, retries and idempotency keys. 160/160 pub points, 320 tests, 6 packages, MIT.",
               css, serif=True)


def synclane_narrow():
    w, h = 400, 560
    nx, nw, nh = 28, 344, 64
    ys = (168, 284, 400)
    body = (
        frame(w, h, 18)
        + f'<rect x="28" y="28" width="104" height="24" rx="12" fill="{ACCENT}"/>'
        + t(80, 44.5, "PUBLISHED", 11, "#FFF7F1", MONO, 600, "middle", 'letter-spacing="1.6"')
        + t(144, 45, "pub.dev · v1.1.0", 13, MUTED, MONO)
        + t(26, 104, 'SyncLane<tspan fill="' + ACCENT + '">.</tspan>', 46, FG, SERIF)
        + t(28, 134, "Offline-first sync for Flutter.", 15, MUTED, SANS)
        + f'<path d="M{w / 2} {ys[0] + nh}V{ys[1]}" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="4 8" class="flow"/>'
        + f'<path d="M{w / 2} {ys[1] + nh}V{ys[2]}" stroke="{LINE_STRONG}" stroke-width="2"/>'
        + node(nx, ys[0], nw, nh, "Flutter app", "write + enqueue, 1 txn")
        + node(nx, ys[1], nw, nh, "Durable outbox", "leases · retries · order")
        + node(nx, ys[2], nw, nh, "Your REST API", "dedupes on idempotency key", True)
        + f'<rect class="npk" x="{w / 2 - 8}" y="{ys[1] + nh + 2}" width="16" height="16" rx="5" fill="{ACCENT}"/>'
        + t(w / 2 + 18, ys[1] + nh + 32, "at-least-once", 12.5, SUBTLE, MONO, extra='class="nidle"')
        + t(w / 2 + 18, ys[1] + nh + 32, "lost · retry 2.4s", 12.5, WARN, MONO, extra='class="nlost"')
        + t(w / 2 + 18, ys[1] + nh + 32, "201 · no duplicate", 12.5, SOFT, MONO, extra='class="nok"')
        + f'<rect x="28" y="488" width="344" height="1" fill="{LINE}"/>'
    )
    x = 28
    for v, l in PROOF[:3]:
        body += t(x, 522, f'{v}<tspan fill="{MUTED}" font-weight="400"> {l}</tspan>', 13.5, FG, MONO, 700)
        x += 22 + (len(v) + len(l) + 1) * 8.3
    css = synclane_css("y", ys[1] + nh, ys[2] - 18, 14, "n") + GLOW_CSS
    return svg(w, h, body, "SyncLane: Flutter app to durable outbox to your REST API, with retries and idempotency keys. "
               "160/160 pub points, 320 tests, 6 packages.", css, serif=True)


# ------------------------------------------------------------------ project cards

IMG = PORTFOLIO / "public/images/projects"


def icon_data(name, tile=False):
    im = Image.open(IMG / name).convert("RGBA")
    if tile:
        im.thumbnail((92, 92))
        canvas = Image.new("RGBA", (112, 112), (246, 243, 238, 255))
        canvas.paste(im, ((112 - im.width) // 2, (112 - im.height) // 2), im)
        im = canvas
    else:
        im = im.resize((112, 112), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


PROJECTS = [
    dict(slug="commercepal", title="CommercePal", org="HudHud Corporation", icon="commercepal-icon.webp",
         lines=["B2B and B2C e-commerce app with in-app", "payments, live on Google Play."],
         tags="FLUTTER · FIREBASE · STRIPE · BLOC", chip="50K+ downloads", cta="Google Play"),
    dict(slug="hudhud-campus", title="HudHud Campus", org="HudHud Corporation", icon="hudhud-campus-icon.webp",
         lines=["School platform for parents and teachers:", "QR attendance, marks and fee payments."],
         tags="FLUTTER · FIREBASE · QR · PAYMENTS", chip="New in 2026", cta="Google Play"),
    dict(slug="zakat-awqaf", title="Zakat & Awqaf", org="Ethiopian Zakat & Awqaf Commission", icon="ezac-icon.webp",
         lines=["Zakat calculation, verified causes and", "waqf endowments with transparent impact."],
         tags="FLUTTER · BLOC · PAYMENTS · MAPS", chip="5 languages", cta="ezaac.com"),
    dict(slug="abaymart", title="AbayMart", org="HudHud Corporation", icon="abaymart-icon.webp",
         lines=["Shopping app with Telebirr payments,", "live order tracking and in-app chat."],
         tags="FLUTTER · FIREBASE · TELEBIRR · NODE.JS", chip="Telebirr payments", cta="abbaymart.com"),
    dict(slug="merchant-nation", title="Merchant Nation", org="Cooperative Bank of Oromia", icon=None, mono="MN",
         lines=["Field operations and branch management,", "built solo from database to cloud."],
         tags="NEXT.JS · NODE.JS · AWS · POSTGRESQL", chip="Solo build", cta="Live demo"),
    dict(slug="michu-mizan", title="Michu-Mizan", org="Cooperative Bank of Oromia", icon="michu-mizan-logo.webp", tile=True,
         lines=["Interest-free, Sharia-compliant financing", "for micro, small and medium enterprises."],
         tags="FLUTTER · DART · FIREBASE · STRIPE", chip="Islamic finance", cta="michumizan.com"),
]


def project_card(p):
    w, h = 410, 232
    if p.get("icon"):
        href = icon_data(p["icon"], p.get("tile", False))
        icon = (f'<clipPath id="ic"><rect x="24" y="24" width="56" height="56" rx="14"/></clipPath>'
                f'<image href="{href}" x="24" y="24" width="56" height="56" clip-path="url(#ic)"/>')
    else:
        icon = (f'<defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ACCENT}"/>'
                f'<stop offset="1" stop-color="#5A240A"/></linearGradient></defs>'
                f'<rect x="24" y="24" width="56" height="56" rx="14" fill="url(#mg)"/>'
                + t(52, 61, p["mono"], 24, "#FFF7F1", SERIF, anchor="middle"))
    icon += f'<rect x="24.5" y="24.5" width="55" height="55" rx="13.5" fill="none" stroke="#fff" stroke-opacity="0.1"/>'
    chip_w = 22 + len(p["chip"]) * 7.3
    body = (
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{SURFACE}" stroke="{LINE}"/>'
        + icon
        + t(96, 56, escape(p["title"]), 30, FG, SERIF)
        + t(97, 77, escape(p["org"].upper()), 11.5, MUTED, MONO, extra='letter-spacing="0.6"')
        + t(24, 118, escape(p["lines"][0]), 15.5, "#D8D3CC", SANS)
        + t(24, 141, escape(p["lines"][1]), 15.5, "#D8D3CC", SANS)
        + t(24, 171, escape(p["tags"]), 11.5, SUBTLE, MONO, extra='letter-spacing="0.4"')
        + f'<rect x="24" y="186" width="{chip_w:.0f}" height="26" rx="13" fill="{ACCENT}" fill-opacity="0.14" stroke="{ACCENT}" stroke-opacity="0.5"/>'
        + t(24 + chip_w / 2, 203.5, escape(p["chip"]), 12.5, SOFT, SANS, 600, "middle")
        + t(386, 204, escape(p["cta"]) + " ↗", 13.5, FG, SANS, 600, "end")
    )
    label = f'{p["title"]}, {p["org"]}. {" ".join(p["lines"])} {p["chip"]}.'
    return svg(w, h, body, label, serif=True)


def main():
    write("hero.svg", hero_wide())
    write("hero-narrow.svg", hero_narrow())
    write("stats.svg", stats_wide())
    write("stats-narrow.svg", stats_narrow())
    write("synclane.svg", synclane_wide())
    write("synclane-narrow.svg", synclane_narrow())
    for name, (label, primary) in BUTTONS.items():
        write(name, button(label, primary))
    for p in PROJECTS:
        write(f'work-{p["slug"]}.svg', project_card(p))


main()
