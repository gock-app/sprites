# The walk of a bear, out of one drawing. Its legs have joints, and are painted in each pose; the rest is the drawing.
# The times are of a brown bear on video, that goes through a cycle in 1.52 seconds: a front foot lands just after
# the hind one of the same side, the steps are long, and the hind heels go up well before the toes leave the ground.
import math
from walk import rgb
POSES, SIDE = 32, 8                          # of a cycle, in which it goes as many squares: a foot on the ground never slides
LANDS = {'hind near': 0, 'front near': 5/32, 'hind far': 16/32, 'front far': 21/32}
LEGS = {
    # hip: its row; bones: thigh and shin; round: how thick at the hip, the joint and the foot; ahead: where the foot lands,
    # from the hip; rolls: how far the foot turns on its toes, and from which part of the step on; swings: how much the hip follows.
    'front': dict(hip=15, bones=(10.6, 10.6), round=(5.4, 4.2, 3.1), foot=4.6, ahead=12.5, down=.70, lift=3.6, hangs=75, rolls=(62, .72), swings=4, top=16),
    'hind': dict(hip=15, bones=(11, 11), round=(6.2, 4.4, 2.9), foot=4.8, ahead=12.5, down=.74, lift=2.2, hangs=58, rolls=(52, .62), swings=1.5, top=17),
}
FEET = [(14, ['XXXXXXX', 'XXXXXXX']), (36, ['XXXX', 'XXXXXX', '  XXXXX']), (60, ['XXX', 'XXXXX', ' XXXXX', '   XXX']), (999, ['XXXX', 'XXXXX', ' XXXX', '  XXX'])]   # by how much it is turned
BOB = {'hind': .12, 'front': .27, 'head': .33}   # when each part of the body is lowest
def ease(a, b, q): z = max(0, min(1, (q - a)/(b - a))); return z*z*(3 - 2*z)

def leg(end, hip, k, low, H):                # the hip, the joint and the ankle, and how much the foot is turned
    L = LEGS[end]; toe, way, floor = L['foot'], POSES*L['down'], H - 2.0; turn, since = L['rolls']
    def stands(q):                           # the toes stay, and the heel goes up
        a = math.radians(turn)*max(0, (q - since)/(1 - since))**1.4; return L['ahead'] + toe - way*q - toe*math.cos(a), floor - toe*math.sin(a), a
    if k < L['down']: x, y, a = stands(k/L['down'])
    else:                                    # it reaches a little farther than where it lands
        q = (k - L['down'])/(1 - L['down']); x0, y0, a0 = stands(1); x = x0 + (L['ahead'] + 1 - x0)*ease(0, .86, q) - ease(.86, 1, q)
        y = y0 + (floor - y0)*ease(0, .9, q) - L['lift']*math.sin(math.pi*min(1, q/.97))**1.1; hangs = math.radians(L['hangs'])
        a = a0 + (hangs - a0)*ease(0, .25, q) if q < .25 else hangs*(1 - ease(.35, .8, q))
    top, x = (hip + L['swings']*max(-1, min(1, 2*x/way)), L['hip'] + low), x + hip
    dx, dy = x - top[0], y - top[1]; far = math.hypot(dx, dy); k = max(1, far/(sum(L['bones']) - .05)); s, t = (b*k for b in L['bones'])
    bend = math.acos(max(-1, min(1, (s*s + far*far - t*t)/(2*s*far)))); at = math.atan2(dy, dx) + (bend if end == 'front' else -bend)
    return top, (top[0] + s*math.cos(at), top[1] + s*math.sin(at)), (x, y), math.degrees(a)

