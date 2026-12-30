# The walk of an animal with four legs, out of one drawing. Each leg is cut from the drawing into bones, and each bone
# turns whole around its joint, as in a puppet: nothing leans, and a leg is as thick in the air as on the ground.
import math
from limb import ease
from walk import bend, filled, rgb
SIDE, FINE = 10, 4                           # the empty columns on each side, and how many samples a square takes each way
GAITS = {                                    # when each foot lands, in parts of a cycle, and for how much of it a foot is down
    'walk': dict(land={'hind near': 0, 'front near': .2, 'hind far': .5, 'front far': .7}, down=.64),
    'pace': dict(land={'hind near': 0, 'front near': .12, 'hind far': .5, 'front far': .62}, down=.64),
    'prowl': dict(land={'hind near': 0, 'front near': .16, 'hind far': .5, 'front far': .66}, down=.68),   # a bear
    'trot': dict(land={'hind near': 0, 'front near': .52, 'hind far': .5, 'front far': .02}, down=.54),
}
# lift: how high the foot goes, for how high the hip is; rolls: how far its last bone turns before it leaves the ground, and
# from which part of the step on; hangs: how far that bone and the foot turn in the air.
MOVES = {'hind': dict(lift=.13, rolls=(32, .6), hangs=(52, 62)), 'front': dict(lift=.13, rolls=(26, .66), hangs=(78, 84))}

def spun(v, a): c, s = math.cos(a), math.sin(a); return v[0]*c - v[1]*s, v[0]*s + v[1]*c
def angle(a, b): return math.atan2(b[1] - a[1], b[0] - a[0])
def inside(p, a, b, ra, rb):                 # in a round bone
    dx, dy = b[0] - a[0], b[1] - a[1]; q = max(0, min(1, ((p[0] - a[0])*dx + (p[1] - a[1])*dy)/max(.01, dx*dx + dy*dy)))
    return math.hypot(p[0] - a[0] - q*dx, p[1] - a[1] - q*dy) <= ra + (rb - ra)*q

