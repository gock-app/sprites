# Draws by code what the scenes are decorated with: python decor.py, and the sheet is in decor/decor.png, with
# its rows told in what it prints. What shines is in LIGHTS, and is dark by day; see feasts.json of each scene.
import json, math, os
from PIL import Image

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hexes = lambda text: [tuple(int(c[i:i+2], 16) for i in (0, 2, 4)) for c in text.split()]
SKIN = hexes('2e0e08 481708 6b2409 8f340b b3480e d2601a ea7f2a f8a046 ffc272')
STEM = hexes('1d2410 2f3a18 475522 63742f 829242 a6b25e')
SNOW = hexes('4f689c 6b86b8 88a4cf a6c0e2 c2d6ef dbe7f6 eef3f8 fdfaf0')
PINE = hexes('0d2418 143622 1d4a2e 2a623b 3d7d4a 5a9a5c')
WOOD = hexes('2a1a12 45291a 644028 875a38 a8784e')
RED = hexes('4a0f14 74161b a02323 c93a30 e65a44 f58a6c')
COAL = hexes('0e0e16 1b1c28 2c2e3e 44475a 666a80')
CARROT = hexes('8a3a10 b9541a e27a2a f9a24a')
WOOL = hexes('12324a 1b4c68 286a88 3c8cab 66b0c8')
GOLD = hexes('a86a14 d6962a f2c24a ffe484 fff6cc')
LIGHTS = hexes('ff8c28 ffb53e ffd75e fff2b4') + GOLD[2:]
shade = lambda ramp, v: ramp[min(len(ramp) - 1, max(0, int(v * len(ramp))))]


