# Draws the canoe with a lantern by code, with no drawing behind it: the boat never changes, and the one in it
# may be at any moment of the stroke. What is under the water is left out.
import math

W, H, WATER = 96, 64, 47
RAMPS = {
    'wood': '120a07 21120b 351d11 4c2b18 674023 865833 a87546 cb9a62',
    'coat': '0a141c 11222e 193342 244758 335f70 4b7c8a 75a3a7',
    'pants': '0e0c0f 1b181c 2b272a 403937 594f49 75685c',
    'skin': '3a1e16 603421 8a5334 b2784d d39e6e ecc596',
    'felt': '170d08 2a180e 412716 5d3b1f 7c542d 9f7342 c29661',
    'hair': '110a08 20130d 332016 4a2f21',
    'band': '12090a 2a1214 471d1c 683029',
    'iron': '0a0a0d 16161a 27272c 3f3f46 62626a',
    'oar': '24140b 41260f 633f1d 87602f ab8146 cda566',
    'glass': 'd9821f f4ac3a ffd061 ffe793 fff6cc fffdf0',
}
RAMPS = {k: [tuple(int(c[i:i+2], 16) for i in (0, 2, 4)) for c in v.split()] for k, v in RAMPS.items()}
LAMP = (82.5, 23.0)
WARM = (255, 158, 66)


class Plate:
    def __init__(s): s.px, s.part = {}, 0

    def next(s): s.part += 1

    def put(s, x, y, ramp, v, warm=0.0, flat=False):
        if 0 <= x < W and 0 <= y < H: s.px[x, y] = [ramp, v, warm, s.part, flat]

    def dim(s, x, y, k):
        if (x, y) in s.px and not s.px[x, y][4]: s.px[x, y][1] -= k


def lamp(x, y, nx, ny, nz, reach=30.0):
    """How much of the lantern falls on a point that faces (nx, ny, nz)."""
    dx, dy = LAMP[0] - x, LAMP[1] - y; d = math.hypot(dx, dy) + 1e-6
    return max(0.0, 0.9*(nx*dx + ny*dy)/d + 0.35*nz) * math.exp(-d/reach)


def solid(s, x, y, ramp, nx, ny, base=0.0, reach=30.0):
    nz = math.sqrt(max(0.0, 1 - nx*nx - ny*ny)); sky = max(0.0, -0.3*nx - 0.72*ny + 0.62*nz)
    l = lamp(x + .5, y + .5, nx, ny, nz, reach)
    s.put(x, y, ramp, 0.16 + 0.5*sky + 0.42*l + base, l)


def limb(s, a, b, ra, rb, ramp, base=0.0, shadow=0.0):
    """A tapered round piece from a to b. Its shadow falls on what is under it."""
    dx, dy = b[0] - a[0], b[1] - a[1]; n = dx*dx + dy*dy or 1e-6; out = []
    for y in range(int(min(a[1], b[1]) - 6), int(max(a[1], b[1]) + 7)):
        for x in range(int(min(a[0], b[0]) - 6), int(max(a[0], b[0]) + 7)):
            px, py = x + .5 - a[0], y + .5 - a[1]; t = min(1, max(0, (px*dx + py*dy)/n)); r = ra + (rb - ra)*t
            ox, oy = px - dx*t, py - dy*t; d = math.hypot(ox, oy)
            if d <= r: out.append((x, y, ox/r*.96, oy/r*.96))
            elif shadow and d <= r + 1.2: s.dim(x, y, shadow)
    s.next()
    for x, y, nx, ny in out: solid(s, x, y, ramp, nx, ny, base)


