"""Generate profile README cards as self-contained SVGs with embedded, subsetted fonts.

Usage: python3 gen.py <out_dir> [thumbnail.jpg]
"""
import base64, io, os, sys
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools import subset

OUT = sys.argv[1]
THUMB = sys.argv[2] if len(sys.argv) > 2 else os.path.join(OUT, "eysip-thumb.jpg")
FD = "/usr/share/fonts/truetype/ubuntu/"
FONTS = {"title": FD + "Ubuntu-B.ttf", "body": FD + "Ubuntu-R.ttf", "mono": FD + "UbuntuMono-R.ttf"}
_tt = {k: TTFont(v) for k, v in FONTS.items()}

# warm "blueprint" palette: warm black paper, cream ink, amber to coral accent
BG0, BG1 = "#100d0b", "#1a1512"
LINE = "#3a2f27"
TEXT, MUTED, DIM = "#f4ead8", "#b8a993", "#7d6f5e"
A1, A2 = "#ffb547", "#ff6b4a"
# headings sit on GitHub's own background, so they use tones that read on both light and dark
H1, H2 = "#e8772e", "#d9542f"


def width(text, kind, size):
    f = _tt[kind]
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return sum(hmtx[cmap.get(ord(c), cmap[ord("?")])][0] for c in text) * size / upm


def wrap(text, kind, size, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if width(t, kind, size) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur]


def font_css(chars):
    css = []
    for kind, path in FONTS.items():
        if not chars[kind]:
            continue
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "liga"]
        f = TTFont(path)
        s = subset.Subsetter(opts)
        s.populate(text=chars[kind] + " ")
        s.subset(f)
        buf = io.BytesIO()
        f.flavor = "woff2"
        f.save(buf)
        b64 = base64.b64encode(buf.getvalue()).decode()
        css.append(f"@font-face{{font-family:'p-{kind}';src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "".join(css)


class SVG:
    def __init__(self, w, h):
        self.w, self.h, self.parts = w, h, []
        self.chars = {"title": "", "body": "", "mono": ""}

    def text(self, x, y, s, kind, size, fill, extra=""):
        self.chars[kind] += s
        self.parts.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="p-{kind}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>')

    def raw(self, s):
        self.parts.append(s)

    def save(self, path, anim=""):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               f'<style>{font_css(self.chars)}{anim}</style>' + "".join(self.parts) + "</svg>")
        open(os.path.join(OUT, path), "w").write(svg)


ANIM = (".blink{animation:blink 2.4s ease-in-out infinite}"
        "@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}"
        ".scan{animation:scan 7s linear infinite}"
        "@keyframes scan{0%{transform:translateX(-30%)}100%{transform:translateX(130%)}}")


def panel(svg, x, y, w, h, uid, glow=True):
    """Warm card with a fine grid, an accent glow, crop marks at the corners and a moving scan line on top."""
    svg.raw(f'''<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<radialGradient id="gl{uid}" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{A2}" stop-opacity=".16"/><stop offset="1" stop-color="{A2}" stop-opacity="0"/></radialGradient>
<linearGradient id="sc{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A1}" stop-opacity="0"/><stop offset=".5" stop-color="{A1}"/><stop offset="1" stop-color="{A1}" stop-opacity="0"/></linearGradient>
<pattern id="gr{uid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{A1}" stroke-opacity=".045"/></pattern>
<clipPath id="cl{uid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath>
</defs>
<g clip-path="url(#cl{uid})">
<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#bg{uid})"/>
<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#gr{uid})"/>
{f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#gl{uid})"/>' if glow else ''}
<rect class="scan" x="{x}" y="{y}" width="{w*0.35:.0f}" height="2" fill="url(#sc{uid})"/>
</g>
<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="6" fill="none" stroke="{LINE}"/>''')
    m, k = 8, 12  # crop marks
    for cx, cy, dx, dy in ((x + m, y + m, 1, 1), (x + w - m, y + m, -1, 1), (x + m, y + h - m, 1, -1), (x + w - m, y + h - m, -1, -1)):
        svg.raw(f'<path d="M{cx} {cy + dy*k}V{cy}H{cx + dx*k}" fill="none" stroke="{A1}" stroke-width="1.5" stroke-opacity=".8"/>')


def header(path, w=980, h=170):
    svg = SVG(w, h)
    panel(svg, 0, 0, w, h, "h")
    svg.text(44, 84, "Satyajit S", "title", 50, TEXT)
    svg.raw(f'<rect class="blink" x="{44 + width("Satyajit S", "title", 50) + 8:.0f}" y="48" width="14" height="38" fill="{A1}"/>')
    svg.text(46, 124, "robotics  /  physical AI  /  robot learning", "mono", 18, MUTED)
    # hazard stripes, bottom right
    sx, sy = w - 150, h - 36
    svg.raw(f'<defs><pattern id="hz" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="16" fill="{A1}"/></pattern></defs>'
            f'<rect x="{sx}" y="{sy}" width="110" height="10" fill="url(#hz)" opacity=".85"/>')
    svg.save(path, ANIM)