class Leg:
    def __init__(self, g, name, s, spec):
        self.g, self.end, self.near, self.s = g, name.split()[0], name.endswith('near'), s; self.joints = [tuple(j) for j in s['joints']]; self.top = s['cut'][0][0]; self.hold = s.get('hold', s['joints'][0][1]); self.rump = s.get('rump', 99)   # the body stays as it is over that row; what is behind goes with the leg from that column on
        self.wide, self.broad = s['thick'], spec.get('broad', 1); self.move = MOVES[self.end] | spec.get('moves', {}).get(self.end, {}) | s.get('moves', {})
        self.long = [math.dist(a, b) for a, b in zip(self.joints, self.joints[1:])]; self.turn = [angle(a, b) for a, b in zip(self.joints, self.joints[1:])]
    def at(self, x, y):                      # the color of the drawing there, if it is of the leg
        j, i = math.floor(y), math.floor(x); H, W = len(self.g), len(self.g[0])
        if not (0 <= i < W and j < H): return None
        if j < self.top:
            _, x0, x1 = ([(0, 0, W)] + [b for b in self.s.get('within', []) if b[0] <= j])[-1]
            if not x0 <= i < x1 or not (inside((x, y), *self.joints[:2], *self.wide[:2]) or j >= self.hold - 1 and self.rump <= i < self.joints[0][0]): return None
            if self.near: return self.g[j][i] if j >= 0 else None
            _, x0, x1 = self.s['cut'][0]; r = self.g[self.top]; on = [k for k in range(x0, x1) if r[k]]; return r[max(on[0], min(on[-1], i))]   # the body hides what the drawing does not have
        _, x0, x1 = [b for b in self.s['cut'] if b[0] <= j][-1]; return self.g[j][i] if x0 <= i < x1 else None
    def pose(self, hip, k, way, ahead, down, tall):   # where its joints go, and how much each of its bones and the foot turn
        M, S = self.move, self.joints; rolls, since = M['rolls']; hang, foot = M['hangs']; floor = S[-1][1]
        if k < down: q = k/down; x, y, a, f = ahead - way*q, floor, rolls*ease(since, 1.15, q), 0
        else:
            q = (k - down)/(1 - down); x = ahead - way + way*ease(-.06, .94, q); r0 = rolls*ease(since, 1.15, 1)
            y = floor - M['lift']*tall*math.sin(math.pi*q**.85)**1.1; a = r0 + (hang - r0)*ease(0, .32, q) if q < .32 else hang*(1 - ease(.32, .86, q)); f = foot*ease(0, .22, q)*(1 - ease(.36, .84, q))
        T = [hip, None, None, (hip[0] + x, y)] if len(S) == 4 else [hip, None, (hip[0] + x, y)]; a = math.radians(a); last = None
        if len(S) == 3: v = (self.s.get('toe', 3), len(self.g) - 1 - S[2][1]); w = spun(v, a); T[2] = T[2][0] + v[0] - w[0], T[2][1] + v[1] - w[1]   # the heel goes up over the toes
        if len(S) == 4: v = spun((S[2][0] - S[3][0], S[2][1] - S[3][1]), a); T[2] = T[3][0] + v[0], T[3][1] + v[1]
        to = T[2]; dx, dy = to[0] - hip[0], to[1] - hip[1]; far = math.hypot(dx, dy); u, l = self.long[:2]; big = max(1, far/(u + l - .02)); u, l = u*big, l*big; far = max(far, abs(u - l) + .02)
        turn = math.acos(max(-1, min(1, (u*u + far*far - l*l)/(2*u*far)))); w = math.atan2(dy, dx) + (-turn if self.end == 'hind' else turn); T[1] = hip[0] + u*math.cos(w), hip[1] + u*math.sin(w)
        return T, big, math.radians(f) if len(S) == 4 else a
    def draw(self, T, big, foot):            # {(x, y): color}
        S, n = self.joints, len(self.joints) - 1; parts = []
        for i in range(n): d = angle(T[i], T[i+1]) - self.turn[i]; parts.append((S[i], T[i], math.cos(-d), math.sin(-d), self.long[i], self.turn[i], self.wide[i], self.wide[i+1], big if i < 2 else 1))
        c, s = math.cos(-foot), math.sin(-foot); ax, ay = S[n]; tx, ty = T[n]; H = len(self.g)
        def color(px, py):
            dx, dy = px - tx, py - ty; x, y = ax + dx*c - dy*s, ay + dx*s + dy*c
            if y >= ay:
                v = self.at(x, y)
                if v: return v
            loose = None
            for (sx, sy), (hx, hy), co, si, long, turn, r0, r1, k in reversed(parts):
                dx, dy = px - hx, py - hy; x, y = dx*co - dy*si, dx*si + dy*co; q = x*math.cos(turn) + y*math.sin(turn)
                if k > 1 or self.broad > 1: e = (y*math.cos(turn) - x*math.sin(turn))/self.broad; q /= k; x, y = q*math.cos(turn) - e*math.sin(turn), q*math.sin(turn) + e*math.cos(turn)
                if 0 <= q <= long:
                    v = self.at(sx + x, sy + y)
                    if v: return v
                elif loose is None and (math.hypot(x, y) <= r0 if q < 0 else math.hypot(x - long*math.cos(turn), y - long*math.sin(turn)) <= r1): loose = self.at(sx + x, sy + y)
            return loose
        out = {}; r = max(self.wide) + 6; x0, x1 = math.floor(min(p[0] for p in T) - r), math.ceil(max(p[0] for p in T) + r); y0 = math.floor(T[0][1] - self.wide[0] - 1); fine = [(i + .5)/FINE for i in range(FINE)]
        for y in range(y0, H):
            for x in range(x0, x1):
                seen = {}
                for j in fine:
                    for i in fine: v = color(x + i, y + j); seen[v] = seen.get(v, 0) + 1
                if seen.pop(None, 0) < FINE*FINE*.5: out[x, y] = max(seen, key=seen.get)
        return out