def hull(s):
    s.next()
    for x in range(6, 90):
        u = (x + .5 - 48)/42; e = abs(u); top = 40 - 9.4*e**4.6; low = 50.4 - 8.6*max(0, (e - .70)/.30)**2.1
        for y in range(round(top), round(low)):
            k = y - round(top); d = math.hypot(x - LAMP[0], (y - LAMP[1])*.8); warm = .85*math.exp(-d/15) + .25*math.exp(-d/40)
            if k == 0: v = .74
            elif k == 1: v = .52
            elif k == 2: v, warm = .12, warm*.3
            else:
                v3 = (y - top - 3)/max(1, low - top - 3)*3; at = v3 - math.floor(v3); deep = v3/3
                v = .47 - .27*deep + (.09 if at < .36 else 0) - (.17 if at > .70 else 0); warm *= .75*(1 - .6*deep)
                grain = math.sin(x*.9 + math.floor(v3)*2.3)*math.sin(x*.23 + math.floor(v3)*5.1)
                v += .06 if grain > .55 else -.06 if grain < -.5 else 0
                if (x - 6) % 21 == 10: v -= .12                      # the ribs behind the planks
                if (x - 6) % 21 == 11 and at < .36: v += .10
            if e > .955: v = max(v, .5) - .03*k; v += .08*(u > 0)     # the posts of both ends
            elif e > .925 and k > 1: v -= .16
            s.put(x, y, 'wood', v + .30*warm - (.05 if u < 0 else 0), warm)


def lantern(s):
    limb(s, (77.0, 40), (77.0, 15.4), 1.05, 1.05, 'wood', .04); limb(s, (76.6, 15.5), (82.6, 15.5), .8, .7, 'wood', .08)
    limb(s, (77.4, 19.4), (80, 16.4), .55, .55, 'wood', -.02)
    s.next()
    rows = {17: (82, 82), 18: (81, 83), 19: (80, 84), 20: (79, 85), 28: (79, 85), 29: (80, 84)}
    for y, (a, b) in rows.items():
        for x in range(a, b + 1): s.put(x, y, 'iron', .62 if y in (19, 28) and x > a else .3, .15, True)
    for y in range(21, 28):
        for x in range(79, 86):
            if x in (79, 85): s.put(x, y, 'iron', .42, .5, True); continue
            d = math.hypot((x - 82)/2.7, (y - 24.2)/3.6); s.put(x, y, 'glass', 1 - .78*d, 0, True)


HEAD = ['.hhhh33332..',     # under the brim; numbers are tones of the skin
        '.hhh333k34..',
        '.hh2434e45..',
        '.hh2344455 .'.replace(' ', '5'),
        '..h23444554.',
        '...2344443..',
        '...223442m..',
        '....223443..',
        '....12233...']


def head(s, X, Y):
    limb(s, (X + 4.3, Y + 9), (X + 5, Y + 6), 2.0, 2.0, 'skin', -.16)
    s.next()
    for j, row in enumerate(HEAD):
        for i, c in enumerate(row):
            if c == '.': continue
            warm = .55*max(0, (i - 4)/6)
            if c == 'h': s.put(X + i, Y + j, 'hair', .35 + .3*(i == 1) + .12*(j % 2), 0)
            elif c in 'ek': s.put(X + i, Y + j, 'hair', .0 if c == 'e' else .45, 0, True)
            elif c == 'm': s.put(X + i, Y + j, 'skin', .22, .2)
            else: s.put(X + i, Y + j, 'skin', int(c)/5*.86 - (.14 if j == 0 else .05 if j == 1 else 0), warm)
    s.next()                                                          # the crown, its band and the brim
    for y in range(Y - 8, Y - 1):
        for x in range(X - 2, X + 13):
            nx, ny = (x + .5 - X - 5.4)/5.5, (y + .5 - Y + 1.2)/7.0
            if abs(nx)**3 + abs(ny)**3 > 1 or (y == Y - 8 and X + 4 <= x <= X + 6): continue
            solid(s, x, y, 'felt', nx*.9, ny*.8 + .1, .05 - (.10 if y < Y - 5 and X + 4 <= x <= X + 6 else 0))
            if y >= Y - 3: s.px[x, y][0], s.px[x, y][1] = 'band', s.px[x, y][1] - .05
    s.next()
    for x in range(X - 3, X + 15):
        end = x < X - 1 or x > X + 12
        for k in range(2):
            if (x in (X - 3, X + 14)) and k: continue
            y = Y - 1 + k - (1 if end else 0); w = .8*max(0, (x - X - 3)/12)
            s.put(x, y, 'felt', (.74 if k == 0 else .30) + .12*w, w)
    for i in range(0, 11): s.dim(X + i, Y + 1, .10)


