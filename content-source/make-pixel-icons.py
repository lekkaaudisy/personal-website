# Draws the pixel-art "LA" icon on a 16x16 grid and writes:
#   public/favicon.svg          (crisp at any size)
#   public/apple-touch-icon.png (180x180, full bleed; iOS rounds the corners)
# Run from the project root: python content-source/make-pixel-icons.py
from PIL import Image

N = 16
BG, LIME, PINK = '#281f6b', '#c6ff3a', '#ff4fae'

def rect(x0, x1, y0, y1):
    return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}

letters = (
    rect(2, 3, 3, 12) | rect(2, 6, 11, 12)            # L
    | rect(9, 12, 3, 4) | rect(8, 9, 5, 12)           # A: top, left leg
    | rect(12, 13, 5, 12) | rect(10, 11, 8, 9)        # A: right leg, bar
)
shadow = {(x + 1, y + 1) for x, y in letters} - letters

def svg():
    # Tile with one-pixel notched corners, then only the shadow and letter pixels.
    tile = f'M1 0H{N-1}V1H{N}V{N-1}H{N-1}V{N}H1V{N-1}H0V1H1Z'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" shape-rendering="crispEdges">',
           f'<path fill="{BG}" d="{tile}"/>']
    for color, cells in ((PINK, shadow), (LIME, letters)):
        d = ''.join(f'M{x} {y}h1v1h-1z' for x, y in sorted(cells))
        out.append(f'<path fill="{color}" d="{d}"/>')
    out.append('</svg>')
    return ''.join(out)

open('public/favicon.svg', 'w', encoding='utf-8').write(svg())

S, cell = 180, 10                       # 16 cells x 10px = 160, centred on 180
im = Image.new('RGB', (S, S), BG)
off = (S - N * cell) // 2
for (x, y) in shadow | letters:
    c = LIME if (x, y) in letters else PINK
    im.paste(c, (off + x * cell, off + y * cell, off + (x + 1) * cell, off + (y + 1) * cell))
im.save('public/apple-touch-icon.png', optimize=True)
print('ok')