def bare(g, spec, legs):                     # the body with no legs: the flank goes on where the near ones were, and what is behind the hind one goes
    H, W = len(g), len(g[0]); body = [r[:] for r in g]
    for y0, x0, x1 in spec['clear']:
        for y in range(y0, H): body[y][x0:x1] = [None]*(min(x1, W) - x0)
    for l in legs:
        if not l.near: continue
        for y in range(math.floor(l.hold), H):
            on = [x for x in range(W) if body[y][x] and (l.rump <= x < l.joints[0][0] or inside((x + .5, y + .5), *l.joints[:2], *l.wide[:2]))]
            for x in on:
                if l.end == 'front': body[y][x] = g[y][on[0]-1 if x < l.joints[0][0] else min(W - 1, on[-1]+1)] or body[y][x]; continue
                if math.dist((x + .5, y + .5), l.joints[0]) <= l.wide[0] and x >= l.joints[0][0] - 1: continue
                m = 2*on[-1] + 1 - x; body[y][x] = None if x < l.joints[0][0] else body[y][m] if m < W and body[y][m] else body[y][x]
    return body

def round_off(p, l, low):                    # where the thigh went ahead, the rump goes in by one square a row, and not at once, nor out before it
    y0 = math.floor(l.hold) + low; left = lambda y: next((x for x in range(max(0, l.rump - 3) + SIDE, len(p[0])) if p[y][x]), 0); ahead = left(y0 + 3) > left(y0 - 1)
    for y in range(y0, math.floor(l.joints[1][1])):
        at, to = left(y - 1), left(y)
        if to - at > 12 or l.rump > 90: break
        if ahead and to < at: p[y][to:at] = [None]*(at - to)
        for x in range(at + 1, to): p[y][x] = p[y-1][x] or p[y][to]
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
def soft(p, y0):                             # where a leg goes over the body: a square unlike all those around it takes their color, and one that sticks out goes
    H, W = len(p), len(p[0]); at = lambda x, y: p[y][x] if 0 <= y < H and 0 <= x < W else None; near = lambda a, b: sum(abs(i - j) for i, j in zip(a, b)) < 60
    for _ in range(3):
        for x, y in [(x, y) for y in range(y0, H) for x in range(W) if p[y][x]]:
            side = [c for c in (at(x+1, y), at(x-1, y), at(x, y+1), at(x, y-1)) if c]
            if len(side) < 2 and y < H - 1: p[y][x] = None
            elif len(side) > 2 and sum(near(c, p[y][x]) for c in side) < 1 + (len(side) > 3): p[y][x] = max(side, key=lambda c: sum(near(c, d) for d in side))
def warped(body, marks, low):          # each row of the body, with what goes with a leg where the leg is; marks: for a row, [column, how far it goes]
    H, W = len(body), len(body[0]); out = [[None]*(W + 2*SIDE) for _ in range(H)]
    for y, r in enumerate(body):
        if not 0 <= y + low < H: continue
        m = marks(y); to = [(x + d, x) for x, d in m]
        for i in range(-SIDE, W + SIDE):
            v = i + .5; s = v
            for (a, c), (b, d) in zip(to, to[1:]):
                if a <= v < b: s = c + (d - c)*(v - a)/max(.01, b - a); break
            s = math.floor(s)
            if 0 <= s < W and r[s]: out[y + low][i + SIDE] = r[s]
    return out
def spots(p, y0, y1, x0, x1):                 # the flank gives way, and leaves a few squares of what was wider: they take the color around them
    H, W = len(p), len(p[0]); seen = set()
    for x, y in [(x, y) for y in range(y0, H - 4) for x in range(x0, x1) if (p[y][x] if y < y1 else not p[y][x])]:   # nor a hole of them between two legs
        if (x, y) in seen: continue
        c = p[y][x]; part, todo, side = {(x, y)}, [(x, y)], []
        while todo:
            u, v = todo.pop()
            for i, j in ((u+1, v), (u-1, v), (u, v+1), (u, v-1)):
                if not (0 <= j < H and 0 <= i < W): continue
                d = p[j][i]
                if d == c and (i, j) not in part: part.add((i, j)); todo.append((i, j))
                elif d != c: side.append(d)
        seen |= part
        if len(part) > 4 or None in side or not side: continue
        to = max(side, key=side.count)
        if not c or sum(abs(i - j) for i, j in zip(c, to)) > 50:
            for u, v in part: p[v][u] = to
