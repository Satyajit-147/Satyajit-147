"""Generate profile README cards as self-contained SVGs with embedded, subsetted fonts."""
import base64, io, os, sys
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools import subset

OUT = sys.argv[1]
FD = "/usr/share/fonts/truetype/ubuntu/"
FONTS = {"title": FD + "Ubuntu-B.ttf", "body": FD + "Ubuntu-R.ttf", "mono": FD + "UbuntuMono-B.ttf"}
_tt = {k: TTFont(v) for k, v in FONTS.items()}

BG0, BG1 = "#0b1020", "#111a2e"
TEXT, MUTED, DIM = "#e6edf7", "#9aa8bf", "#5b6b85"
A1, A2 = "#5eead4", "#a78bfa"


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

    def render(self, anim=""):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
                f'<style>{font_css(self.chars)}{anim}</style>' + "".join(self.parts) + "</svg>")


ANIM = (".dot{animation:pulse 2.4s ease-in-out infinite}"
        "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}"
        ".sweep{animation:sweep 6s linear infinite}"
        "@keyframes sweep{0%{transform:translateX(-40%)}100%{transform:translateX(140%)}}")


def frame(svg, w, h, uid):
    svg.raw(f'''<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<linearGradient id="bd{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{A1}" stop-opacity=".9"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".06"/><stop offset="1" stop-color="{A2}" stop-opacity=".7"/></linearGradient>
<radialGradient id="gl{uid}" cx=".92" cy="0" r=".7"><stop offset="0" stop-color="{A2}" stop-opacity=".22"/><stop offset="1" stop-color="{A2}" stop-opacity="0"/></radialGradient>
<linearGradient id="sw{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A1}" stop-opacity="0"/><stop offset=".5" stop-color="{A1}" stop-opacity=".9"/><stop offset="1" stop-color="{A1}" stop-opacity="0"/></linearGradient>
<pattern id="gr{uid}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity=".05"/></pattern>
<clipPath id="cl{uid}"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#cl{uid})">
<rect width="{w}" height="{h}" fill="url(#bg{uid})"/>
<rect width="{w}" height="{h}" fill="url(#gr{uid})"/>
<rect width="{w}" height="{h}" fill="url(#gl{uid})"/>
<rect class="sweep" x="0" y="1" width="{w*0.4:.0f}" height="2" fill="url(#sw{uid})"/>
</g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="none" stroke="url(#bd{uid})" stroke-width="1.5"/>''')


def pills(svg, x, y, tags, maxw, size=13):
    cx, cy = x, y
    for t in tags:
        tw = width(t, "mono", size) + 20
        if cx + tw > x + maxw:
            cx, cy = x, cy + 32
        svg.raw(f'<rect x="{cx:.1f}" y="{cy}" width="{tw:.1f}" height="24" rx="12" fill="{A1}" fill-opacity=".08" stroke="{A1}" stroke-opacity=".35"/>')
        svg.text(cx + 10, cy + 16.5, t, "mono", size, A1)
        cx += tw + 8
    return cy + 24


def heading(path, label, w=980, h=56):
    svg = SVG(w, h)
    svg.raw(f'<defs><linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#7c6fd6" stop-opacity="0"/></linearGradient></defs>')
    # transparent background: mid-tone colors that read on both GitHub light and dark themes
    svg.text(0, 34, "//", "mono", 22, "#14b8a6")
    svg.text(34, 34, label, "title", 24, "#7c6fd6")
    tw = 34 + width(label, "title", 24) + 18
    svg.raw(f'<rect x="{tw:.0f}" y="26" width="{w - tw:.0f}" height="1.5" fill="url(#hl)" opacity=".6"/>')
    open(os.path.join(OUT, path), "w").write(svg.render())


def header(path, w=980, h=170):
    svg = SVG(w, h)
    frame(svg, w, h, "h")
    svg.text(40, 82, "Satyajit S", "title", 48, TEXT)
    svg.raw(f'<circle class="dot" cx="46" cy="118" r="5" fill="{A1}"/>')
    svg.text(62, 123, "robotics  ·  physical AI  ·  robot learning", "mono", 18, MUTED)
    open(os.path.join(OUT, path), "w").write(svg.render(ANIM))


