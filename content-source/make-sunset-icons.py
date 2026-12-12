"""Sunset favicon for the open-world home page: a striped setting sun over the sea,
with a palm silhouette, on a rounded tile. Writes public/favicon.svg and public/apple-touch-icon.png.
Run from the project root: python content-source/make-sunset-icons.py"""
from PIL import Image, ImageDraw

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3a1a6e"/><stop offset=".55" stop-color="#e0457f"/><stop offset="1" stop-color="#ffb36b"/>
    </linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff1b0"/><stop offset="1" stop-color="#ff6f6f"/>
    </linearGradient>
    <clipPath id="tile"><rect width="64" height="64" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#tile)">
    <rect width="64" height="64" fill="url(#sky)"/>
    <circle cx="36" cy="38" r="17" fill="url(#sun)"/>
    <g fill="#e0457f"><rect x="16" y="39" width="40" height="2.5"/><rect x="16" y="44.5" width="40" height="3"/><rect x="16" y="50" width="40" height="3.5"/></g>
    <rect y="46" width="64" height="18" fill="#2a1050"/>
    <g fill="#ffe1a0" opacity=".85"><rect x="28" y="49" width="16" height="2" rx="1"/><rect x="31" y="54" width="10" height="2" rx="1"/><rect x="33" y="59" width="6" height="2" rx="1"/></g>
    <g fill="#1a0a2c">
      <path d="M13 64 Q10 44 17 25 L20 26 Q14 44 17 64 Z"/>
      <path d="M18 24 Q8 18 1 25 Q9 21 18 26 Z"/>
      <path d="M18 24 Q12 12 4 12 Q13 15 18 25 Z"/>
      <path d="M18 24 Q22 11 31 10 Q22 16 19 25 Z"/>
      <path d="M18 24 Q29 17 36 23 Q27 20 19 26 Z"/>
      <path d="M18 25 Q26 26 29 35 Q24 28 18 26 Z"/>
    </g>
  </g>
</svg>
"""
open('public/favicon.svg', 'w', encoding='utf-8').write(SVG)
print('wrote public/favicon.svg', len(SVG), 'bytes')

# Apple touch icon: the same picture drawn with PIL at 4x, then scaled down (no rounded corners: iOS rounds it).
S = 720
k = S / 64
im = Image.new('RGB', (S, S))
d = ImageDraw.Draw(im)
def lerp(a, b, t): return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
stops = [(0, (0x3a, 0x1a, 0x6e)), (.55, (0xe0, 0x45, 0x7f)), (1, (0xff, 0xb3, 0x6b))]
for y in range(S):
    t = y / S
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        if t0 <= t <= t1:
            d.line([(0, y), (S, y)], fill=lerp(c0, c1, (t - t0) / (t1 - t0)))
sun = Image.new('RGB', (S, S))
sd = ImageDraw.Draw(sun)
for y in range(S):
    sd.line([(0, y), (S, y)], fill=lerp((0xff, 0xf1, 0xb0), (0xff, 0x6f, 0x6f), max(0, min(1, (y / k - 21) / 34))))
mask = Image.new('L', (S, S), 0)
ImageDraw.Draw(mask).ellipse([(36 - 17) * k, (38 - 17) * k, (36 + 17) * k, (38 + 17) * k], fill=255)
im.paste(sun, (0, 0), mask)
for y0, h in [(39, 2.5), (44.5, 3), (50, 3.5)]:
    d.rectangle([16 * k, y0 * k, 56 * k, (y0 + h) * k], fill=(0xe0, 0x45, 0x7f))
d.rectangle([0, 46 * k, S, S], fill=(0x2a, 0x10, 0x50))
for x, y, w in [(28, 49, 16), (31, 54, 10), (33, 59, 6)]:
    d.rounded_rectangle([x * k, y * k, (x + w) * k, (y + 2) * k], radius=k, fill=(0xf0, 0xcf, 0x98))
def quad(p0, c, p1, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]) for t in [i / n for i in range(n + 1)]]
palm = (0x1a, 0x0a, 0x2c)
shapes = [
    quad((13, 64), (10, 44), (17, 25)) + [(20, 26)] + quad((20, 26), (14, 44), (17, 64)),
    quad((18, 24), (8, 18), (1, 25)) + quad((1, 25), (9, 21), (18, 26)),
    quad((18, 24), (12, 12), (4, 12)) + quad((4, 12), (13, 15), (18, 25)),
    quad((18, 24), (22, 11), (31, 10)) + quad((31, 10), (22, 16), (19, 25)),
    quad((18, 24), (29, 17), (36, 23)) + quad((36, 23), (27, 20), (19, 26)),
    quad((18, 25), (26, 26), (29, 35)) + quad((29, 35), (24, 28), (18, 26)),
]
for pts in shapes:
    d.polygon([(x * k, y * k) for x, y in pts], fill=palm)
im.resize((180, 180), Image.LANCZOS).save('public/apple-touch-icon.png', optimize=True)
print('wrote public/apple-touch-icon.png')