def torso(s, hip, neck):
    """From the hips to the shoulders, as round as a barrel, with folds where it bends."""
    s.next(); dx, dy = neck[0] - hip[0], neck[1] - hip[1]
    for y in range(int(neck[1]) - 1, int(hip[1]) + 3):
        t = min(1, max(0, (y + .5 - hip[1])/dy)); cx = hip[0] + dx*t + 1.0*math.sin(t*math.pi)*-1
        half = 5.0 + 1.5*math.sin(min(1, t*1.05)*math.pi*.62); half *= 1 if t < .86 else math.sqrt(max(.1, 1 - ((t - .86)/.17)**2))
        for x in range(int(cx - half - 1), int(cx + half + 2)):
            nx = (x + .5 - cx)/half
            if abs(nx) > 1: continue
            solid(s, x, y, 'coat', nx*.95, -.45 + .75*(1 - t) - .25*(t > .85), .0)
            fold = math.sin((y*1.0 + nx*3.2)*.95 + 1.0)
            if t < .42 and fold > .72: s.dim(x, y, .13)
            if .9 < nx*1.0 + .55 < 1.08 and .2 < t < .9: s.dim(x, y, .10)   # where the coat buttons
    bx = hip[0] + dx*.12
    for x in range(int(bx - 5), int(bx + 6)):                          # the belt
        if (x, round(hip[1] - 1.5)) in s.px: s.px[x, round(hip[1] - 1.5)][0:2] = ['pants', .28 + .25*(x == int(bx + 4))]


def elbow(a, b, up, fore, side):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = min(math.hypot(dx, dy), up + fore - .05) or 1e-6
    k = (up*up - fore*fore + d*d)/(2*d); h = math.sqrt(max(0, up*up - k*k)); m = math.hypot(dx, dy)
    ux, uy = dx/m, dy/m
    return (a[0] + ux*k - uy*h*side, a[1] + uy*k + ux*h*side), (a[0] + ux*d, a[1] + uy*d)


def arm(s, a, b, side, back):
    e, hand = elbow(a, b, 8.6, 8.8, side); k = -.13 if back else .03; sh = 0 if back else .15
    limb(s, a, e, 2.5, 2.1, 'coat', k, sh); limb(s, e, hand, 2.1, 1.5, 'coat', k + .02, sh)
    w = (hand[0] - (hand[0] - e[0])*.20, hand[1] - (hand[1] - e[1])*.20)
    limb(s, w, hand, 1.45, 1.4, 'skin', .0 if back else .08)
    return hand


def fist(s, h, base=.08): limb(s, (h[0] - .3, h[1]), (h[0] + .3, h[1] + .3), 1.75, 1.75, 'skin', base)


def oar(s, top, tip, flat):
    dx, dy = tip[0] - top[0], tip[1] - top[1]; n = math.hypot(dx, dy); ux, uy = dx/n, dy/n
    long = min(13.0, n*.42); neck = (tip[0] - ux*long, tip[1] - uy*long)
    limb(s, (top[0] - ux*1.5, top[1] - uy*1.5), neck, .82, .82, 'oar', .06, .12); s.next()
    for y in range(int(min(neck[1], tip[1]) - 5), int(max(neck[1], tip[1]) + 6)):
        for x in range(int(min(neck[0], tip[0]) - 5), int(max(neck[0], tip[0]) + 6)):
            px, py = x + .5 - neck[0], y + .5 - neck[1]; t = (px*ux + py*uy)/long; o = (-px*uy + py*ux)
            if not -.02 <= t <= 1: continue
            r = .8 + (flat - .8)*min(1, max(0, t)/.38)**.8; r *= math.sqrt(max(0, 1 - max(0, (t - .86)/.15)**2))
            if abs(o) > r: continue
            l = lamp(x, y, .5, -.3, .8, 34)
            s.put(x, y, 'oar', .50 - .20*o/max(r, 1)*(1 if ux < .2 else -1) + (.14 if abs(o) < .5 else 0) - .12*t + .3*l, l)