def heading(path, label, w=980, h=52):
    svg = SVG(w, h)
    svg.raw(f'<defs><linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{H1}"/><stop offset="1" stop-color="{H2}" stop-opacity="0"/></linearGradient></defs>')
    svg.raw(f'<rect x="0" y="14" width="6" height="24" fill="{H1}"/>')
    svg.text(18, 34, label.upper(), "title", 20, H1, 'letter-spacing="3"')
    tw = 18 + width(label.upper(), "title", 20) + 3 * len(label) + 16
    svg.raw(f'<rect x="{tw:.0f}" y="26" width="{w - tw:.0f}" height="1.5" fill="url(#hl)" opacity=".7"/>')
    svg.save(path)


def about(path, w, h):
    pad = 32
    svg = SVG(w, h)
    panel(svg, 0, 0, w, h, "a")
    svg.text(pad, pad + 14, "// about", "mono", 14, A1)
    paras = [
        "3rd-year Computer Science student at IIITDM Kancheepuram, working on robot learning.",
        "This summer at the e-Yantra internship (eYSIP 2026, IIT Bombay) I worked on VLA-based "
        "bimanual stacking: two SO-101 arms, teleoperated demos, and four policies (ACT, SmolVLA, "
        "pi0, GR00T) trained and compared on stacking, pick-and-place and arranging cups.",
    ]
    y = pad + 50
    for p in paras:
        for ln in wrap(p, "body", 16, w - 2 * pad):
            svg.text(pad, y, ln, "body", 16, TEXT)
            y += 25
        y += 12
    svg.save(path, ANIM)


def video(path, w, h, thumb):
    pad = 14
    svg = SVG(w, h)
    panel(svg, 0, 0, w, h, "v", glow=False)
    iw = w - 2 * pad
    ih = iw * 9 / 16
    b64 = base64.b64encode(open(thumb, "rb").read()).decode()
    svg.raw(f'<defs><clipPath id="ic"><rect x="{pad}" y="{pad}" width="{iw}" height="{ih:.1f}" rx="4"/></clipPath></defs>'
            f'<image href="data:image/jpeg;base64,{b64}" x="{pad}" y="{pad}" width="{iw}" height="{ih:.1f}" clip-path="url(#ic)" preserveAspectRatio="xMidYMid slice"/>'
            f'<rect x="{pad}" y="{pad}" width="{iw}" height="{ih:.1f}" fill="{BG0}" opacity=".25"/>')
    cx, cy = w / 2, pad + ih / 2
    svg.raw(f'<circle class="blink" cx="{cx}" cy="{cy:.1f}" r="38" fill="none" stroke="{A1}" stroke-width="2" opacity=".6"/>'
            f'<circle cx="{cx}" cy="{cy:.1f}" r="30" fill="{A2}"/>'
            f'<path d="M{cx-9} {cy-14:.1f}L{cx+15} {cy:.1f}L{cx-9} {cy+14:.1f}Z" fill="{TEXT}"/>')
    ty = pad + ih + 30
    svg.text(pad + 4, ty, "VLA Bimanual Stacking", "title", 17, TEXT)
    svg.text(pad + 4, ty + 22, "eYSIP 2026  ·  watch on YouTube", "mono", 14, A1)
    svg.save(path, ANIM)


REPO_ICON = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8"
             "a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 "
             "4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0"
             "L5.4 15.7a.25.25 0 0 1-.4-.2Z")


def repo_lines(desc, w):
    return wrap(desc, "body", 14, w - 48)


def card_height(desc, w):
    return 70 + (len(repo_lines(desc, w)) - 1) * 21 + 62


def repo_card(svg, x, y, w, h, idx, name, desc, stack, uid):
    """Repository-style card: icon + name, index number, description, language dot + stack."""
    panel(svg, x, y, w, h, uid)
    svg.raw(f'<path d="{REPO_ICON}" transform="translate({x+24} {y+26})" fill="{DIM}"/>')
    svg.text(x + 48, y + 40, name, "title", 18, A1)
    num = f"{idx:02d}"
    svg.text(x + w - 24 - width(num, "title", 34), y + 48, num, "title", 34, A2, 'fill-opacity=".22"')
    for i, ln in enumerate(repo_lines(desc, w)):
        svg.text(x + 24, y + 70 + i * 21, ln, "body", 14, MUTED)
    by = y + h - 24
    svg.raw(f'<circle cx="{x+30}" cy="{by-5}" r="5" fill="{A2}"/>')
    svg.text(x + 42, by, "Python", "body", 13, MUTED)
    svg.text(x + 42 + width("Python", "body", 13) + 14, by, "  ·  ".join(stack), "mono", 14, DIM)


