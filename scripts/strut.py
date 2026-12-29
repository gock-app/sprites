# The walk of a bird on its two legs, out of one drawing. The legs have joints, and are painted in each pose; the rest
# is the drawing. A foot on the ground goes back as much as the body goes ahead, and the head stays behind and catches up.
import math
from limb import between, ease, joint, thin
from walk import rgb
SIDE, DOWN = 8, .6                           # the empty columns on each side, and for how much of a cycle a foot is down

def strutting(body, spec):             # the poses of a cycle, and how many squares it goes in each
    n = spec.get('poses', 12); H, W = len(body), len(body[0]); (hx, hy), (top, ankle, foot) = spec['hip'], spec['wide']; L = H - 1 - hy; go = spec.get('go') or max(1, round(1.6*L/n))
    down = round(DOWN*n); reach = go*(down - 1)/2; bones = spec.get('bends', 1.03)*math.hypot(L, reach); shin, shank = .47*bones, .53*bones
    ink = {k: rgb(v) for k, v in spec['inks'].items()}; ahead, back = spec.get('toes', (2, 1)); sole = spec.get('sole', 1); body = [r[:] for r in body]
    for y0, x0, x1 in spec['clear']:
        for y in range(y0, H): body[y][x0:x1] = [None]*(min(x1, W) - x0)
    tones = {a: [rgb(c) for c in b] for a, b in spec.get('shades', {}).items()}   # the shades across a leg, from its back to its front
    def pose(i):
        t = i/n; p = [[None]*(W + 2*SIDE) for _ in range(H)]; low = spec.get('bobs', 1)*round(.5 + .5*math.cos(4*math.pi*(t - .05)))   # it is lowest with its feet apart
        def put(x, y, c):
            if c and 0 <= y < H and 0 <= x + SIDE < W + 2*SIDE: p[y][x + SIDE] = c
        def leg(k, dx, side):
            first = hx + dx + math.floor(reach + .5); knee = 0
            if k < down: x, y = first - go*k, H - 1; toes = {(x + j, y - k) for k in range(sole) for j in range(-back, ahead + 1 - k)}
            else:                            # the toes hang as it goes up, and open again before it lands
                q = (k - down + 1)/(n - down + 1); knee = spec.get('swings', .2)*L*math.sin(math.pi*q); last = first - go*(down - 1); x = math.floor(between(last, first + go*(1 - q), ease(0, 1, q)) + .5)
                y = H - 1 - max(1, round(spec.get('lift', .24)*L*math.sin(math.pi*min(1, q*1.05))**.8)); toes = {(x + j, y - k) for k in range(sole) for j in range(ahead - k)} if q > .6 else {(x - j + k, y + j) for k in range(sole) for j in range(max(2, ahead))}
            hip = hx + dx + knee, hy + low; mid = joint(hip, (x, y), shin, shank, back=True)
            for part, c in ((thin(hip, mid, top, ankle), 'thigh'), (thin(mid, (x, y), ankle, foot), 'leg'), (toes, 'foot')):
                rows = {}
                for a, b in part: rows.setdefault(b, []).append(a)
                for b, xs in rows.items():
                    across = tones.get(side) if c != 'foot' else None
                    for a in xs: put(a, b, across[int((a - min(xs) + .5)*len(across)/(max(xs) - min(xs) + 1))] if across else ink.get('far ' + c, ink['far']) if side == 'far' else ink.get(c, ink['leg']))
        leg((i + n//2) % n, spec.get('far', 1), 'far')
        neck = spec.get('neck'); u = 2*t % 1; nod = neck and neck['nods']*(between(.5, -.5, u/.6) if u < .6 else between(-.5, .5, ease(.6, 1, u)))
        for y, r in enumerate(body):
            by = round(nod*min(1, (neck['base'] - y)/max(1, neck['base'] - neck['head']))) if neck and y < neck['base'] else 0
            for x, c in enumerate(r):
                if not by or x < neck['from']: put(x, y + low, c)
            if by:
                for x in range(neck['from'], W): put(x + by, y + low, r[x])
                if by > 0 and r[neck['from'] - 1]:
                    for x in range(neck['from'], neck['from'] + by): put(x, y + low, r[neck['from']])
        leg(i, 0, 'near'); return p
    return [pose(i) for i in range(n)], go