def ease(t): return t*t*(3 - 2*t)


def mix(a, b, t): return tuple(p + (q - p)*t for p, q in zip(a, b))


def bezier(a, b, c, d, t):
    k = 1 - t
    return tuple(k**3*p + 3*k*k*t*q + 3*k*t*t*r + t**3*s for p, q, r, s in zip(a, b, c, d))


PULL = .56                                                            # the part of the time with the blade in the water


def stroke(p):
    """Where the upper hand, the lower one, the blade and the body are at this moment."""
    L = 37.0; a0, a1 = math.radians(27), math.radians(-25); front, rear = (45.6, 23.6), (41.2, 24.6)
    tip = lambda top, a: (top[0] + L*math.sin(a), top[1] + L*math.cos(a))
    if p < PULL:
        q = ease(p/PULL); top = mix(front, rear, q); blade = tip(top, a0 + (a1 - a0)*q)
        return top, mix(top, blade, .40), blade, 3.0 - 4.2*q, 1.7
    q = (p - PULL)/(1 - PULL); e = ease(q); out = math.sin(q*math.pi)   # it comes back over the water, and a little toward who looks
    top = bezier(rear, (39.5, 29.5), (42.5, 29.0), front, e); blade = bezier(tip(rear, a1), (27, 40), (70, 35), tip(front, a0), e)
    return top, mix(top, blade, .40 + .08*out), blade, -1.2 + 4.2*e, 1.7 + 1.3*out


def pose(p):
    s = Plate(); top, low, tip, lean, flat = stroke(p); hip, neck = (34.0, 39.5), (35.4 + lean, 22.6 + .12*abs(lean))
    near, far = (neck[0] - .6, neck[1] + 3.2), (neck[0] + 2.6, neck[1] + 2.8)
    hi = arm(s, far, top, 1, True)
    limb(s, (36, 39.2), (47.0, 37.6), 3.0, 2.5, 'pants', .0); limb(s, (47.0, 37.8), (49.5, 43), 2.4, 2.0, 'pants', -.05)
    torso(s, hip, neck); head(s, round(neck[0] - 4.6), 14 + round(.12*abs(lean)))
    for i, (x, v) in enumerate(((-2, .5), (-1, .62), (0, .7), (1, .74), (2, .66), (3, .5))):     # the collar
        s.put(round(neck[0]) + x, round(neck[1]) + (0 if x < 2 else 1), 'coat', v, .1*i)
    hull(s); lantern(s); oar(s, top, tip, flat); fist(s, hi, .02)
    fist(s, arm(s, near, low, -1, False))
    return s


def colors(s):
    """The grid of a plate down to the water, with a darker edge around what is before something else."""
    out = [[None]*W for _ in range(WATER)]
    for (x, y), (ramp, v, warm, part, flat) in s.px.items():
        if y >= WATER: continue
        if not flat:
            for ox, oy, k in ((-1, 0, .16), (0, 1, .20), (1, 0, .05), (0, -1, .03)):
                n = s.px.get((x + ox, y + oy))
                if n is None: v -= k
                elif n[3] > part: v -= .10
        tones = RAMPS[ramp]; c = tones[min(len(tones) - 1, max(0, round(v*(len(tones) - 1))))]
        w = 0 if flat and ramp == 'glass' else min(3, round(warm*4.2))*.085
        out[y][x] = tuple(min(255, round(a + (b - a)*w*(.35 + .65*max(c)/210))) for a, b in zip(c, WARM))
    return out


def rowing(n):
    """A whole stroke in n poses, from when the blade goes into the water."""
    return [colors(pose(i/n)) for i in range(n)]