def walking(g, spec):                        # the poses of a cycle: as many as the squares it goes in one, for a foot on the ground to stay in its place
    G = GAITS[spec['gait']]; go = spec.get('go', 1); n = spec['cycle']//go; H, W = len(g), len(g[0]); legs = {name: Leg(g, name, s, spec) for name, s in spec['legs'].items()}; body = bare(g, spec, legs.values()); T = spec.get('tail')
    down = {name: round(spec.get('down', G['down'])*n) for name in legs}; land = {name: round(G['land'][name]*n) for name in legs}; return [frame(i, n, H, W, legs, body, down, land, spec, T) for i in range(n)]
def frame(i, n, H, W, legs, body, down, land, spec, tail):
    p, far = [[None]*(W + 2*SIDE) for _ in range(H)], set(); low = round(.5 + .5*math.cos(4*math.pi*(i/n - .06)))*spec.get('bobs', 1)
    def put(x, y, c, behind=False):
        x += SIDE
        if c and 0 <= y < H and 0 <= x < W + 2*SIDE: p[y][x] = c; (far.add if behind else far.discard)((x, y))
    def leg(name, only=False):
        l = legs[name]; other = legs[l.end + ' near']; hip = other.joints[0]; tall = H - hip[1]; side = 0 if l.near else l.s.get('side', spec['far']); go = spec.get('go', 1); way = down[name]*go; k = (i - land[name]) % n
        rest = other.joints[-1][0] - hip[0]; ahead = round(way/2 + spec.get('ahead', {}).get(l.end, rest/2)) + (l.joints[-1][0] - math.floor(l.joints[-1][0])) - ((hip[0] + side) - math.floor(hip[0] + side))
        dim = 1 if l.near else spec.get('dim', 1)   # a far leg may be darker than it is in the drawing
        pose = l.pose((hip[0] + side, hip[1] + low), k/n, way, ahead, way/n/go, tall)
        if only: return pose[0]
        for (x, y), c in l.draw(*pose).items():
            if y >= math.floor(l.hold) + low: put(x, y, tuple(round(v*dim) for v in c), not l.near)
    leg('front far'); leg('hind far')
    up = bend(body, tail, tail['sway']*math.sin((2 if tail.get('slow') else 4)*math.pi*i/n - 1.2)) if tail else []
    if spec.get('flows'):                    # the rump and the shoulder go with the legs, more the closer they are to them, and the flank between gives way
        goes = {}
        for e in ('hind', 'front'):
            l = legs[e + ' near']; (x, y), (u, v) = leg(e + ' near', True)[:2]; (a, b), (c, d) = l.joints[:2]; goes[e] = (u - x)/max(.01, v - y)*(l.hold - b) - (c - a)/(d - b)*(l.hold - b), l.hold, 2*b - l.hold
        def marks(y):
            a, c = (d*max(0, min(1, (y + .5 - y0)/(h - y0)))**2 for d, h, y0 in (goes['hind'], goes['front'])); x1, x2, x3, x4 = spec['flows']; return [(-99, a), (x1, a), (x2, c), (x3, c), (x4, 0), (W + 99, 0)]
        for y, r in enumerate(warped(body, marks, low)):
            for x, c in enumerate(r): put(x - SIDE, y, c)
    else:
        for y, r in enumerate(body):
            for x, c in enumerate(r): put(x, y + low - (up[x] if tail and x < tail['root'] and y >= tail['from'] else 0), c)
    leg('hind near')
    if not spec.get('hangs'): round_off(p, legs['hind near'], low)   # a tail that hangs is in the way
    leg('front near')
    for x, y in crumbs(far): p[y][x] = None
    if spec.get('soft'): soft(p, spec['soft'] + low)
    if spec.get('flows'): spots(p, round(goes['front'][2] + goes['front'][1])//2 + low, min(l.top for l in legs.values()) + low + 1, spec['flows'][0] - 4 + SIDE, spec['flows'][2] + SIDE)
    return filled(p, min(l.top for l in legs.values()))