def interests(path, items, w=980):
    pad = 32
    svg = SVG(w, 10)
    cx, cy, size = pad, pad, 15
    rows = []
    for t in items:
        tw = width(t, "body", size) + 40
        if cx + tw > w - pad:
            cx, cy = pad, cy + 46
        rows.append((cx, cy, tw, t))
        cx += tw + 12
    svg.h = h = cy + 34 + pad
    frame(svg, w, h, "i")
    for x, y, tw, t in rows:
        svg.raw(f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="34" rx="17" fill="#ffffff" fill-opacity=".03" stroke="{A2}" stroke-opacity=".45"/>')
        svg.raw(f'<circle cx="{x+16:.1f}" cy="{y+17}" r="3.5" fill="{A1}"/>')
        svg.text(x + 28, y + 22.5, t, "body", size, TEXT)
    open(os.path.join(OUT, path), "w").write(svg.render(ANIM))


REPO_ICON = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8"
             "a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 "
             "4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.25.25 0 0 0-.3 0"
             "L5.4 15.7a.25.25 0 0 1-.4-.2Z")
PIN_ICON = ("M4.456.734a1.75 1.75 0 0 1 2.826.504l.613 1.327a3.08 3.08 0 0 0 2.084 1.707l2.454.584c1.332.317 1.8 1.972.832 "
            "2.94L11.06 10l3.72 3.72a.748.748 0 0 1-.332 1.265.75.75 0 0 1-.729-.205L10 11.06l-2.204 2.205c-.968.968-2.623.5-"
            "2.94-.832l-.584-2.454a3.08 3.08 0 0 0-1.707-2.084l-1.327-.613a1.75 1.75 0 0 1-.504-2.826L4.456.734Z")
LINK, LANG = "#58a6ff", "#3572A5"


def repo_lines(desc, w):
    return wrap(desc, "body", 14, w - 48)


def repo_card(svg, x, y, w, h, name, desc, stack, uid, pinned=False):
    """Repository-style card: icon + name, description, language dot + stack."""
    svg.raw(f'''<defs><radialGradient id="rg{uid}" cx="0" cy="0" r="1"><stop offset="0" stop-color="{A2}" stop-opacity=".14"/><stop offset="1" stop-color="{A2}" stop-opacity="0"/></radialGradient></defs>
<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="10" fill="#0d1117" stroke="#30363d"/>
<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="10" fill="url(#rg{uid})"/>
<path d="{REPO_ICON}" transform="translate({x+24} {y+25})" fill="#7d8590"/>''')
    svg.text(x + 48, y + 38, name, "title", 18, LINK)
    if pinned:
        svg.raw(f'<path d="{PIN_ICON}" transform="translate({x+w-40} {y+24})" fill="{A1}"/>')
    for i, ln in enumerate(repo_lines(desc, w)):
        svg.text(x + 24, y + 68 + i * 21, ln, "body", 14, "#9198a1")
    by = y + h - 24
    svg.raw(f'<circle cx="{x+30}" cy="{by-5}" r="6" fill="{LANG}"/>')
    svg.text(x + 42, by, "Python", "body", 13, "#9198a1")
    svg.text(x + 42 + width("Python", "body", 13) + 14, by, "  ·  ".join(stack), "mono", 13, "#7d8590")


def card_height(desc, w):
    return 68 + (len(repo_lines(desc, w)) - 1) * 21 + 62


def pinned_card(path, p, w, h):
    svg = SVG(w, h)
    repo_card(svg, 0, 0, w, h, p[0], p[1], p[2], "p", pinned=True)
    open(os.path.join(OUT, path), "w").write(svg.render())


