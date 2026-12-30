# The walk of an animal whose coat has to stay as it is drawn. Nothing is cut nor painted: each row of the drawing slides,
# the thigh and the shoulder with the leg under them, and the flank between them stretches or gives way.
import math
import hoof
from limb import ease
from puppet import GAITS, SIDE, Leg, crumbs, warped
from walk import bend, filled, smooth, toned, wider

def at(line, y):                             # how far a line of joints is at a height
    for (x0, y0), (x1, y1) in zip(line, line[1:]):
        if y < y1 or (x1, y1) == line[-1]: return x0 + (x1 - x0)*(y - y0)/max(.01, y1 - y0)
def steep(line, y): return at(line, y + .5) - at(line, y - .5)

class Limb(Leg):                             # it moves as in a puppet, but its rows slide
    def __init__(self, g, name, s, spec):
        super().__init__(g, name, {'thick': [0]*len(s['joints'])} | s, spec); H, W = len(g), len(g[0])
        self.most = spec['slide']['most'][self.end]; self.paw = spec['paw']; self.whole = spec['slide'].get('whole', []); self.line = self.joints; self.rows, self.foot = {}, {}
        for y in range(self.top, H):
            _, x0, x1 = [b for b in s['cut'] if b[0] <= y][-1]; on = [(x, g[y][x]) for x in range(x0, min(x1, W)) if g[y][x]]
            if y < self.paw: self.rows[y] = on
            else: self.foot |= {(x, y): c for x, c in on}
        for y in range(self.top, s.get('shade', self.top)):   # the shadow of the body on it does not go with it
            r = self.rows[s['shade']]; self.rows[y] = [(x, r[min(len(r) - 1, i)][1]) for i, (x, _) in enumerate(self.rows[y])]
    def slid(self, T, low):                  # how far it is from where it is drawn, as it leaves the body: a little, for the flank to have where to go
        a, b = self.most; return max(-a, min(b, at(T, self.hold + low) - at(self.line, self.hold)))
    def draw(self, T, foot, low):
        S = self.line; out = {}; under = lambda t, s: s[1] > self.hold + 1.5 and t[1] > self.hold + low + .5; drawn = []
        if self.near: T = [(at(S, self.hold) + self.slid(T, low), self.hold + low)] + [t for t, s in zip(T, S) if under(t, s)]
        knots = [(self.hold + low, self.hold)]
        for t, s in zip(T[::-1], S[::-1]):
            if under(t, s): knots.insert(1, (t[1], s[1]))
        first = self.hold + low if self.near else math.floor(T[0][1])
        for y in range(first, math.ceil(T[-1][1]) + 1):
            v = y + .5; s = self.hold
            for i, ((a, c), (b, d)) in enumerate(zip(knots, knots[1:])):
                if v >= a: s = c + (d - c)*(v - a)/max(.01, b - a)
                if v >= a and not i and self.near and self.end in self.whole:   # a bone is as long all along the step: what does not fit goes up into the thigh
                    far = lambda line, p, q: math.hypot(1, (at(line, q) - at(line, p))/max(.01, q - p)); s = max(c, d - (b - v)*far(T, a, b)/far(S, c, d))
            j = max(self.top, min(self.paw - 1, math.floor(s))); r = self.rows[j] or self.rows[j-1]
            x, z = at(T, v), at(S, j + .5); lean = 1   # a leg that leans is wider in its rows, to be as thick
            if v > self.hold + low + 1: lean = min(1.4, max(1, math.hypot(1, steep(T, v))/math.hypot(1, steep(S, j + .5))))
            drawn.append((math.floor(x + (r[0][0] - z)*lean + .5), wider([c for _, c in r], len(r)*lean)))
        dx, dy = math.floor(T[-1][0] - S[-1][0] + .5), math.floor(T[-1][1] - S[-1][1] + .5); xs = [x for x, _ in self.foot]
        tip = {x: math.floor(math.tan(foot)*(x - min(xs)) + .5) for x in xs}   # a paw in the air has its toes lower than its heel
        if max(tip.values()) == 1: tip = {x: int(2*x > min(xs) + max(xs)) for x in xs}   # half of it, and not a square alone
        paw = {(x + dx, y + dy + tip[x]): c for (x, y), c in self.foot.items()}; y1 = self.paw + dy; drawn = drawn[:y1 + 1 - first]
        on = [x for x, y in paw if y <= y1 + 1]; x0, x1 = min(on), max(on) + 1; rows = drawn[:1] + smooth(drawn)[1:]
        for i in range(len(rows) - 1, 0, -1):   # the heel and the wrist are round: a row is out of the one under it by a square at most, over the paw
            l, r = rows[i][0], rows[i][0] + len(rows[i][1]); k = len(rows) - i; a, b = max(l, x0 - (k - 1)//2), min(r, x1 + k//2)
            if k < 6 and b - a > 2 and (a, b) != (l, r): rows[i] = a, wider(rows[i][1], b - a)
        rows = rows[:1] + smooth(rows)[1:]
        if self.near and self.end == 'hind':
            for i in range(1, len(rows)):    # and the thigh is round under it
                b = rows[i-1][0] + len(rows[i-1][1]) - 3; x, r = rows[i]
                if x + len(r) < b: rows[i] = x, wider(r, b - x)
        top = {x: min(y for a, y in paw if a == x) for x, _ in paw}; x, r = rows[-1]
        for i, c in enumerate(r):            # no gap between it and the paw
            for y in range(max(first + len(rows), top.get(x + i, 0) - 2), top.get(x + i, 0)): out[x + i, y] = paw[x + i, top[x + i]]
        for y, (x, r) in enumerate(rows, first):
            for i, c in enumerate(r): out[x + i, y] = c
        return out | paw

class Hoofed(Limb):                          # its joints are where they are in the photographs of a horse, as in hoof.py
    def __init__(self, g, name, s, spec, n):
        super().__init__(g, name, s, spec); me = hoof.WALKERS[spec.get('like', 'horse')]
        self.me, self.leg, self.n, self.reach = me, me[self.end], n, spec['reach']; self.H, self.down = len(g), round(me['down']*n); self.k = k = (len(g) - spec['under'])/hoof.BELLY
        self.base = (spec['rump'] if self.end == 'hind' else spec['elbow'] - k*me['elbow']) + (0 if self.near else spec.get('far', 3))
    def spot(self, part, t):                 # how far a joint is from the rump, and how high
        vs = self.leg[part]; f = self.me['lands'] + len(vs)*t; m = self.leg['mid']; vs = vs if isinstance(vs[0], tuple) else [(v, 0) for v in vs]
        x, y = (hoof.curve([v[j] for v in vs], f) for j in (0, 1)); return self.base + self.k*(m + (x - m)*self.reach), y
    def step(self, i, low):                  # the hoof is on the ground where the body leaves it, and the joints over it go along
        n, k, H, after = self.n, self.k, self.H, self.leg['after']; t = (i/n + (0 if self.near else .5)) % 1; steps = round((t - after) % 1*n); hip, top = self.line[:2]
        first = math.floor(self.spot('hoof', after)[0]) + self.line[-1][0] % 1; off = lambda j: first - j - self.spot('hoof', after + j/n)[0]; q = (steps - self.down + 1)/(n - self.down + 1)
        d = off(steps) if steps < self.down else off(self.down - 1)*(1 - q) + off(0)*q
        (tx, _), (jx, jy), (fx, fy), (x, y) = (self.spot(p, t) for p in ('top', 'joint', 'fetlock', 'hoof')); y = 0 if steps < self.down else max(0, y)
        return [(hip[0], hip[1] + low), (tx + .2*d, top[1] + low), (jx + .6*d, H - k*jy), (fx + d, H - k*fy), (x + d, H - k*y)], math.radians(20 if k*y > .7 else 0)

def striding(g, spec):                       # the poses of a cycle
    H, W = len(g), len(g[0]); body = [r[:] for r in g]; T, tones = spec.get('tail'), toned(spec); go = spec['slide']; hoofed = spec['gait'] == 'hoof'
    if hoofed:
        me = hoof.WALKERS[spec.get('like', 'horse')]; n = 2*round(me['cycle']*(H - spec['under'])/hoof.BELLY*spec['reach']/2)
        legs = {name: Hoofed(g, name, s, spec, n) for name, s in spec['legs'].items()}
    else: G = GAITS[spec['gait']]; n = spec['cycle']; way = round(spec.get('down', G['down'])*n); legs = {name: Limb(g, name, s, spec) for name, s in spec['legs'].items()}
    for y0, x0, x1 in spec['clear']:
        for y in range(y0, H): body[y][x0:x1] = [None]*(min(x1, W) - x0)
    def frame(i):
        p = [[None]*(W + 2*SIDE) for _ in range(H)]; far = set(); low = round(.5 + .5*math.cos(4*math.pi*(i/n - .06)))*spec.get('bobs', 1); pose = {}
        for name, l in legs.items():
            if hoofed: pose[name] = l.step(i, low); continue
            near = legs[l.end + ' near']; hip = near.joints[0]; side = 0 if l.near else l.s.get('side', spec['far']); k = (i - round(G['land'][name]*n)) % n
            ahead = round(way/2 + spec.get('ahead', {}).get(l.end, (near.joints[-1][0] - hip[0])/2)) + l.joints[-1][0] % 1 - (hip[0] + side) % 1
            t, _, foot = l.pose((hip[0] + side, hip[1] + low), k/n, way, ahead, way/n, H - hip[1]); q = k/way if k < way else (k - way)/(n - way)
            t[2] = t[2][0] - go.get('lands', 2)*(1 - ease(0, .45, q) if k < way else ease(.6, 1, q)), t[2][1]; pose[name] = t, foot   # it comes down with its last bone leaning, in a line with the rest
        def put(x, y, c, behind=False):
            if c and 0 <= y < H and 0 <= x < W + 2*SIDE: p[y][x] = c; (far.add if behind else far.discard)((x, y))
        def leg(name):
            end, near = name.split(); tone = tones.get(near, {})
            for (x, y), c in legs[name].draw(*pose[name], low).items(): put(x + SIDE, y, tone.get(c, c), near == 'far')
        leg('front far'); leg('hind far'); b = [r[:] for r in body]
        if T:
            up = bend(body, T, T['sway']*math.sin((2 if T.get('slow') else 4)*math.pi*i/n - 1.2))
            for x in range(T['root']):
                for y in range(T['from'], H): b[y][x] = body[y + up[x]][x] if T['from'] <= y + up[x] < H else None
            for x, y in [(x, y) for y in range(H) for x in range(T['root']) if b[y][x]]:   # nothing comes loose from it
                if not any(0 <= y + j < H and 0 <= x + k and b[y+j][x+k] for k, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): b[y][x] = None
        d = {e: legs[e + ' near'].slid(pose[e + ' near'][0], low) for e in ('hind', 'front')}
        def marks(y):
            a, c = (d[e]*ease(go[e][0], legs[e + ' near'].hold + 2, y + .5) for e in ('hind', 'front')); _, h0, h1 = go['hind']; _, f0, f1, end = go['front']
            r = d['hind']*ease(go['rump'], legs['hind near'].hold + 1, y + .5); on = b[y]   # the tail stays, and the rump where it comes out of it
            gap = next((x for x in range(h0 + 4, h0 - 4, -1) if on[x] is None and any(on[:x])), None) if y >= go['rump'] else None
            if gap: tail = [(gap, 0), (gap + 1, r)] if a > 0 else [(gap + 1 + a, 0), (gap + 1, a)]
            else: tail = [(h0, 0), (h0 + 1, r)] if any(on[:h0 - 1]) else [(h0 - 1, r)]
            tail += [(max(h0 + 6, tail[-1][0] + 5), a)]
            return [(-99, tail[0][1]), *tail, (h1, a), (f0, c), (f1, c), (end, 0), (W + 99, 0)]
        for y, r in enumerate(warped(b, marks, low)):
            for x, c in enumerate(r): put(x, y, c)
        leg('hind near'); leg('front near')
        for x, y in crumbs(far): p[y][x] = None
        return filled(p, min(l.top for l in legs.values()))
    return [frame(i) for i in range(n)]
