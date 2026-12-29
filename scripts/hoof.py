# The walk of a horse, and of others with hooves, out of one drawing. Its legs have joints, and are painted in each
# pose; the rest is the drawing. Where each joint is comes from the photographs of a walking horse and a walking ox by
# Muybridge, Animal Locomotion, 1887, twelve and twenty-four in a cycle, on a scale where the belly is 118 over the ground.
import math
from limb import ease, thick
from walk import SIDE, rgb
BELLY = 118
# How each one walks. The photograph where the hind foot lands, for how much of a cycle a foot is down, how far it goes in one,
# where the front leg is as it stands, and the joints of a leg in each photograph: how far from the rump, and how high. They are
# the top of the leg, the hock or the knee, the fetlock and the hoof. `after` is when a leg lands, and `mid` where it stands.
WALKERS = {
    'horse': dict(lands=8.75, down=2/3, cycle=186, elbow=209,
        hind=dict(after=0, mid=34, top=[24, 18, 11, 10, 8, 15, 22, 38, 47, 56, 48, 38],
                joint=[(10, 82), (3, 80), (-8, 82), (-14, 84), (-14, 84), (-11, 88), (-8, 90), (11, 86), (32, 84), (51, 76), (35, 74), (22, 76)],
                fetlock=[(13, 21), (3, 21), (-10, 20), (-22, 21), (-25, 21), (-20, 28), (-3, 36), (35, 36), (67, 36), (93, 20), (68, 19), (50, 19)],
                hoof=[(21, 0), (7, 0), (-6, 0), (-19, 0), (-23, 0), (-25, 6), (-11, 17), (26, 15), (72, 10), (97, 0), (73, 0), (57, 0)]),
        front=dict(after=.25, mid=209, top=[221, 215, 211, 209, 206, 201, 187, 182, 192, 206, 216, 225],
                joint=[(236, 65), (228, 65), (217, 65), (208, 66), (202, 64), (192, 65), (179, 64), (176, 68), (194, 68), (221, 73), (245, 80), (260, 82)],
                fetlock=[(250, 20), (242, 20), (228, 20), (212, 20), (206, 20), (190, 20), (171, 20), (158, 22), (164, 32), (201, 38), (238, 45), (270, 34)],
                hoof=[(256, 0), (245, 0), (232, 0), (215, 0), (206, 0), (192, 0), (171, 0), (156, 0), (155, 9), (183, 20), (230, 24), (276, 9)])),
    'cow': dict(lands=1.3, down=.72, cycle=350, elbow=268,
        hind=dict(after=0, mid=38,
                top=[77, 78, 76, 73, 68, 59, 55, 50, 42, 42, 41, 26, 23, 18, 9, 8, 5, -1, -3, -7, 3, 18, 38, 59],
                joint=[(70, 82), (87, 76), (90, 76), (79, 71), (67, 73), (51, 74), (42, 76), (36, 83), (31, 86), (27, 83), (22, 89), (8, 86),
                       (1, 91), (-13, 85), (-18, 85), (-25, 80), (-34, 76), (-47, 74), (-41, 82), (-33, 92), (-21, 95), (-3, 89), (24, 83),
                       (44, 77)],
                fetlock=[(111, 30), (134, 21), (132, 17), (120, 15), (105, 15), (87, 13), (76, 14), (62, 16), (51, 19), (38, 16), (30, 16),
                         (14, 16), (-6, 18), (-22, 12), (-36, 15), (-47, 13), (-64, 15), (-77, 16), (-76, 24), (-53, 31), (-19, 41), (10, 44),
                         (45, 34), (80, 28)],
                hoof=[(125, 9), (149, 4), (150, 1), (136, 0), (122, 0), (102, 0), (90, 0), (79, 0), (71, 0), (53, 0), (44, 0), (26, 0), (6, 0),
                      (-11, 0), (-26, 0), (-41, 0), (-60, 0), (-74, 0), (-81, 1), (-68, 7), (-29, 8), (7, 8), (47, 5), (90, 5)]),
        front=dict(after=.29, mid=268,
                top=[238, 247, 257, 277, 310, 322, 326, 338, 342, 339, 328, 320, 310, 298, 284, 280, 268, 258, 250, 247, 239, 233, 228, 229],
                joint=[(229, 64), (244, 57), (267, 64), (297, 68), (323, 76), (340, 68), (353, 76), (365, 65), (366, 56), (353, 56), (340, 56),
                       (329, 59), (315, 64), (302, 61), (289, 61), (283, 62), (266, 64), (252, 62), (242, 67), (236, 65), (230, 68), (218, 59),
                       (210, 56), (205, 53)],
                fetlock=[(183, 30), (214, 33), (236, 36), (268, 34), (316, 33), (349, 34), (374, 33), (392, 22), (387, 19), (372, 19),
                         (357, 16), (344, 16), (326, 21), (311, 15), (293, 15), (280, 13), (268, 15), (252, 13), (240, 15), (230, 16),
                         (218, 19), (205, 16), (195, 19), (182, 19)],
                hoof=[(179, 7), (195, 21), (223, 27), (259, 15), (304, 10), (349, 5), (384, 9), (410, 8), (404, 2), (390, 0), (373, 0),
                      (359, 0), (344, 1), (324, 0), (307, 0), (293, 0), (282, 0), (264, 0), (251, 0), (242, 0), (231, 0), (215, 0), (200, 0),
                      (186, 0)])),
}
BOB = {'hind': .06, 'front': .31, 'head': .37}   # when each part of the body is lowest

