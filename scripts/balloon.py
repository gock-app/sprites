# Draws the hot-air balloons by code, with no drawing behind them: the cloth in puffed gores, the ropes, the
# basket with two people in it, and the flame. They are far away, so there is already some of the sky in them.
import math

W, H = 31, 45
MID, CROWN, LOW = 15.5, 14.5, 33.0          # the axis, the row where the cloth is the widest, and the one of its mouth
WIDE = 14.6
SKY, HAZE = (156, 190, 222), 0.13
FLAME = {'o': (255, 166, 61), 'y': (255, 214, 107), 'w': (255, 245, 204)}   # these shine, and take no haze
CLOTH = {
    'red': (212, 52, 44), 'cream': (246, 232, 204), 'gold': (244, 176, 50), 'orange': (236, 116, 36), 'green': (70, 160, 84),
    'blue': (44, 108, 196), 'sky': (92, 176, 226), 'violet': (122, 70, 168), 'navy': (34, 56, 120), 'teal': (30, 142, 146),
}


def lit(c, v):
    """A color at a brightness around 1: to the blue in the shade, and to the yellow in the sun."""
    v = round(v * 14) / 14
    out = [c[i] * v for i in range(3)]
    if v < 1: k = (1 - v) * 0.42; out = [out[i] * (1 - k) + (52, 46, 104)[i] * k for i in range(3)]
    if v > 1: k = min(0.55, (v - 1) * 1.5); out = [out[i] * (1 - k) + (255, 246, 214)[i] * k for i in range(3)]
    return tuple(min(255, max(0, round(out[i] * (1 - HAZE) + SKY[i] * HAZE))) for i in range(3))


def half(y):
    """How wide the cloth is on a row, from its axis."""
    if y <= CROWN: return WIDE * math.sqrt(max(0, 1 - ((CROWN - y) / CROWN) ** 2))
    return WIDE * math.cos((y - CROWN) / (LOW - CROWN) * math.pi / 2 * 0.865) ** 0.94


def stripes(g, y, side): return ('red', 'cream', 'gold')[g % 3]
def rainbow(g, y, side): return ('red', 'orange', 'gold', 'green', 'blue', 'violet')[int(y / 4.6 + abs(side - .5) * 1.4 - g * .5 + 60) % 6]
def sunburst(g, y, side):
    edge = 2.6 * abs(side - .5) * 2
    for name, row in (('navy', 7), ('blue', 12.5), ('gold', 16), ('cream', 18.6), ('gold', 22)):
        if y < row + edge: return name
    return 'blue'
def chequered(g, y, side):
    if 11 < y < 21: return ('cream', 'teal')[(g + int((y - 11) / 3.34)) % 2]
    return 'teal' if y <= 11 or y >= 24 else 'orange'


def cloth(px, of):
    for y in range(int(LOW) + 1):
        h = half(y + .5)
        for x in range(W):
            u = (x + .5 - MID) / max(h, .5)
            if abs(u) > 1: continue
            turn = (math.asin(u) / math.pi + .5) * 9; g = int(min(turn, 8.999)); side = turn - g
            nx = u * .93 + (side - .5) * .5; ny = -(CROWN - y) / CROWN * .8 if y < CROWN else (y - CROWN) / (LOW - CROWN) * .62
            nz = math.sqrt(max(0, 1 - min(1, nx * nx + ny * ny)))
            sun = max(0, -.58 * nx - .56 * ny + .59 * nz)
            v = .58 + .6 * sun + .1 * max(0, nx) * max(0, ny)
            if min(side, 1 - side) * h * math.pi / 9 * math.sqrt(max(.05, 1 - u * u)) < .34: v -= .13        # a seam
            if y >= LOW - 1: v -= .1
            px[x, y] = lit(CLOTH['gold' if y < 1 else of(g, y, side)], v)
    for x in range(W):                      # the skirt of the mouth
        u = (x + .5 - MID) / 3.3
        if abs(u) <= 1:
            for y in (34, 35): px[x, y] = lit((96, 62, 48), .95 - .35 * u - .1 * (y - 34))


def basket(px):
    for y in range(36, 40):                 # ropes
        k = (y - 36) / 3
        for a, b in ((-3.0, -2.9), (2.6, 2.5)): px[round(MID + a + (b - a) * k - .5), y] = lit((92, 82, 86), .8)
    for x, skin, hair, coat in ((13, (226, 172, 132), (70, 44, 32), (196, 60, 52)), (16, (150, 98, 66), (34, 24, 26), (64, 120, 176))):
        px[x, 37], px[x + 1, 37] = lit(hair, 1.05), lit(hair, .85)
        px[x, 38], px[x + 1, 38] = lit(skin, 1.05), lit(skin, .84)
        px[x, 39], px[x + 1, 39] = lit(coat, 1.05), lit(coat, .8)
    for y in range(40, 45):
        for x in range(12, 19):
            if y == 44 and x in (12, 18): continue
            round_ = 1.14 - .07 * (x - 12)
            if y == 40: px[x, y] = lit((122, 74, 42), round_ + .08)
            else: px[x, y] = lit((176, 122, 66), round_ - (.3 if (x // 2 + y) % 2 else .04) - .05 * (y - 41))


def flame(px, i):
    """Over the heads, and into the mouth of the cloth."""
    tall, lean = ((5, 0), (6, 1), (4, -1))[i]
    for j in range(tall):
        y = 36 - j; k = j / (tall - 1)
        x = 15 + (lean if k > .6 else 0)
        px[x, y] = FLAME['w' if k < .5 else 'y' if k < .8 else 'o']
        if .1 < k < .75:
            for s in (-1, 1): px[x + s, y] = FLAME['y' if k < .45 else 'o']


def one(of, fire=None):
    px = {}; cloth(px, of); basket(px)
    if fire is not None: flame(px, fire)
    return [[px.get((x, y)) for x in range(W)] for y in range(H)]


def all_():
    out = {}
    for name, of in (('striped', stripes), ('rainbow', rainbow), ('sunburst', sunburst), ('chequered', chequered)):
        out[name + '-floating'] = [one(of)]; out[name + '-burning'] = [one(of, i) for i in range(3)]
    return out
