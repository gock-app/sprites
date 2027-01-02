# Draws the sheet of the rat by code: round pieces lit from above, painted eight times finer and then brought down to
# a square for each pixel of the scene. What is changed by hand in the sheet is lost when this runs again.
#   python rodent.py
import math

S = 8
K = 1.17                                    # how large the rat is
W, H = 26, 14
G = H/K                                     # the ground
RAMPS = {
    'fur': '1c1513 2a201c 392c26 4a3a31 5c493d 6f594a 836b58 988069 ad967d c2ad94',
    'belly': '4a3d36 655549 82705f 9d8a76 b6a48e cdbda7 dfd2be ece2d1',
    'pink': '5a2c2c 7d4242 a05c59 bd7a74 d4968e e6b2a8 f2cbc0',
}
RAMPS = {k: [tuple(int(c[i:i+2], 16) for i in (0, 2, 4)) for c in v.split()] for k, v in RAMPS.items()}
EYE, SHINE = (14, 10, 12), (236, 230, 222)


def mix(a, b, t): return a + (b - a)*t


class Plate:
    def __init__(s, w, h): s.w, s.h, s.px, s.part, s.dots = w, h, {}, 0, {}

    def chain(s, pts, ramp, base=0.0, under=None, cast=0.0, low=.42):
        """A round body through the circles (x, y, r). under: the ramp of what faces down; cast: its shadow below."""
        s.part += 1; balls = []; pts = [(x*K, y*K, r*K) for x, y, r in pts]; cast *= K
        for a, b in zip(pts, pts[1:] or pts):
            n = max(1, int(math.dist(a[:2], b[:2])*4))
            balls += [tuple(mix(p, q, i/n) for p, q in zip(a, b)) for i in range(n + 1)]
        x0, x1 = min(b[0] - b[2] for b in balls), max(b[0] + b[2] for b in balls)
        y0, y1 = min(b[1] - b[2] for b in balls), max(b[1] + b[2] for b in balls)
        for j in range(max(0, int(y0*S)), min(s.h*S, int((y1 + cast)*S) + 1)):
            for i in range(max(0, int(x0*S)), min(s.w*S, int(x1*S) + 1)):
                x, y = (i + .5)/S, (j + .5)/S
                d, bx, by, r = min((math.hypot(x - b[0], y - b[1])/b[2], *b) for b in balls)
                if d > 1:
                    if cast and (i, j) in s.px and any(math.hypot(x - b[0], y - cast - b[1]) < b[2] for b in balls[::3]): s.px[i, j][1] -= .16
                    continue
                nx, ny = (x - bx)/r, (y - by)/r; nz = math.sqrt(max(0, 1 - nx*nx - ny*ny))
                v = .20 + .62*max(0, -.62*ny + .18*nx + .52*nz) - .16*max(0, ny) + base
                s.px[i, j] = [under, v + .34, s.part] if under and ny > low else [ramp, v, s.part]

    def dot(s, x, y, c): s.dots[math.floor(x*K), math.floor(y*K)] = c

    def line(s, pts, ramp, v0, v1):
        """A tail, a square thick, that never breaks; it stays behind what is drawn."""
        pts = [(x*K, y*K) for x, y in pts]; cells = []
        for a, b in zip(pts, pts[1:]):
            n = max(1, int(math.dist(a, b)*6))
            for i in range(n + 1):
                c = (math.floor(mix(a[0], b[0], i/n)), min(s.h - 1, math.floor(mix(a[1], b[1], i/n))))
                if c in cells: continue
                if len(cells) > 1 and max(abs(c[0] - cells[-2][0]), abs(c[1] - cells[-2][1])) == 1: cells.pop()
                cells.append(c)
        s.tail = {c: (ramp, mix(v0, v1, k/max(1, len(cells) - 1))) for k, c in enumerate(cells)}

    def grid(s):
        cell = {}
        for (i, j), p in s.px.items(): cell.setdefault((i//S, j//S), []).append(p)
        out = [[None]*s.w for _ in range(s.h)]; seen = {}
        for c, ps in cell.items():
            if len(ps) < S*S*.46: continue
            by = {}
            for r, v, part in ps: by.setdefault((r, part), []).append(v)
            (ramp, part), vs = max(by.items(), key=lambda e: len(e[1])*(1.5 if e[0][0] == 'pink' else 1))
            seen[c] = (ramp, sum(vs)/len(vs), part)
        for (x, y), (ramp, v, part) in seen.items():
            for ox, oy, k in ((0, 1, .10), (-1, 0, .07), (1, 0, .03)):
                n = seen.get((x + ox, y + oy))
                if n is None: v -= k
                elif n[2] > part: v -= .07
            out[y][x] = tone(ramp, max(v, .17))
        for (x, y), (ramp, v) in getattr(s, 'tail', {}).items():
            if 0 <= x < s.w and 0 <= y < s.h and out[y][x] is None: out[y][x] = tone(ramp, v)
        for (x, y), c in s.dots.items():
            if 0 <= x < s.w and 0 <= y < s.h: out[y][x] = c
        return out


def tone(ramp, v):
    t = RAMPS[ramp]; return t[min(len(t) - 1, max(0, round(v*(len(t) - 1))))]


def ear(s, x, y, back=0):
    """The near ear and the edge of the far one, square by square, with its foot at (x, y)."""
    x, y = math.floor(x*K), math.floor(y*K); f, p = RAMPS['fur'], RAMPS['pink']
    near = {(0, 0): p[2], (-1, 0): f[3], (0, -1): p[4], (-1, -1): p[3], (1, -1): f[6], (-1, -2): f[7], (0, -2): f[7]}
    for (i, j), c in {(2, -1): f[3], (2, -2): f[4], (1, -2): f[3]}.items(): s.dots[x + i - back, y + j] = c
    for (i, j), c in near.items(): s.dots[x + i - back, y + j] = c


def head(s, x, y, a, nose=0.0, shut=False, back=0):
    """The head from the skull at (x, y), looking along the angle a, in turns below the horizon."""
    c, n = math.cos(a), math.sin(a)
    at = lambda u, v: (x + u*c - v*n, y + u*n + v*c)
    s.chain([(x, y, 1.7), (*at(1.5, .1), 1.3), (*at(2.9, .25 + nose), .58)], 'fur', .07, 'belly', low=.56)
    s.dot(*at(1.25, -.3), RAMPS['fur'][1] if shut else EYE)
    s.dot(*at(3.3, .3 + nose), RAMPS['pink'][4])
    ear(s, *at(-.8, -.75), back)


def foot(s, x, y, size, dark=False):
    s.chain([(x, y, .42), (x + size, y, .42)], 'pink', -.22 if dark else .1)


def running(t):
    """A moment t, from 0 to 1, of the scurry: the legs go in crossed pairs, the back bends, the tail waves."""
    s = Plate(W, H); tau = 2*math.pi; up = .2*math.cos(2*tau*t); y = G - 7.0
    def leg(x, top, ph, span, back, dark):
        p = (t + ph) % 1
        if p < .55: q = p/.55; fx, fy = mix(span, -span, q), 0
        else: q = (p - .55)/.45; fx, fy = mix(-span, span, (1 - math.cos(math.pi*q))/2), 1.2*math.sin(math.pi*q)
        f = (x + fx, G - .43 - fy); knee = (mix(x, f[0], .45) + (.55 if back else -.3), mix(top, f[1], .5))
        s.chain([(x, top, .95 if back else .7), (*knee, .62), (f[0], f[1] - .2, .45)], 'fur', -.24 if dark else 0)
        foot(s, *f, .8 if back else 0, dark)
    s.line([(8.9, y + 4.4 + up)] + [(8.9 - 8.6*k/9, y + 4.4 + up + 1.1*(k/9)**.8 + .75*(k/9)*math.sin(tau*(t - k/11))) for k in range(1, 10)], 'pink', .72, .36)
    leg(10.0, y + 4.9 + up, .5, 1.7, True, True); leg(14.4, y + 5.1, 0, 1.5, False, True)
    s.chain([(9.0, y + 4.45 + up, 1.6), (10.5, y + 3.9 + up, 2.15), (12.8, y + 3.95 - up*.6, 1.95), (15.0, y + 4.1, 1.6), (16.0, y + 3.8, 1.4)], 'fur', 0, 'belly')
    leg(10.2, y + 4.9 + up, 0, 1.7, True, False); leg(14.7, y + 5.1, .5, 1.5, False, False)
    s.chain([(9.9, y + 4.4 + up, 1.4)], 'fur', .05)
    head(s, 16.9, y + 3.6, .1)
    return s.grid()


def sniffing(a, nose, lift=0.0, tip=0.0):
    """Still, on its four feet, with the nose down, or up when it heard something."""
    s = Plate(W, H); y = G - 7.0
    s.line([(8.6, y + 5.9), (7.2, y + 6.5), (4.9, y + 6.6), (3.6, y + 6.0), (2.2, y + 5.7 - tip), (.5, y + 6.2 - tip)], 'pink', .72, .36)
    foot(s, 15.3, G - .43, .4, True)
    s.chain([(9.7, y + 4.6, 2.2), (11.4, y + 3.7, 2.45), (13.5, y + 4.1, 2.0), (15.0, y + 4.3 - lift*.4, 1.6), (15.9, y + 4.2 - lift*.8, 1.4)], 'fur', 0, 'belly')
    s.chain([(14.5, y + 5.2, .8), (14.7, G - .7, .5)], 'fur', .02); foot(s, 14.6, G - .43, .5)
    s.chain([(10.2, y + 5.0, 1.75)], 'fur', .05); foot(s, 10.4, G - .43, 1.3)
    head(s, 16.5, y + 4.15 - lift, a, nose)
    return s.grid()


def rearing(a, nose, paw=0.0):
    """Up on its hind legs, looking around."""
    s = Plate(W, H); y = G - 11.0
    s.line([(8.8, y + 10.0), (7.4, y + 10.6), (5, y + 10.6), (3, y + 10.5), (1.6, y + 10.0), (1, y + 9.2)], 'pink', .72, .36)
    foot(s, 11.6, G - .43, 1.0, True)
    s.chain([(12.4, y + 5.6, .55), (13.9, y + 6.2 + paw, .42)], 'fur', -.2); foot(s, 14.1, y + 6.3 + paw, .1, True)
    s.chain([(10.1, y + 8.7, 2.2), (10.6, y + 6.6, 2.05), (11.4, y + 4.5, 1.6), (12.1, y + 3.1, 1.35)], 'fur', .02)
    s.chain([(12.0, y + 8.3, .7), (12.3, y + 6.4, .75), (12.5, y + 4.6, .6)], 'belly', .12)
    s.chain([(11.6, y + 5.2, .65), (13.0, y + 6.3 - paw, .45)], 'fur', .06); foot(s, 13.3, y + 6.5 - paw, .15)
    s.chain([(10.2, y + 9.2, 1.6)], 'fur', .06); foot(s, 10.5, G - .43, 1.5)
    head(s, 12.6, y + 2.5, a, nose)
    return s.grid()


def washing(t):
    """Sitting down, with the paws over the face: t goes from the nose, 0, to behind the ear, 1."""
    s = Plate(W, H); y = G - 9.0; a = mix(.62, .85, t)
    s.line([(8.4, y + 8.0), (7.0, y + 8.6), (4.8, y + 8.6), (3, y + 8.5), (1.8, y + 8.0), (1.3, y + 7.2)], 'pink', .72, .36)
    s.chain([(10.0, y + 6.6, 2.3), (10.6, y + 4.6, 2.2), (11.9, y + 3.3, 1.65), (12.6, y + 3.0, 1.45)], 'fur', .02)
    s.chain([(12.1, y + 6.4, .8), (12.6, y + 5.2, .7)], 'belly', .1)
    s.chain([(10.2, y + 7.1, 1.7)], 'fur', .06); foot(s, 10.6, G - .43, 1.5)
    head(s, 13.0, y + 2.9, a, 0, t > .3)
    px, py = mix(15.3, 14.0, t), mix(y + 5.5, y + 2.4, t)
    s.chain([(12.4, y + 5.3, .6), (mix(14.2, 14.3, t), y + mix(6.2, 4.6, t), .5), (px, py, .42)], 'fur', .1); foot(s, px, py, .2)
    return s.grid()


def all_():
    """All of it on canvases of the same size, with the hind feet at the same place."""
    return {
        'running': [running(i/8) for i in range(8)],
        'sniffing': [sniffing(.30, 0), sniffing(.30, -.5), sniffing(.44, 0), sniffing(-.12, 0, 1.0, .8)],
        'rearing': [rearing(.05, 0), rearing(.05, -.5, .4), rearing(-.22, 0)],
        'washing': [washing(k/3) for k in range(4)],
    }


if __name__ == '__main__':                  # a row for each movement, and two for the run; each pose in a part of 32 by 17
    import os
    from PIL import Image
    side, rows = 12, all_(); rows = [rows['running'][:4], rows['running'][4:], rows['sniffing'], rows['rearing'], rows['washing']]
    at = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'drawings', 'rat'); os.makedirs(at, exist_ok=True)
    im = Image.new('RGB', (1536, 1024), (255, 0, 255))
    for r, poses in enumerate(rows):
        for c, g in enumerate(poses):
            for y, line in enumerate(g):
                for x, color in enumerate(line):
                    if color: px, py = (c*32 + 3 + x)*side, (r*17 + 2 + y)*side; im.paste(color, (px, py, px + side, py + side))
    im.save(os.path.join(at, 'rat.png'), optimize=True)