def curve(vs, f):                            # between two photographs, with no corner
    i = math.floor(f); q = f - i; a, b, c, d = (vs[(i + j) % len(vs)] for j in (-1, 0, 1, 2))
    return b + .5*q*(c - a + q*(2*a - 5*b + 4*c - d + q*(3*(b - c) + d - a)))

def stepping(body, spec):                    # the poses of a cycle, and how many squares it goes in each
    me = WALKERS[spec.get('like', 'horse')]; LANDS, shots = me['lands'], len(me['hind']['top'])
    H, W = len(body), len(body[0]); under = spec['under']; k = (H - under)/BELLY; go = spec.get('go', 1); reach = spec.get('reach', .8); n = 2*round(me['cycle']*k*reach/go/2)
    ink = {a: rgb(b) for a, b in spec['inks'].items()}; body = [r[:] for r in body]; down = round(me['down']*n); cuts, T = spec['cuts'], spec.get('tail')
    for y0, x0, x1 in spec['clear']:
        for y in range(y0, H): body[y][x0:x1] = [None]*(min(x1, W) - x0)
    for y0, y1, x0, x1, c in spec.get('paint', []):
        for y in range(y0, y1): body[y][x0:x1] = [rgb(c)]*(x1 - x0)
    tones = {a: [rgb(c) for c in b] for a, b in spec.get('shades', {}).items()}   # the shades across a leg, from its back to its front
    bands = {a: [rgb(c) for c in b] for a, b in spec.get('bands', {}).items() if a != 'every'}; every = spec.get('bands', {}).get('every', 3)   # and those of its dark stripes, one in so many rows
    def pair(vs, f, leg):                    # how far from the rump, with the steps as long as `reach` says, and how high
        x, y = (curve([v[j] for v in vs], f) for j in (0, 1)); return leg['mid'] + (x - leg['mid'])*reach, y
    def joints(leg, base, t):                # the hoof is on the ground where the body leaves it, and the joints over it go along
        since = (t - leg['after']) % 1; f = LANDS + shots*t; steps = round(since*n); first = math.floor(base + k*pair(leg['hoof'], LANDS + shots*leg['after'], leg)[0] + .5)
        x, y = pair(leg['hoof'], f, leg); x = base + k*x
        def off(i): return first - go*i - base - k*pair(leg['hoof'], LANDS + shots*(leg['after'] + i/n), leg)[0]
        if steps < down: d, y = off(steps), 0
        else: q = (steps - down + 1)/(n - down + 1); d = off(down - 1)*(1 - q) + off(0)*q
        (jx, jy), (fx, fy) = pair(leg['joint'], f, leg), pair(leg['fetlock'], f, leg)
        return (base + k*pair([(x, 0) for x in leg['top']], f, leg)[0] + .2*d, under), (base + k*jx + .6*d, H - k*jy), (base + k*fx + d, H - k*fy), (x + d, H - k*max(0, y)), steps < down
    def pose(i):
        t = i/n; p = [[None]*(W + 2*SIDE) for _ in range(H)]; low = {a: int(math.cos(4*math.pi*(t - b)) > .2) for a, b in BOB.items()}
        def put(x, y, c):
            if c and 0 <= y < H and 0 <= x + SIDE < W + 2*SIDE: p[y][x + SIDE] = c
        def paint(end, near):
            leg = me[end]; base = (spec['rump'] if end == 'hind' else spec['elbow'] - k*me['elbow']) + (0 if near else spec.get('far', 3))
            top, mid, low_, tip, stands = joints(leg, base, (t + (0 if near else .5)) % 1); a, b, c, d = (v/2 for v in spec['wide'][end]); rows = {}
            if end == 'hind':                # the thigh comes from the hip ahead to the stifle, the shin goes back to the hock, and the bone under it goes ahead again
                (hx, hy, ha), (sx, sy, sa) = spec['hip'], spec['stifle']; hip = hx + (0 if near else spec.get('far', 3)), hy + low[end]
                knee = hip[0] + sx + spec.get('swing', .5)*(top[0] - base - k*leg['mid']), hy + sy + low[end]; mid = mid[0] - spec.get('hock', .6), mid[1]
                even = spec.get('straight', 0)*(1 - .6*ease(18, 40, (H - low_[1])/k))   # a leg like a column, that only folds in the air
                on = lambda p: (p[0] + (hip[0] + (low_[0] - hip[0])*(p[1] - hip[1])/max(1, low_[1] - hip[1]) - p[0])*even, p[1]); knee, mid = on(knee), on(mid)
                parts = [(hip, knee, ha/2, sa/2), (knee, mid, sa/2, b), (mid, low_, b*.9, c)]
            else:
                parts = [((top[0], top[1] - 2 + low[end]), mid, a, b), (mid, low_, b, c)]
                if 'shoulder' in spec: parts.insert(0, ((spec['shoulder'][0], spec['shoulder'][1] + low[end]), parts[0][0], a, a))   # up into the body, where the chest is cut away
            for x, y in thick(parts): rows.setdefault(y, []).append(x)
            for y in list(rows):             # a row alone never sticks out of the two around it
                if y - 1 in rows and y + 1 in rows:
                    l, r = (sorted(f(rows[y + j]) for j in (-1, 0, 1))[1] for f in (min, max)); rows[y] = list(range(l, r + 1))
            if end == 'hind' and not spec.get('straight'):   # the point of the hock
                y = math.floor(mid[1]); rows[y] = [min(rows[y]) - (min(rows[y]) >= min(rows[y - 1])), *rows[y]]
            across = tones.get('near' if near else 'far')
            def shade(i, w, flat): return across[min(len(across) - 1, int((i + .5)*len(across)/w))] if across else flat
            for y, xs in rows.items():
                if stands and spec.get('straight') and y >= H - 3: continue
                stripe = bands.get('near' if near else 'far') if (H - y) % every == 0 else None
                above = y < spec.get('over', {}).get(end, 0) + low[end]   # the body keeps its own marks there, and the leg only fills what is empty
                for x in xs:
                    if above and (end == 'hind' or (x, y) in own): continue
                    n = max(xs) - min(xs) + 1
                    if stripe: put(x, y, stripe[min(len(stripe) - 1, int((x - min(xs) + .5)*len(stripe)/n))]); continue
                    put(x, y, shade(x - min(xs), n, ink['far'] if not near else ink['edge'] if x == min(xs) or x == min(xs) + 1 and len(xs) > 6 else ink.get(end, ink['fur'])))
            hoof = ink['hoof'] if near else ink['far hoof']; shin = ink.get(end, ink['fur']) if near else ink['far']
            if stands:                       # flat, with its toe ahead
                x = math.floor(tip[0] + .5); w = round(2*d); left = round(low_[0] - c)
                for y in range(math.floor(low_[1]), H - (3 if spec.get('straight') else 2)):
                    for j in range(round(2*c)): put(left + j + (y - math.floor(low_[1]))*(1 if x - 1 > left else 0), y, shade(j, round(2*c), shin))
                for y in (H - 2, H - 1):
                    for j in range(w): put(x - w//2 + j, y, hoof)
                for j in range(w - 1): put(x - w//2 + j, H - 3, ink.get('hoof top', hoof) if spec.get('tall', True) else shin)
                if 'split' in ink:           # two toes
                    for y in (H - 2, H - 1): put(x + 1, y, ink['split'])
            else:                            # it hangs from the fetlock
                dx, dy = tip[0] - low_[0], tip[1] - low_[1]; far = max(.01, math.hypot(dx, dy)); dx, dy = dx/far, dy/far; heel = low_[0] + 1.6*dx, low_[1] + 1.6*dy; toe = spec.get('toe', 2)   # how long the hoof is
                for x, y in thick([(low_, heel, c, c)]): put(x, min(y, H - 1), shin)
                for x, y in thick([(heel, (heel[0] + toe*dx, heel[1] + toe*dy), c if toe > 1 else c*.9, d*.85)]): put(x, min(y, H - 1), hoof)
        own = set(); paint('front', False); paint('hind', False); wave = T['sway']*math.sin(2*math.pi*t - 1.2) if T else 0
        for y, r in enumerate(body):
            for x, c in enumerate(r):
                if c and T and x < T['root'] and y >= T['from']: put(x, y + low['hind'] - round(wave*(T['root'] - x)/T['root']), c)
                elif c: d = low['hind' if x < cuts[0] else 'front' if x < cuts[1] else 'head']; put(x, y + d, c); own.add((x, y + d))
        for x in (c + SIDE + d for c in cuts for d in (-1, 0)):   # no gap where two parts of the body meet
            for y in range(1, H - 1):
                if p[y][x] is None and p[y+1][x] and p[y-1][x]: p[y][x] = p[y-1][x]
        paint('hind', True); paint('front', True); return p
    return [pose(i) for i in range(n)], go
