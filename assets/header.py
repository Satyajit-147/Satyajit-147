"""Generate the profile header (light and dark variants) with an embedded Lato subset.

Usage: python3 header.py <out_dir>
"""
import base64, io, os, sys
from xml.sax.saxutils import escape
from fontTools.ttLib import TTFont
from fontTools import subset

OUT = sys.argv[1]
FD = "/usr/share/fonts/truetype/lato/"
FONTS = {"bold": FD + "Lato-Bold.ttf", "reg": FD + "Lato-Regular.ttf"}

NAME = "Satyajit S"
SUB = "Robotics and robot learning. Chennai, India."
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


def rot(values, cx, cy, dur=6):
    """Looping, eased rotation about (cx, cy); values are degrees."""
    vals = ";".join(f"{v} {cx} {cy}" for v in values)
    splines = ";".join(["0.45 0 0.55 1"] * (len(values) - 1))
    return (f'<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" '
            f'repeatCount="indefinite" calcMode="spline" keySplines="{splines}"/>')


def slide(values, dur=6):
    vals = ";".join(f"{v} 0" for v in values)
    return f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}s" repeatCount="indefinite"/>'


def arm(c):
    """Line drawing of a robot arm that slowly reaches between two cubes, gripper kept vertical."""
    st = f'fill="none" stroke="{c["line"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"'
    soft = f'fill="none" stroke="{c["soft"]}" stroke-width="2" stroke-linecap="round"'
    sh, el = (0, 9, 0, -7, 0), (0, -14, 0, 10, 0)
    wr = tuple(-(a + b) for a, b in zip(sh, el))
    return f'''<g transform="translate(600 28)">
<path d="M0 196H300" {st}/>
<path d="M20 208H120M150 208H200M228 208H280" {soft}/>
<path d="M58 196V176H118V196" {st}/>
<path d="M70 176V160H106V176" {st}/>
<path d="M150 120A110 110 0 0 1 262 120" fill="none" stroke="{c["soft"]}" stroke-width="1.5" stroke-dasharray="2 6" stroke-linecap="round"/>
<g>{rot(sh, 88, 150)}
  <path d="M95 142L150 70M81 143L136 61" {st}/>
  <g>{rot(el, 146, 60)}
    <circle cx="146" cy="60" r="11" {st}/>
    <path d="M156 55L218 78M153 68L213 90" {st}/>
    <g>{rot(wr, 222, 88)}
      <circle cx="222" cy="88" r="8" {st}/>
      <path d="M222 96V110M210 110H234" {st}/>
      <path d="M212 110V126" {st}>{slide((0, 0, 3, 0, 0))}</path>
      <path d="M232 110V126" {st}>{slide((0, 0, -3, 0, 0))}</path>
    </g>
  </g>
</g>
<circle cx="88" cy="150" r="10" {st}/>
<rect x="206" y="166" width="30" height="30" rx="2" {st}/>
<rect x="250" y="176" width="20" height="20" rx="2" {soft}/>
</g>'''


def header(theme):
    c = THEMES[theme]
    css = font_face("hb", FONTS["bold"], NAME) + font_face("hr", FONTS["reg"], SUB + TAG)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" viewBox="0 0 960 260">
<style>{css}</style>
<text x="44" y="130" font-family="hb" font-size="54" fill="{c["ink"]}">{escape(NAME)}</text>
<text x="46" y="172" font-family="hr" font-size="20" fill="{c["sub"]}">{escape(SUB)}</text>
<text x="46" y="204" font-family="hr" font-size="14" fill="{c["tag"]}">{escape(TAG)}</text>
{arm(c)}
</svg>'''
    open(os.path.join(OUT, f"header-{theme}.svg"), "w").write(svg)


os.makedirs(OUT, exist_ok=True)
for t in THEMES:
    header(t)
print("ok")
