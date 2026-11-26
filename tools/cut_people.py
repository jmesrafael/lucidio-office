# Cut the Google Flow people sheet into transparent sprites.
# Usage: python tools/cut_people.py assets/art/people.jpg out_dir
import sys, json
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); W, H = im.size; px = im.load()
def is_bg(r, g, b): return min(r, b) - g > 90 and r > 140 and b > 140
mask = [[not is_bg(*px[x, y]) for x in range(W)] for y in range(H)]
# connected components (4-neighbour) on a 2x downsampled grid for speed
seen = [[False]*W for _ in range(H)]; blobs = []
for y0 in range(0, H, 2):
    for x0 in range(0, W, 2):
        if mask[y0][x0] and not seen[y0][x0]:
            st = [(x0, y0)]; seen[y0][x0] = True; xs=[x0]; ys=[y0]; n=0
            while st:
                x, y = st.pop(); n += 1
                for dx, dy in ((2,0),(-2,0),(0,2),(0,-2)):
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < W and 0 <= ny < H and mask[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True; st.append((nx, ny)); xs.append(nx); ys.append(ny)
            if n > 400: blobs.append([min(xs), min(ys), max(xs)+2, max(ys)+2])
# group into rows by vertical centre
blobs.sort(key=lambda b: (b[1]+b[3])/2); rows = []
for b in blobs:
    cy = (b[1]+b[3])/2
    if rows and abs(cy - rows[-1][0]) < 150: rows[-1][1].append(b)
    else: rows.append([cy, [b]])
meta = []
for ri, (_, bs) in enumerate(rows):
    for ci, (x0, y0, x1, y1) in enumerate(sorted(bs)):
        crop = im.crop((x0-2, y0-2, x1+2, y1+2)).convert('RGBA'); p = crop.load()
        for yy in range(crop.size[1]):
            for xx in range(crop.size[0]):
                r, g, b, a = p[xx, yy]; m = min(r, b) - g
                if m > 90 and r > 140 and b > 140: p[xx, yy] = (0, 0, 0, 0)
                elif m > 35 and r > 110 and b > 110: p[xx, yy] = (min(r, g+40), g, min(b, g+40), 255)  # de-fringe pink edge
        name = f'r{ri+1}c{ci+1}'; crop.save(f'{out}/{name}.png'); meta.append({'name': name, 'w': crop.size[0], 'h': crop.size[1]})
json.dump(meta, open(f'{out}/meta.json', 'w'))
# contact sheet with labels
cs = Image.new('RGBA', (W, H), (60, 60, 70, 255)); d = ImageDraw.Draw(cs)
for ri, (_, bs) in enumerate(rows):
    for ci, (x0, y0, x1, y1) in enumerate(sorted(bs)):
        cs.alpha_composite(Image.open(f'{out}/r{ri+1}c{ci+1}.png'), (x0-2, y0-2)); d.text((x0, y0-14), f'r{ri+1}c{ci+1}', fill=(255,255,0,255))
cs.convert('RGB').resize((W//2, H//2)).save(f'{out}/_contact.png')
print(len(blobs), 'blobs;', [len(r[1]) for r in rows], 'per row')
