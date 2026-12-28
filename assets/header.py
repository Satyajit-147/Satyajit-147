"""Generate the profile header (light and dark variants) with an embedded Lato subset.

Usage: python3 header.py <out_dir>
"""
import base64, io, math, os, sys
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools import subset

OUT = sys.argv[1]
FD = "/usr/share/fonts/truetype/lato/"
FONTS = {"bold": FD + "Lato-Bold.ttf", "reg": FD + "Lato-Regular.ttf"}

NAME = "Satyajit S"
SUB = "Robot learning and physical AI"
TAG = "Learns from demos. Trains in sim. Tests on real arms."

THEMES = {
    "dark": {"ink": "#f0f6fc", "sub": "#9198a1", "tag": "#9198a1", "line": "#f0f6fc", "soft": "#6e7681"},
    "light": {"ink": "#1f2328", "sub": "#59636e", "tag": "#59636e", "line": "#1f2328", "soft": "#8c959f"},
}


def font_face(name, path, text):
    opts = subset.Options()
    opts.flavor = "woff2"
    f = TTFont(path)
    s = subset.Subsetter(opts)
    s.populate(text=text)
    s.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    return f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{base64.b64encode(buf.getvalue()).decode()}) format('woff2');}}"


# arm geometry in the drawing's own coordinates: shoulder, elbow and wrist of the drawn (rest) pose
SH, EL, WR = (88, 150), (146, 60), (222, 88)
L1, L2 = math.dist(SH, EL), math.dist(EL, WR)
T1_0 = math.degrees(math.atan2(EL[1] - SH[1], EL[0] - SH[0]))
T2_0 = math.degrees(math.atan2(WR[1] - EL[1], WR[0] - EL[0]))
A_X, B_X, UP_Y, DOWN_Y = 196, 262, 100, 152  # cube A, drop zone B, wrist heights
GRIP_DROP = 35  # wrist to cube centre while held


def ik(x, y):
    """Absolute link angles (degrees, y down) placing the wrist at (x, y), elbow up."""
    dx, dy = x - SH[0], y - SH[1]
    d = math.hypot(dx, dy)
    b = math.acos(max(-1, min(1, (d * d - L1 * L1 - L2 * L2) / (2 * L1 * L2))))
    t1 = math.atan2(dy, dx) - math.atan2(L2 * math.sin(b), L1 + L2 * math.cos(b))
    return math.degrees(t1), math.degrees(t1 + b)


def fk(t1, t2):
    e = (SH[0] + L1 * math.cos(math.radians(t1)), SH[1] + L1 * math.sin(math.radians(t1)))
    return e[0] + L2 * math.cos(math.radians(t2)), e[1] + L2 * math.sin(math.radians(t2))


def timeline():
    """Pick the cube at A, carry it to B, put it down, go home; the cube fades out and respawns at A."""
    # (duration, wrist target, gripper closed, cube held, cube opacity at segment end)
    segs = [(0.6, (A_X, UP_Y), 0, 0, 1), (0.9, (A_X, DOWN_Y), 0, 0, 1), (0.4, (A_X, DOWN_Y), 1, 0, 1),
            (0.8, (A_X, UP_Y), 1, 1, 1), (1.4, (B_X, UP_Y), 1, 1, 1), (0.8, (B_X, DOWN_Y), 1, 1, 1),
            (0.4, (B_X, DOWN_Y), 0, 0, 1), (0.7, (B_X, UP_Y), 0, 0, 1), (1.4, (A_X, UP_Y), 0, 0, 0)]
    pose, grip, cube, alpha = ik(A_X, UP_Y), 0.0, (A_X, DOWN_Y + GRIP_DROP), 0.0
    t, frames = 0.0, [(0.0, pose, grip, cube, alpha)]
    for dur, tgt, g1, held, a1 in segs:
        p0, p1, g0, a0 = pose, ik(*tgt), grip, alpha
        for k in range(1, 9):
            u = k / 8
            e = u * u * (3 - 2 * u)  # smoothstep
            p = (p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e)
            if held:
                w = fk(*p)
                cube = (w[0], w[1] + GRIP_DROP)
            frames.append((t + dur * u, p, g0 + (g1 - g0) * e, cube, a0 + (a1 - a0) * e))
        t += dur
        pose, grip, alpha = p1, float(g1), float(a1)
    return t, frames


