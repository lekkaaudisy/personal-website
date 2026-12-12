import sys
from collections import deque
from PIL import Image, ImageEnhance, ImageFilter

src, out, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = Image.open(src).convert('RGB')
im = im.crop((40, 110, 1160, 1230))            # head + shoulders, square
im = ImageEnhance.Contrast(im).enhance(1.15)
im = ImageEnhance.Color(im).enhance(1.25)
small = im.resize((N, N), Image.BOX)
px = small.load()

def is_bg(c):
    r, g, b = c
    lum = (r + g + b) / 3
    return max(c) - min(c) < 24 and 85 < lum < 205

# flood fill background from the border
bg = [[False]*N for _ in range(N)]
q = deque()
for i in range(N):
    for (x, y) in ((i, 0), (0, i), (N-1, i)):
        if is_bg(px[x, y]) and not bg[y][x]:
            bg[y][x] = True; q.append((x, y))
while q:
    x, y = q.popleft()
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        nx, ny = x+dx, y+dy
        if 0 <= nx < N and 0 <= ny < N and not bg[ny][nx] and is_bg(px[nx, ny]):
            bg[ny][nx] = True; q.append((nx, ny))

# posterize foreground to a small palette
q_img = small.quantize(colors=int(sys.argv[4]) if len(sys.argv) > 4 else 14, method=Image.Quantize.MEDIANCUT).convert('RGB')
qp = q_img.load()
outi = Image.new('RGBA', (N, N), (0, 0, 0, 0))
op = outi.load()
for y in range(N):
    for x in range(N):
        if not bg[y][x]:
            r, g, b = qp[x, y]
            op[x, y] = (r, g, b, 255)
# 1px dark outline around the silhouette
outline = (7, 5, 15, 255)
edge = []
for y in range(N):
    for x in range(N):
        if op[x, y][3] == 0:
            for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                nx, ny = x+dx, y+dy
                if 0 <= nx < N and 0 <= ny < N and op[nx, ny][3] == 255 and op[nx, ny] != outline:
                    edge.append((x, y)); break
for x, y in edge:
    op[x, y] = outline
outi.resize((N*8, N*8), Image.NEAREST).save(out)
print('ok', out)