def cells(end, joints, down, H, W):          # the squares of the leg, and those of its foot
    a, b, c, turned = joints; r = LEGS[end]['round']; shape = next(f for most, f in FEET if turned <= most); x0 = round(c[0]) - 2
    top = H - len(shape) if down else min(H - len(shape), round(c[1])); parts = ((a, b, r[0], r[1]), (b, c, r[1], r[2]))
    def on(px, py):
        for (ax, ay), (bx, by), ra, rb in parts:
            dx, dy = bx - ax, by - ay; q = max(0, min(1, ((px - ax)*dx + (py - ay)*dy)/(dx*dx + dy*dy)))
            if math.hypot(px - ax - q*dx, py - ay - q*dy) <= ra + (rb - ra)*q: return True
    fine = [i/4 + .125 for i in range(4)]
    out = {(x, y) for y in range(LEGS[end]['top'], top + 1) for x in range(-SIDE, W + SIDE) if sum(bool(on(x + i, y + j)) for i in fine for j in fine) >= 8}
    if down or turned <= 36: out |= {(x0 + i, y) for y in range(int(c[1]) - 1, top) for i in range(5)}   # the shin goes down to the foot
    return out, {(x0 + i, top + j) for j, row in enumerate(shape) for i, c in enumerate(row) if c == 'X'}

def crumbs(far):                             # what is left to see of a far leg behind a near one, when it is too little to tell what it is
    out, left = set(), set(far)
    while left:
        todo = [left.pop()]; part = set(todo)
        while todo:
            x, y = todo.pop()
            for q in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if q in left: left.remove(q); todo.append(q); part.add(q)
        if len(part) < 8 or not any({(x+1, y), (x, y+1), (x+1, y+1)} <= part for x, y in part): out |= part
    return out

def prowling(body, hips, cuts, inks):        # hips: the columns of the hind and of the front ones; cuts: where the front of the body and the head start, for each to go up and down in its time
    ink = {k: rgb(v) for k, v in inks.items()}; return [pose(body, dict(zip(('hind', 'front'), hips)), cuts, ink, n/POSES) for n in range(POSES)]
def pose(body, hips, cuts, ink, t):
    H, W = len(body), len(body[0]); p, far = [[None]*(W + 2*SIDE) for _ in range(H)], set()
    low = {k: int(math.cos(4*math.pi*(t - at)) > .15) for k, at in BOB.items()}
    def put(x, y, c, behind=False):
        x += SIDE
        if c and 0 <= y < H and 0 <= x < W + 2*SIDE: p[y][x] = c; (far.add if behind else far.discard)((x, y))
    def paint(name):
        end, side = name.split(); behind = side == 'far'; k = (t - LANDS[name]) % 1
        shape, foot = cells(end, leg(end, hips[end] + 2*behind, k, low[end], H), k < LEGS[end]['down'], H, W); rows = {}
        for x, y in shape: rows.setdefault(y, []).append(x)
        for y, xs in rows.items():
            at, n = y - low[end], len(xs)
            for i, x in enumerate(sorted(xs)):
                if at < LEGS[end]['top']: continue
                if behind: c = ink['far']
                elif end == 'front': c = ink['edge'] if i == 0 or i == 1 and at >= 26 else ink['light'] if i in (2, 3) and at < 26 and n > 6 else ink['fur']
                else: c = ink['edge'] if (i == n - 1 if at < 24 else i < 2) else ink['fur']
                if not behind and i and at >= 28: c = ink.get(end + ' shin', c)
                put(x, y, c, behind)
        for x, y in foot: put(x, y, ink['far foot' if behind else 'foot'], behind)
    paint('front far'); paint('hind far')
    for y, r in enumerate(body):
        for x, c in enumerate(r): put(x, y + low['hind' if x < cuts[0] else 'front' if x < cuts[1] else 'head'], c)
    for x in (c + SIDE + d for c in cuts for d in (-1, 0)):   # no gap where two parts of the body meet
        for y in range(1, H - 1):
            if p[y][x] is None and p[y+1][x]: p[y][x] = p[y-1][x] or p[y][x-1] and p[y][x+1] and p[y][x-1]
    paint('hind near'); paint('front near')
    for x, y in crumbs(far): p[y][x] = None
    return p