def carousel(path, items, w=980, cw=800, hold=4.0):
    """Auto-sliding carousel: each card holds, then slides left; a clone of the first card makes the loop seamless."""
    n, slide = len(items), 0.6
    ch = max(card_height(d, cw) for _, d, _ in items)
    h = ch + 44
    svg = SVG(w, h)
    period = n * (hold + slide)
    kf, dot_kf = [], []
    for i in range(n):
        t0 = i * (hold + slide) / period * 100
        t1 = (i * (hold + slide) + hold) / period * 100
        kf += [f"{t0:.2f}%{{transform:translateX({-i*w}px)}}", f"{t1:.2f}%{{transform:translateX({-i*w}px)}}"]
    kf.append(f"100%{{transform:translateX({-n*w}px)}}")
    anim = (f".track{{animation:slide {period}s cubic-bezier(.65,0,.35,1) infinite}}"
            f"@keyframes slide{{{''.join(kf)}}}")
    for i in range(n):
        a = i * (hold + slide) / period * 100
        b = ((i + 1) * (hold + slide)) / period * 100
        steps = "0%{opacity:.25}" if i else "0%{opacity:1}"
        steps += f"{max(a-.01,0):.2f}%{{opacity:{1 if i == 0 else .25}}}{a:.2f}%{{opacity:1}}{b-.01:.2f}%{{opacity:1}}{b:.2f}%{{opacity:.25}}"
        if i == 0:
            steps = f"0%{{opacity:1}}{b-.01:.2f}%{{opacity:1}}{b:.2f}%{{opacity:.25}}{100-0.01:.2f}%{{opacity:.25}}100%{{opacity:1}}"
        else:
            steps += "100%{opacity:.25}"
        anim += f".d{i}{{animation:d{i} {period}s step-end infinite}}@keyframes d{i}{{{steps}}}"
    x0 = (w - cw) / 2
    svg.raw(f'<defs><clipPath id="cc"><rect x="{x0}" y="0" width="{cw}" height="{ch}" rx="10"/></clipPath></defs><g clip-path="url(#cc)"><g class="track">')
    for i, (name, desc, stack) in enumerate(items + items[:1]):
        repo_card(svg, i * w + x0, 0, cw, ch, name, desc, stack, f"c{i}")
    svg.raw("</g></g>")
    for side, cx in (("‹", x0 / 2), ("›", w - x0 / 2)):
        svg.raw(f'<circle cx="{cx}" cy="{ch/2}" r="22" fill="#161b22" stroke="#30363d"/>')
        svg.text(cx - 6, ch / 2 + 9, side, "title", 28, "#c9d1d9")
    for i in range(n):
        dx = w / 2 + (i - (n - 1) / 2) * 20
        svg.raw(f'<circle class="d{i}" cx="{dx}" cy="{ch+24}" r="4.5" fill="{A1}"/>')
    open(os.path.join(OUT, path), "w").write(svg.render(anim))


os.makedirs(OUT, exist_ok=True)
header("header.svg")
heading("h-interests.svg", "interests")
heading("h-pinned.svg", "pinned")
heading("h-more.svg", "more projects")
heading("h-activity.svg", "contributions")
interests("interests.svg", ["Physical AI", "Robotic Manipulation", "Humanoid Locomotion", "Imitation Learning",
                            "Vision-Language-Action Models", "Reinforcement Learning", "Sim-to-Real", "World Models"])

PINNED = [
    ("g1-blind-walking.svg", ("g1-blind-walking",
     "Blind walking policy for the Unitree G1 humanoid using only IMU and joint encoders, tested sim-to-sim in MuJoCo and PyBullet.",
     ["mjlab", "PPO", "ONNX"])),
    ("vla-bimanual.svg", ("vla-bimanual-stacking",
     "Two SO-101 arms stacking objects together with VLA policies trained on teleoperated demos.",
     ["LeRobot", "SmolVLA", "π0"])),
    ("td3-autonav.svg", ("TD3-AutoNav",
     "TD3 agent driving a TurtleBot3 through Gazebo mazes from LiDAR, generalising to unseen layouts.",
     ["ROS 2", "Gazebo", "SB3"])),
    ("cartesian-5dof.svg", ("cartesian-control-5dof",
     "Real-time Cartesian teleoperation of a custom 5-DOF arm through MoveIt Servo and ros2_control.",
     ["ROS 2", "MoveIt 2"])),
]
ph = max(card_height(p[1], 480) for _, p in PINNED)
for f, p in PINNED:
    pinned_card(f, p, 480, ph)

carousel("carousel.svg", [
    ("VizDoom", "Ongoing team project: an RL tester explores generated Doom levels with planted bugs, checked against a hidden answer key.",
     ["ViZDoom", "Gymnasium", "PPO"]),
    ("grayscale2rgb", "Colourises grayscale face images with a DDPM and a UNet conditioned on the grayscale input.",
     ["PyTorch", "DDPM", "UNet"]),
    ("stable-diffusion", "Stable Diffusion v1.5 rebuilt module by module in PyTorch: VAE, CLIP text encoder, UNet and sampler.",
     ["PyTorch", "CLIP", "VAE"]),
])
print("ok")