def anim(kind, values, times, dur):
    kt = ";".join(f"{x / dur:.4f}" for x in times)
    if kind == "opacity":
        return f'<animate attributeName="opacity" values="{";".join(values)}" keyTimes="{kt}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
    return (f'<animateTransform attributeName="transform" type="{kind}" values="{";".join(values)}" keyTimes="{kt}" '
            f'dur="{dur:.2f}s" repeatCount="indefinite"/>')


def arm(c):
    """Line drawing of a robot arm doing a pick-and-place loop, gripper kept vertical."""
    st = f'fill="none" stroke="{c["line"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"'
    soft = f'fill="none" stroke="{c["soft"]}" stroke-width="2" stroke-linecap="round"'
    dur, fr = timeline()
    ts = [f[0] for f in fr]
    sh = [f"{p[0] - T1_0:.2f} {SH[0]} {SH[1]}" for _, p, *_ in fr]
    el = [f"{(p[1] - T2_0) - (p[0] - T1_0):.2f} {EL[0]} {EL[1]}" for _, p, *_ in fr]
    wr = [f"{-(p[1] - T2_0):.2f} {WR[0]} {WR[1]}" for _, p, *_ in fr]
    fl = [f"{3.5 * g:.2f} 0" for _, _, g, *_ in fr]
    fr_ = [f"{-3.5 * g:.2f} 0" for _, _, g, *_ in fr]
    cb = [f"{cx - A_X:.2f} {cy - (DOWN_Y + GRIP_DROP):.2f}" for *_, (cx, cy), _ in fr]
    op = [f"{a:.2f}" for *_, a in fr]
    cy0 = DOWN_Y + GRIP_DROP
    return f'''<g transform="translate(36 28)">
<path d="M0 196H300" {st}/>
<path d="M20 208H120M150 208H200M228 208H280" {soft}/>
<path d="M58 196V176H118V196" {st}/>
<path d="M70 176V160H106V176" {st}/>
<rect x="{B_X - 9}" y="178" width="18" height="18" rx="2" fill="none" stroke="{c["soft"]}" stroke-width="1.5" stroke-dasharray="3 3"/>
<g>{anim("translate", cb, ts, dur)}{anim("opacity", op, ts, dur)}
  <rect x="{A_X - 9}" y="{cy0 - 9}" width="18" height="18" rx="2" {st}/>
</g>
<g>{anim("rotate", sh, ts, dur)}
  <path d="M95 142L150 70M81 143L136 61" {st}/>
  <g>{anim("rotate", el, ts, dur)}
    <circle cx="146" cy="60" r="11" {st}/>
    <path d="M156 55L218 78M153 68L213 90" {st}/>
    <g>{anim("rotate", wr, ts, dur)}
      <circle cx="222" cy="88" r="8" {st}/>
      <path d="M222 96V110M206 110H238" {st}/>
      <path d="M208 110V126" {st}>{anim("translate", fl, ts, dur)}</path>
      <path d="M236 110V126" {st}>{anim("translate", fr_, ts, dur)}</path>
    </g>
  </g>
</g>
<circle cx="88" cy="150" r="10" {st}/>
</g>'''


def header(theme):
    c = THEMES[theme]
    css = font_face("hb", FONTS["bold"], NAME) + font_face("hr", FONTS["reg"], SUB + TAG)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" viewBox="0 0 960 260">
<style>{css}</style>
<path d="M392 70V210" stroke="{c["soft"]}" stroke-width="1"/>
<text x="428" y="124" font-family="hb" font-size="54" fill="{c["ink"]}">{escape(NAME)}</text>
<text x="430" y="164" font-family="hr" font-size="20" fill="{c["sub"]}">{escape(SUB)}</text>
<text x="430" y="196" font-family="hr" font-size="14" fill="{c["tag"]}">{escape(TAG)}</text>
{arm(c)}
</svg>'''
    open(os.path.join(OUT, f"banner-{theme}.svg"), "w").write(svg)


os.makedirs(OUT, exist_ok=True)
for t in THEMES:
    header(t)
print("ok")