class Plate:
    def __init__(s, w, h): s.w, s.h, s.px = w, h, {}
    def put(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h: s.px[x, y] = c
    def ball(s, cx, cy, rx, ry, ramp, base=.16, tall=2.0, light=(-.52, -.66, .54)):
        """A round thing with the light from above, at the left."""
        for y in range(s.h):
            for x in range(s.w):
                u, v = (x + .5 - cx) / rx, (y + .5 - cy) / ry; d = abs(u) ** tall + abs(v) ** tall
                if d > 1: continue
                z = math.sqrt(max(0, 1 - min(1, u * u + v * v)))
                s.put(x, y, shade(ramp, base + .8 * max(0, u * light[0] + v * light[1] + z * light[2])))


def pumpkin(w, h, face, lean=1):
    """Ribs from the sides to the middle, each over the last, and a face cut in it that shows the candle."""
    top = max(3, round(h * .2)); p = Plate(w, h + top); cx, cy = w / 2, top + h / 2
    n = 4 if w > 20 else 3
    for i in range(n, -1, -1):
        for side in ((-1, 1) if i else (0,)):
            off = side * math.sin(i / (n + .55) * math.pi / 2); rx = w * (.2 + .04 * (n - i) / n) * (1.06 if w > 20 else 1.14)
            x0 = cx + off * (w / 2 - rx); ry = h / 2 * (1 - .13 * off * off)
            for y in range(p.h):
                for x in range(w):
                    u, v = (x + .5 - x0) / rx, (y + .5 - cy - .02 * h * (1 - abs(off))) / ry
                    if u * u + abs(v) ** 2.5 > 1: continue
                    z = math.sqrt(max(0, 1 - min(1, u * u + v * v))); edge = abs(u) ** 3
                    lit_ = .36 + .62 * max(0, -.42 * (u * .6 + off * .75) - .62 * v + .6 * z) - .2 * edge - .08 * max(0, v)
                    p.put(x, y, shade(SKIN, lit_))
    thick = max(1, round(w / 13))
    for j in range(top + 2):                # the stem, which bends
        k = j / (top + 1); x0 = cx - .5 + lean * (1 - k) ** 2 * w * .09 - thick / 2; grow = round(k * thick * .9)
        for x in range(-grow, thick + 1 + grow): p.put(round(x0 + x), j, shade(STEM, .85 - .6 * (x + grow) / (thick + 1 + 2 * grow) - .15 * k))
    gap = (w - len(face[0])) // 2; down = top + round(h * (.3 if w > 20 else .34))
    hole = {(x + gap, y + down) for y, r in enumerate(face) for x, c in enumerate(r) if c == '#'}
    mid = (cx, down + len(face) * .72)
    for x, y in hole:
        if (x, y) not in p.px: continue
        cut = (x, y - 1) not in hole or (x - 1, y) not in hole      # how thick the skin is
        far = math.hypot(x + .5 - mid[0], (y + .5 - mid[1]) * 1.2) / (w * .36)
        p.put(x, y, LIGHTS[0] if cut and w > 20 else LIGHTS[3] if far < .42 else LIGHTS[2] if far < .85 else LIGHTS[1])
    for x, y in hole:                       # and the edge that the light of the day falls on
        if w > 20 and (x, y + 1) not in hole and (x, y + 1) in p.px: p.put(x, y + 1, SKIN[7])
    return p


BIG = (
    ['....##............##....', '...####..........####...', '..######........######..', '.########......########.', '.#########....#########.', '........................',
     '...........##...........', '..........####..........', '........................', '##....................##', '####..####....####..####', '.######################.',
     '..####################..', '...#####..####..#####...', '.....###..####..###.....', '........................'],
    ['.######..........######.', '########........########', '########........########', '.######..........######.', '...##..............##...', '...........##...........',
     '..........####..........', '........................', '........########........', '......############......', '.....##############.....', '.....##############.....',
     '.....##############.....', '......############......', '........########........', '........................'],
    ['##....................##', '#####..............#####', '.#######........#######.', '..########....########..', '....#####......#####....', '......................  ',
     '.........##..##.........', '........................', '.##..................##.', '.####..............####.', '..####.##.####.##.####..', '...##################...',
     '....################....', '......##.####.##........', '.........####...........', '........................'],
)
SMALL = (
    ['.##...##.', '###...###', '....#....', '.........', '#.##.##.#', '.#######.', '..##.##..'],
    ['##.....##', '.##...##.', '.........', '.#.....#.', '.##.#.##.', '..#####..', '.........'],
    ['.##...##.', '.##...##.', '.........', '..#####..', '.#######.', '..#####..', '.........'],
)


def star():
    p = Plate(9, 9)
    for y in range(9):
        for x in range(9):
            u, v = x - 4, y - 4.4; a, r = math.atan2(u, -v), math.hypot(u, v)
            k = abs((a / (2 * math.pi) * 5 + 20) % 1 - .5) * 2        # 0 between two points and 1 on one of them
            if r <= 1.75 + 3 * k ** 1.6: p.put(x, y, GOLD[4] if r < 1.2 else GOLD[3] if (u + v) < 0 else GOLD[2])
    return p


def wreath():
    p = Plate(13, 14)
    for y in range(14):
        for x in range(13):
            u, v = x - 6, y - 6; r = math.hypot(u, v)
            if 3.1 <= r <= 6.2: p.put(x, y, shade(PINE, .55 - .05 * (u + v) + .3 * math.sin(x * 2.3 + y * 1.7) * math.cos(x * 1.1 - y * 2.9) - .12 * abs(r - 4.6)))
    for a in (-2.5, -1.3, -.2, .75, 2.4): p.put(round(6 + 4.6 * math.cos(a)), round(6 + 4.6 * math.sin(a)), RED[4])
    for x, y, c in ((4, 10, 3), (5, 10, 4), (5, 11, 2), (4, 11, 4), (3, 10, 4), (3, 11, 3), (8, 10, 3), (7, 10, 3), (7, 11, 2), (8, 11, 3), (9, 10, 2), (9, 11, 1), (6, 10, 5), (6, 11, 3), (5, 12, 3), (4, 13, 2), (7, 12, 2), (8, 13, 1)):
        p.put(x, y, RED[c])
    return p


def snowman(hat):
    p = Plate(25, 31)
    for line in (((6, 17), (4, 16), (1, 13), (1, 11)), ((2, 14), (0, 14)), ((18, 17), (21, 15), (23, 13), (24, 13)), ((22, 14), (22, 11))):   # twigs
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0))
            for i in range(n + 1): p.put(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), WOOD[3 if i % 3 else 2])
    p.ball(12.5, 24.8, 7.2, 6.2, SNOW, .2); p.ball(12.5, 16.8, 5.2, 4.8, SNOW, .24); p.ball(12.5, 10.2, 4.2, 4, SNOW, .26)
    for x in range(8, 17):                  # the shadow of each on that under it
        if (x, 21) in p.px: p.put(x, 21, SNOW[max(0, SNOW.index(p.px[x, 21]) - 2)])
    p.put(10, 9, COAL[0]); p.put(14, 9, COAL[0])
    for x, c in ((12, 1), (11, 2), (10, 3), (9, 2)): p.put(x, 11, CARROT[c])
    p.put(12, 12, CARROT[0]); p.put(11, 12, CARROT[1])
    for y in (17, 19, 24): p.put(12, y, COAL[0])
    scarf = RED if hat == 'top' else WOOL
    for x in range(8, 17):
        for j in (0, 1): p.put(x, 13 + j, shade(scarf, .86 - .06 * (x - 8) - .16 * j + (.14 if x % 4 == 0 else 0)))
    for j in range(6):
        for x in (0, 1): p.put(14 + x, 15 + j, shade(scarf, .6 - .12 * x + (.2 if (j // 2) % 2 else 0)))
    if hat == 'top':
        for x in range(7, 18): p.put(x, 6, shade(COAL, .8 - .055 * (x - 7)))
        for y in range(0, 6):
            for x in range(9, 16): p.put(x, y, shade(COAL, .86 - .1 * (x - 9) + (.15 if y == 0 else 0)) if y < 4 else shade(RED, .92 - .1 * (x - 9) - .1 * (y - 4)))
        for x, c in ((9, 5), (10, 7), (11, 6)): p.put(x, 6, SNOW[c])
    else:
        for y in range(2, 6):
            h = 4.4 * math.sqrt(1 - ((6 - y) / 5) ** 2)
            for x in range(25):
                if abs(x + .5 - 12.5) <= h: p.put(x, y, shade(WOOL, .8 - .07 * (x - 8) + (.16 if (x + y) % 3 == 0 else 0)))
        for x in range(8, 17):
            for y in (6, 7): p.put(x, y, shade(WOOL, 1 - .06 * (x - 8) - .16 * (x % 2) - .1 * (y - 6)))
        p.ball(12.5, 1.4, 1.9, 1.8, SNOW, .34)
    return p


def rows():
    return [('pumpkin', [pumpkin(13, 10, f, (1, -1, 1)[i]) for i, f in enumerate(SMALL)]), ('great-pumpkin', [pumpkin(38, 30, f, (1, -1, 1)[i]) for i, f in enumerate(BIG)]),
            ('snowman', [snowman('top'), snowman('wool')]), ('wreath', [wreath()]), ('star', [star()])]


if __name__ == '__main__':
    all_ = rows(); wide = max(len(ps) * (ps[0].w + 1) - 1 for _, ps in all_); tall = sum(ps[0].h + 1 for _, ps in all_) - 1
    pic, top, said = Image.new('RGBA', (wide, tall)), 0, []
    for name, ps in all_:
        for i, p in enumerate(ps):
            for (x, y), c in p.px.items(): pic.putpixel((i * (p.w + 1) + x, top + y), c + (255,))
        said.append({'name': name, 'size': [ps[0].w, ps[0].h], 'poses': len(ps)}); top += ps[0].h + 1
    os.makedirs(os.path.join(HOME, 'decor'), exist_ok=True); pic.save(os.path.join(HOME, 'decor', 'decor.png'), optimize=True)
    used = set().union(*(p.px.values() for _, ps in all_ for p in ps))
    print(json.dumps({'sheet': said, 'lights': ['#%02x%02x%02x' % c for c in LIGHTS if c in used]}))
