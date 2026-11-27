# Builds the hero photomosaic: frames from our films, laid like hand-cut stones,
# together forming the Mozaik Film logo.  Run: python3 mosaic.py
import json
import math
import random

from PIL import Image, ImageDraw, ImageFilter

import _refs as R

rnd = random.Random(2009)
INK = (27, 27, 34)


def client_name(v):
    c = v['client']
    return (c[1] if isinstance(c, tuple) else c).split(' · ')[0]


def photo_pool(size):
    seen, pool = set(), []
    for v in R.VIDEOS:
        n = client_name(v)
        if n in seen:
            continue
        seen.add(n)
        im = Image.open(f'assets/work/{v["v"]}.jpg').convert('RGB')
        w, h = im.size
        # several square crops per film for variety
        for fx in (0.2, 0.5, 0.8):
            s = h
            x = int((w - s) * fx)
            t = im.crop((x, 0, x + s, s)).resize((size, size), Image.LANCZOS)
            avg = t.resize((1, 1), Image.BOX).getpixel((0, 0))
            pool.append((t, avg, v['v'], fx, n))
    return pool


def dist(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def mix(img, color, a):
    solid = Image.new('RGB', img.size, color)
    return Image.blend(img, solid, a)


def stone_mask(size, jit):
    m = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(m)
    j = lambda: rnd.uniform(0, jit)
    d.polygon([(j(), j()), (size - 1 - j(), j()), (size - 1 - j(), size - 1 - j()), (j(), size - 1 - j())], fill=255)
    return m


def build(logo, out, W, H, tile, logo_box, bg_photo=0.97):
    grout = 3 if tile > 20 else 2
    cols, rows = W // tile, H // tile
    W, H = cols * tile, rows * tile
    canvas = Image.new('RGB', (W, H), (18, 18, 23))
    lx, ly, lw, lh = logo_box
    lg = logo.resize((lw, lh), Image.LANCZOS)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer.paste(lg, (lx, ly), lg)
    small = layer.resize((cols, rows), Image.BOX)
    inner = tile - grout
    pool = photo_pool(inner + 6)
    grid = []
    for r in range(rows):
        for c in range(cols):
            pr, pg, pb, pa = small.getpixel((c, r))
            x, y = c * tile, r * tile
            if pa > 100:
                target = (pr * 255 // max(pa, 1), pg * 255 // max(pa, 1), pb * 255 // max(pa, 1))
                target = tuple(min(255, v) for v in target)
                white = min(target) > 200
                cands = sorted(range(len(pool)), key=lambda i: dist(pool[i][1], target))[:6]
                pi = rnd.choice(cands); ph = pool[pi][0]; grid.append(pi)
                img = mix(ph, target, 0.8 if white else 0.5)
            else:
                if rnd.random() < bg_photo:
                    pi = rnd.randrange(len(pool)); ph = pool[pi][0]; grid.append(pi)
                    img = mix(ph, INK, rnd.uniform(.42, .56))
                else:
                    grid.append(-1)
                    v = rnd.randint(-4, 10)
                    img = Image.new('RGB', (inner + 6, inner + 6), (INK[0] + v, INK[1] + v, INK[2] + v + 3))
            # light on the stone: soft highlight top-left, shade bottom-right
            g = Image.linear_gradient('L').rotate(45, expand=False).resize(img.size)
            img = Image.composite(mix(img, (255, 255, 255), .10), mix(img, (0, 0, 0), .16), g.point(lambda v: 255 - v))
            ang = rnd.uniform(-5, 5)
            img = img.rotate(ang, resample=Image.BICUBIC, expand=False, fillcolor=(18, 18, 23))
            img = img.crop((3, 3, 3 + inner, 3 + inner))
            m = stone_mask(inner, inner * 0.09)
            dx, dy = rnd.randint(-1, 1), rnd.randint(-1, 1)
            canvas.paste(img, (x + grout // 2 + dx, y + grout // 2 + dy), m)
    canvas.save(out, quality=84, optimize=True, progressive=True)
    print(out, canvas.size)
    used = sorted(set(i for i in grid if i >= 0))
    remap = {i: k for k, i in enumerate(used)}
    data = {'cols': cols, 'rows': rows,
            'pool': [[pool[i][2], pool[i][3], pool[i][4]] for i in used],
            'grid': ','.join('' if i < 0 else format(remap[i], 'x') for i in grid)}
    json.dump(data, open(out.replace('.jpg', '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))


logo = Image.open('assets/img/logo_beyaz.png').convert('RGBA')
# wide version: whole logo across the page
W, H, T = 2880, 900, 17
lw = 2320
lh = int(logo.height * lw / logo.width)
build(logo, 'assets/img/mozaik-hero.jpg', W, H, T, ((W - lw) // 2, (H - lh) // 2, lw, lh))
# phone version: the camera + M mark only
icon = logo.crop((0, 0, 110, 151))
S, T2 = 1080, 20
ih = 860
iw = int(icon.width * ih / icon.height)
build(icon, 'assets/img/mozaik-hero-m.jpg', S, S, T2, ((S - iw) // 2, (S - ih) // 2, iw, ih))