def pinned_card(path, idx, p, w, h):
    svg = SVG(w, h)
    repo_card(svg, 0, 0, w, h, idx, *p, uid="p")
    svg.save(path, ANIM)


def carousel(path, items, start, w=980, cw=800, hold=4.0):
    """Auto-sliding carousel: each card holds, then slides left; a clone of the first card makes the loop seamless."""
    n, slide = len(items), 0.6
    ch = max(card_height(d, cw) for _, d, _ in items)
    h = ch + 44
    svg = SVG(w, h)
    period = n * (hold + slide)
    kf = []
    for i in range(n):
        t0 = i * (hold + slide) / period * 100
        t1 = (i * (hold + slide) + hold) / period * 100
        kf += [f"{t0:.2f}%{{transform:translateX({-i*w}px)}}", f"{t1:.2f}%{{transform:translateX({-i*w}px)}}"]
    kf.append(f"100%{{transform:translateX({-n*w}px)}}")
    anim = ANIM + (f".track{{animation:slide {period}s cubic-bezier(.65,0,.35,1) infinite}}"
                   f"@keyframes slide{{{''.join(kf)}}}")
    for i in range(n):
        a = i * (hold + slide) / period * 100
        b = (i + 1) * (hold + slide) / period * 100
        if i == 0:
            steps = f"0%{{opacity:1}}{b-.01:.2f}%{{opacity:1}}{b:.2f}%{{opacity:.25}}99.99%{{opacity:.25}}100%{{opacity:1}}"
        else:
            steps = f"0%{{opacity:.25}}{a:.2f}%{{opacity:1}}{b-.01:.2f}%{{opacity:1}}{b:.2f}%{{opacity:.25}}100%{{opacity:.25}}"
        anim += f".d{i}{{animation:d{i} {period}s step-end infinite}}@keyframes d{i}{{{steps}}}"
    x0 = (w - cw) / 2
    svg.raw(f'<defs><clipPath id="cc"><rect x="{x0}" y="0" width="{cw}" height="{ch}" rx="6"/></clipPath></defs><g clip-path="url(#cc)"><g class="track">')
    for i, (name, desc, stack) in enumerate(items + items[:1]):
        repo_card(svg, i * w + x0, 0, cw, ch, start + i % n, name, desc, stack, f"c{i}")
    svg.raw("</g></g>")
    for d, cx in ((-1, x0 / 2), (1, w - x0 / 2)):
        cy = ch / 2
        svg.raw(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{BG1}" stroke="{A1}" stroke-opacity=".5"/>'
                f'<path d="M{cx - 4*d} {cy-8}L{cx + 4*d} {cy}L{cx - 4*d} {cy+8}" fill="none" stroke="{A1}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    for i in range(n):
        dx = w / 2 + (i - (n - 1) / 2) * 22
        svg.raw(f'<rect class="d{i}" x="{dx-8}" y="{ch+21}" width="16" height="5" rx="2.5" fill="{H1}"/>')
    svg.save(path, anim)


os.makedirs(OUT, exist_ok=True)
header("header.svg")
heading("h-about.svg", "about")
heading("h-pinned.svg", "pinned")
heading("h-more.svg", "more projects")
heading("h-activity.svg", "contributions")
about("about.svg", 560, 300)
video("eysip-video.svg", 400, 300, THUMB)

PINNED = [
    ("g1-blind-walking.svg", ("g1-blind-walking",
     "Blind walking policy for the Unitree G1 humanoid using only IMU and joint encoders, tested sim-to-sim in MuJoCo and PyBullet.",
     ["mjlab", "PPO", "ONNX"])),
    ("grayscale2rgb.svg", ("grayscale2rgb",
     "Colourises grayscale face images with a conditional diffusion model (DDPM) and a custom UNet, with classifier-free guidance.",
     ["PyTorch", "DDPM", "UNet"])),
    ("td3-autonav.svg", ("TD3-AutoNav",
     "TD3 agent driving a TurtleBot3 through Gazebo mazes from LiDAR, generalising to unseen layouts.",
     ["ROS 2", "Gazebo", "SB3"])),
    ("cartesian-5dof.svg", ("cartesian-control-5dof",
     "Real-time Cartesian teleoperation of a custom 5-DOF arm through MoveIt Servo and ros2_control.",
     ["ROS 2", "MoveIt 2"])),
]
ph = max(card_height(p[1], 480) for _, p in PINNED)
for i, (f, p) in enumerate(PINNED, 1):
    pinned_card(f, i, p, 480, ph)

carousel("carousel.svg", [
    ("VizDoom", "Ongoing team project: an RL tester explores generated Doom levels with planted bugs, checked against a hidden answer key.",
     ["ViZDoom", "Gymnasium", "PPO"]),
    ("stable-diffusion", "Stable Diffusion v1.5 rebuilt module by module in PyTorch: VAE, CLIP text encoder, UNet and sampler.",
     ["PyTorch", "CLIP", "VAE"]),
], start=len(PINNED) + 1)
print("ok")
